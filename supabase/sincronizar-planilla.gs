/**
 * SUBE · Mi pase — Sincronizar socios desde esta planilla
 * ------------------------------------------------------------
 * Este script vive DENTRO de la planilla de suscriptores
 * (Extensiones → Apps Script). Cada hora lee la planilla y manda
 * la lista a Mi pase (Supabase). La planilla no se modifica nunca:
 * el script solo la lee.
 *
 * Instalación (una sola vez): ver supabase/LEEME.md, sección
 * «Socios automáticos desde la planilla».
 *
 * Qué entiende de la planilla:
 *  - Hoja «PASAJEROS»: N° de pasajerx · Nombre y Apellido · Vencimiento
 *  - Hoja «PASAJEROS_MAIL»: N° de pasajerx · Nombre y Apellido · Email
 *    (y, opcional, «Mail Mi pase»). Se unen por el N° de pasajerx (si
 *    falta, por nombre y apellido).
 *  - «Mail Mi pase»: si una persona paga en Mercado Pago con un mail y
 *    quiere usar otro para Mi pase, el otro va en esa columna. Si está
 *    completa, se usa esa; si está vacía, el «Email» de siempre.
 *  - O una sola hoja con columnas Nombre, Apellido, Mail, Estado, Vigente
 *    hasta (como la plantilla de la administración), también con «Mail Mi
 *    pase» opcional. Si hay columna Estado, «Inactivo» da de baja aunque
 *    el vencimiento no haya pasado.
 * Está al día quien tiene «Vencimiento» de hoy en adelante.
 * Quien no figura en la planilla pasa a vencido en Mi pase.
 */

// ---------- Ajustes ----------
var SUPABASE_URL = 'https://tbxiihqlumvmiirmlkty.supabase.co';
// Clave pública de Supabase (es pública a propósito; la misma de assets/mi-pase-config.js).
var SUPABASE_CLAVE_PUBLICA = 'sb_publishable_vN2KRQXkA-RwY42nW-OuVA_peg-ZDUq';
var HOJA_DATOS = 'PASAJEROS';
var HOJA_MAILS = 'PASAJEROS_MAIL';
var ZONA = 'America/Argentina/Buenos_Aires';

// ---------- 1. Configurar (correr UNA vez) ----------
// Genera la clave secreta, la guarda en este script y deja programada
// la sincronización cada hora. Muestra en el registro una línea para
// pegar en Supabase.
function configurar() {
  var props = PropertiesService.getScriptProperties();
  var clave = props.getProperty('CLAVE');
  if (!clave) {
    clave = Utilities.getUuid().replace(/-/g, '') + Utilities.getUuid().replace(/-/g, '');
    props.setProperty('CLAVE', clave);
  }
  ScriptApp.getProjectTriggers().forEach(function (t) {
    if (t.getHandlerFunction() === 'sincronizar') ScriptApp.deleteTrigger(t);
  });
  ScriptApp.newTrigger('sincronizar').timeBased().everyHours(1).create();
  console.log('Listo: la sincronización corre cada hora.');
  console.log('Ahora pegá esta línea en Supabase → SQL Editor → Run (una sola vez):');
  console.log("select public.guardar_clave_planilla('" + clave + "');");
}

// ---------- 2. Sincronizar (cada hora, o a mano para probar) ----------
function sincronizar() {
  var clave = PropertiesService.getScriptProperties().getProperty('CLAVE');
  if (!clave) throw new Error('Primero corré «configurar».');
  var lectura = leerPlanilla(SpreadsheetApp.getActiveSpreadsheet());
  if (!lectura.filas.length) throw new Error('La planilla no trajo ninguna fila con mail. No se mandó nada.');

  var resp = UrlFetchApp.fetch(SUPABASE_URL + '/rest/v1/rpc/sincronizar_socios', {
    method: 'post',
    contentType: 'application/json',
    headers: { apikey: SUPABASE_CLAVE_PUBLICA, Authorization: 'Bearer ' + SUPABASE_CLAVE_PUBLICA },
    payload: JSON.stringify({ clave: clave, filas: lectura.filas }),
    muteHttpExceptions: true
  });
  var codigo = resp.getResponseCode(), texto = resp.getContentText();
  if (codigo >= 300) throw new Error('Supabase respondió ' + codigo + ': ' + texto.slice(0, 300));
  var r = JSON.parse(texto);

  console.log('Leídas: ' + lectura.filas.length + ' personas (' + lectura.alDia + ' al día).');
  if (lectura.problemas.length) console.log('No se cargaron ' + lectura.problemas.length + ' filas:\n' + lectura.problemas.join('\n'));
  if (r.frenado) throw new Error(r.motivo + ' (activos hoy: ' + r.activos_hoy + ', en la planilla: ' + r.activos_en_planilla + ')');
  console.log('Mi pase: ' + JSON.stringify(r));
  return r;
}

// ---------- Lectura de la planilla ----------
function leerPlanilla(libro) {
  var problemas = [];
  var hoy = Utilities.formatDate(new Date(), ZONA, 'yyyy-MM-dd');
  var datos = libro.getSheetByName(HOJA_DATOS);
  var mails = libro.getSheetByName(HOJA_MAILS);
  var personas = [];

  if (datos && mails) {
    var d = tabla(datos), m = tabla(mails);
    var cNum = col(d, ['n de pasajerx', 'n pasajerx', 'numero', 'nro']), cNom = col(d, ['nombre y apellido', 'nombre']),
        cVen = col(d, ['vencimiento', 'vigente hasta']);
    var mNum = col(m, ['n de pasajerx', 'n pasajerx', 'numero', 'nro']), mNom = col(m, ['nombre y apellido', 'nombre']),
        mMail = col(m, ['email', 'mail', 'correo']), mPase = col(m, ['mail mi pase', 'email mi pase', 'correo mi pase']);
    if (cNom < 0 || cVen < 0 || mMail < 0) throw new Error('No encuentro las columnas «Nombre y Apellido», «Vencimiento» o «Email».');
    var porNum = {}, porNom = {};
    m.filas.forEach(function (f) {
      var mail = elegirMail_(mPase >= 0 ? f[mPase] : '', f[mMail]);
      if (!mail) return;
      if (mNum >= 0 && f[mNum] !== '') porNum[String(f[mNum]).trim()] = mail;
      if (mNom >= 0) porNom[clave_(f[mNom])] = mail;
    });
    d.filas.forEach(function (f, i) {
      var nombre = String(f[cNom] || '').trim();
      if (!nombre) return;
      var mail = (cNum >= 0 && porNum[String(f[cNum]).trim()]) || porNom[clave_(nombre)] || '';
      personas.push({ fila: i + 2, nombreCompleto: nombre, mail: mail, vence: f[cVen] });
    });
  } else {
    var hoja = datos || libro.getSheets()[0], t = tabla(hoja);
    var cN = col(t, ['nombre']), cA = col(t, ['apellido']), cM = col(t, ['mail', 'email', 'correo']), cV = col(t, ['vigente hasta', 'vencimiento']),
        cP = col(t, ['mail mi pase', 'email mi pase', 'correo mi pase']), cE = col(t, ['estado']);
    if (cN < 0 || cM < 0 || cV < 0) throw new Error('No encuentro las columnas «Nombre», «Mail» o «Vigente hasta».');
    t.filas.forEach(function (f, i) {
      var nombre = (String(f[cN] || '') + ' ' + (cA >= 0 ? String(f[cA] || '') : '')).trim();
      if (!nombre) return;
      personas.push({ fila: i + 2, nombreCompleto: nombre, mail: elegirMail_(cP >= 0 ? f[cP] : '', f[cM]), vence: f[cV],
        baja: cE >= 0 && normal_(f[cE]) === 'inactivo' });
    });
  }

  var filas = [], vistos = {}, alDia = 0;
  personas.forEach(function (p) {
    var vence = fechaISO(p.vence);
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(p.mail)) { problemas.push('Fila ' + p.fila + ': sin mail válido'); return; }
    if (!vence) { problemas.push('Fila ' + p.fila + ': sin vencimiento'); return; }
    if (vistos[p.mail]) { problemas.push('Fila ' + p.fila + ': mail repetido (fila ' + vistos[p.mail] + ')'); return; }
    vistos[p.mail] = p.fila;
    var partes = p.nombreCompleto.split(/\s+/);
    var estado = vence >= hoy && !p.baja ? 'activo' : 'inactivo';
    if (estado === 'activo') alDia++;
    filas.push({ nombre: partes[0], apellido: partes.slice(1).join(' '), mail: p.mail, estado: estado, vigente_hasta: vence });
  });
  return { filas: filas, problemas: problemas, alDia: alDia };
}

function tabla(hoja) {
  var v = hoja.getDataRange().getValues();
  return { titulos: (v[0] || []).map(normal_), filas: v.slice(1) };
}
function col(t, nombres) {
  for (var i = 0; i < nombres.length; i++) {
    var j = t.titulos.indexOf(nombres[i]);
    if (j >= 0) return j;
  }
  return -1;
}
function normal_(s) {
  return String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase()
    .replace(/[°º#.]/g, '').replace(/\s+/g, ' ').trim();
}
function clave_(s) { return normal_(s); }
function elegirMail_(otro, base) {
  otro = String(otro || '').trim().toLowerCase();
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(otro) ? otro : String(base || '').trim().toLowerCase();
}
function fechaISO(v) {
  if (v instanceof Date && !isNaN(v)) return Utilities.formatDate(v, ZONA, 'yyyy-MM-dd');
  var s = String(v || '').trim(), m;
  if ((m = s.match(/^(\d{4})-(\d{2})-(\d{2})/))) return m[1] + '-' + m[2] + '-' + m[3];
  if ((m = s.match(/^(\d{1,2})\/(\d{1,2})\/(\d{2,4})$/))) {
    var a = m[3].length === 2 ? '20' + m[3] : m[3];
    return a + '-' + ('0' + m[2]).slice(-2) + '-' + ('0' + m[1]).slice(-2);
  }
  return '';
}

/* ============================================
   SUBE — banners animados (rama «banners»)
   ------------------------------------------------------
   - Escenas (.esc-pista): una a la vez; la siguiente sube.
   - Banner 5 «Sacá tu pasaje»: cuenta regresiva; a la hora de inicio
     se sella «VIAJE REALIZADO» y pasadas data-dura-horas sale solo.
   - Banner 4 «Próxima parada»: emisiones de los próximos 7 días.
   - Banner 3: el evento del lugar solo en su semana (data-desde/hasta).
   - Escenas con data-anim: su animación corre al mostrarse en pantalla.
   Para probar otra fecha: banners.html?ahora=2026-12-05T10:00:00-03:00
   Para ver la versión animada con «reducir movimiento»: banners.html?animar
   ============================================ */
(function () {
  "use strict";

  var desfase = 0;
  var prueba = /[?&]ahora=([^&]+)/.exec(location.search);
  if (prueba) {
    var t = Date.parse(decodeURIComponent(prueba[1]));
    if (!isNaN(t)) desfase = t - Date.now();
  }
  function ahora() { return Date.now() + desfase; }
  function pad(n) { return n < 10 ? "0" + n : String(n); }
  function cada(sel, fn, raiz) { Array.prototype.forEach.call((raiz || document).querySelectorAll(sel), fn); }
  function esc(s) {
    return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  // ?animar: solo para revisar la versión animada en una compu con «reducir movimiento» activado
  var verAnimado = /[?&]animar\b/.test(location.search);
  if (verAnimado) document.documentElement.classList.add("ver-animado");
  var reducir = !verAnimado && window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Animaciones que corren una vez, al verse ---------- */
  var enPantalla = new WeakMap();
  var obs = "IntersectionObserver" in window ? new IntersectionObserver(function (entradas) {
    entradas.forEach(function (en) {
      enPantalla.set(en.target, en.isIntersecting);
      if (en.isIntersecting) cada(".esc--activa[data-anim]", lanzar, en.target);
    });
  }, { threshold: 0.4 }) : null;
  function lanzar(e) {
    var pre = e.getAttribute("data-anim");
    if (!pre || e.classList.contains(pre + "-va")) return;
    e.classList.remove(pre + "-espera");
    e.classList.add(pre + "-va");
  }
  function preparar(e) {
    var pre = e.getAttribute("data-anim");
    if (!pre || reducir || !obs) return;
    e.classList.remove(pre + "-va");
    e.classList.add(pre + "-espera");
    void e.offsetWidth;
  }

  /* ---------- Escenas ---------- */
  function iniciarEscenas(pista) {
    var banner = pista.closest(".bnr");
    // los puntos son los hermanos de la pista (un rotador tiene banners con sus propias escenas adentro)
    var puntos = pista.parentNode.querySelector(":scope > .esc-puntos");
    var segundos = Number(pista.getAttribute("data-cada") || 6);
    var actual = 0, quieto = reducir;

    function visibles() {
      return Array.prototype.filter.call(pista.children, function (e) { return !e.hidden; });
    }
    function pintarPuntos() {
      var lista = visibles();
      if (lista.length < 2) { puntos.innerHTML = ""; return; }
      puntos.innerHTML = lista.map(function (_, k) {
        return '<button type="button" data-i="' + k + '" aria-label="Ver ' + (k + 1) + " de " + lista.length + '"></button>';
      }).join("");
    }
    function mostrar(i, sinMovimiento) {
      var lista = visibles();
      if (!lista.length) { banner.hidden = true; return; }
      i = ((i % lista.length) + lista.length) % lista.length;
      var antes = lista[actual];
      Array.prototype.forEach.call(pista.children, function (e) { e.classList.remove("esc--sale"); });
      lista.forEach(function (e, k) {
        var activa = k === i;
        if (activa && !e.classList.contains("esc--activa")) {
          preparar(e);
          if (sinMovimiento) e.style.transition = "none";
          e.classList.add("esc--activa");
          if (sinMovimiento) { void e.offsetWidth; e.style.transition = ""; }
          e.setAttribute("aria-hidden", "false");
          if (!obs || enPantalla.get(banner)) setTimeout(function () { lanzar(e); }, sinMovimiento ? 0 : 700);
        } else if (!activa && e.classList.contains("esc--activa")) {
          e.classList.remove("esc--activa");
          if (e === antes && !sinMovimiento) e.classList.add("esc--sale");
          e.setAttribute("aria-hidden", "true");
        } else if (!activa) {
          e.setAttribute("aria-hidden", "true");
        }
      });
      actual = i;
      cada("button", function (b, k) { b.setAttribute("aria-current", k === i ? "true" : "false"); }, puntos);
    }
    function avanzar() {
      if (quieto || banner.matches(":hover") || banner.contains(document.activeElement)) return;
      mostrar(actual + 1);
    }
    puntos.addEventListener("click", function (ev) {
      var b = ev.target.closest("button");
      if (!b) return;
      quieto = true; // quien elige una escena, la ve quieta
      mostrar(Number(b.getAttribute("data-i")));
    });
    pista.refrescar = function () {
      var lista = visibles();
      if (!lista.length) { banner.hidden = true; return; }
      pintarPuntos();
      if (!lista[actual] || !lista[actual].classList.contains("esc--activa")) { actual = 0; mostrar(0, true); }
      else mostrar(actual, true);
    };
    // la primera escena que esté visible arranca activa
    Array.prototype.forEach.call(pista.children, function (e) { e.classList.remove("esc--activa"); });
    pintarPuntos();
    mostrar(0, true);
    if (obs) obs.observe(banner);
    if (!reducir) setInterval(avanzar, segundos * 1000);
  }

  /* ---------- Banner 5 «Sacá tu pasaje» ---------- */
  function unidad(valor, etiqueta) {
    return '<span class="evt-u"><b>' + valor + "</b>" + etiqueta + "</span>";
  }
  function iniciarEventos(banner) {
    var pista = banner.querySelector(".esc-pista");
    function tick() {
      var cambio = false;
      cada(".evt", function (b) {
        var escena = b.closest(".esc");
        if (escena.hidden) return;
        var inicio = Date.parse(b.getAttribute("data-inicio"));
        var dura = Number(b.getAttribute("data-dura-horas") || 48) * 3600000;
        var diff = inicio - ahora();
        if (isNaN(inicio) || diff <= -dura) { escena.hidden = true; cambio = true; return; }
        if (diff <= 0) {
          if (!b.classList.contains("evt--realizado")) {
            b.classList.add("evt--realizado");
            b.querySelector(".evt-sello").hidden = false;
            b.querySelector(".evt-cuenta").innerHTML = "";
          }
          return;
        }
        var s = Math.floor(diff / 1000);
        var d = Math.floor(s / 86400);
        b.querySelector(".evt-cuenta").innerHTML =
          unidad(d, d === 1 ? "día" : "días") +
          unidad(pad(Math.floor((s % 86400) / 3600)), "hs") +
          unidad(pad(Math.floor((s % 3600) / 60)), "min") +
          unidad(pad(s % 60), "seg");
      }, banner);
      if (cambio && pista.refrescar) pista.refrescar();
    }
    tick();
    setInterval(tick, 1000);
  }

  /* ---------- Banner 4 «Próxima parada» ----------
     Misma cuenta que assets/schedule.js: día de referencia + cada N días. */
  var AR = 3 * 3600000, DIA = 86400000;
  var DIA_LARGO = ["Domingo", "Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado"];
  var DIA_CORTO = ["Dom", "Lun", "Mar", "Mié", "Jue", "Vie", "Sáb"];

  function emisionesSemana(progs) {
    var t = ahora();
    var hoyAR = new Date(t - AR);
    var hoy = Date.UTC(hoyAR.getUTCFullYear(), hoyAR.getUTCMonth(), hoyAR.getUTCDate());
    var lista = [];
    progs.forEach(function (p) {
      var ref = Date.parse(p.ref + "T00:00:00Z");
      var hm = p.hora.split(":");
      if (isNaN(ref) || !p.cada) return;
      for (var d = 0; d <= 7; d++) {
        var dia = hoy + d * DIA;
        var pasados = Math.round((dia - ref) / DIA);
        if (((pasados % p.cada) + p.cada) % p.cada !== 0) continue;
        var utc = dia + (Number(hm[0]) * 60 + Number(hm[1])) * 60000 + AR;
        if (utc > t && utc <= t + 7 * DIA) lista.push({ p: p, utc: utc });
      }
    });
    return lista.sort(function (a, b) { return a.utc - b.utc; });
  }
  function cuando(utc, largo) {
    var d = new Date(utc - AR);
    var hora = pad(d.getUTCHours()) + ":" + pad(d.getUTCMinutes());
    return largo
      ? DIA_LARGO[d.getUTCDay()] + " " + pad(d.getUTCDate()) + "/" + pad(d.getUTCMonth() + 1) + " · " + hora + " hs"
      : DIA_CORTO[d.getUTCDay()] + "<br>" + hora;
  }
  function conduce(nombres) {
    if (!nombres || !nombres.length) return "";
    return "Conduce: " + (nombres.length === 1 ? nombres[0] : nombres.slice(0, -1).join(", ") + " y " + nombres[nombres.length - 1]);
  }
  function iniciarParada(banner) {
    var progs;
    try { progs = JSON.parse(banner.getAttribute("data-programas") || "[]"); } catch (e) { progs = []; }
    var q = function (s) { return banner.querySelector(s); };
    var lista = [], actual = 0, quieto = reducir;

    function mostrar(i) {
      var em = lista[i];
      if (!em) return;
      actual = i;
      var p = em.p;
      q(".bnr-parada-logo").innerHTML = p.logo ? '<img src="' + esc(p.logo) + '" alt="" width="140" height="84">' : "";
      q(".bnr-parada-etq").hidden = i !== 0;
      q(".bnr-parada-nombre").innerHTML = p.perfil ? '<a href="' + esc(p.perfil) + '">' + esc(p.nombre) + "</a>" : esc(p.nombre);
      q(".bnr-parada-cuando").textContent = cuando(em.utc, true);
      q(".bnr-parada-conduce").textContent = conduce(p.conduce);
      cada(".bnr-parada-stop", function (b, k) {
        b.setAttribute("aria-current", k === i ? "true" : "false");
        b.parentNode.classList.toggle("es-pasada", k < i);
      }, banner);
      var panel = q(".bnr-parada-panel");
      panel.classList.remove("entra");
      void panel.offsetWidth; // reinicia la animación de entrada
      panel.classList.add("entra");
    }
    function armar() {
      lista = emisionesSemana(progs);
      if (!lista.length) { banner.hidden = true; return; }
      banner.hidden = false;
      var frase = "Sube Canal → Un viaje de ida → Próxima parada: " + lista[0].p.nombre + " →";
      q(".bnr-led-corre").innerHTML = "<span>" + esc(frase) + "</span><span>" + esc(frase) + "</span>";
      q(".bnr-recorrido").innerHTML = lista.map(function (em, k) {
        return '<li><button type="button" class="bnr-parada-stop" data-i="' + k + '" aria-label="' + esc(em.p.nombre + ", " + cuando(em.utc, true)) + '">' +
          '<span class="bnr-stop-cuando">' + cuando(em.utc, false) + "</span></button></li>";
      }).join("");
      mostrar(0);
    }
    function avanzar() {
      if (quieto || banner.matches(":hover") || banner.contains(document.activeElement)) return;
      mostrar((actual + 1) % lista.length);
    }
    banner.addEventListener("click", function (ev) {
      var b = ev.target.closest(".bnr-parada-stop");
      if (!b) return;
      quieto = true; // quien elige una parada, la ve quieta
      mostrar(Number(b.getAttribute("data-i")));
    });
    armar();
    if (!reducir) setInterval(avanzar, 5000);
    // Cuando sale al aire el programa que seguía, se recalcula el recorrido
    setInterval(function () { if (lista[0] && lista[0].utc <= ahora()) armar(); }, 30000);
    banner.classList.add("listo");
  }

  document.addEventListener("DOMContentLoaded", function () {
    // Banner 3: el evento del lugar solo se muestra en su semana
    cada(".esc[data-desde]", function (e) {
      var desde = Date.parse(e.getAttribute("data-desde")), hasta = Date.parse(e.getAttribute("data-hasta"));
      e.hidden = !(ahora() >= desde && ahora() < hasta);
    });
    cada(".bnr-eventos", iniciarEventos);
    cada(".esc-pista", iniciarEscenas);
    cada(".bnr-parada", iniciarParada);
  });
})();

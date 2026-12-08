# Cambios del 8/12/2026: socios de Mi pase actualizados solos desde la planilla

## Qué cambia

- **La lista de socios de Mi pase se actualiza sola, cada hora,** desde la planilla de suscriptores de finanzas (pestañas PASAJEROS y PASAJEROS_MAIL). Quien tiene el vencimiento vigente queda al día; quien venció o ya no está en la planilla pasa a vencido. Ya no hace falta subir el Excel a mano en la administración (se puede seguir haciendo).
- **Ya está instalado y funcionando** en la planilla y en Supabase (8/12, 14:11): 52 personas leídas, 36 al día, ninguna fila con problemas. Como la web oficial y la de prueba usan la misma base, los datos ya se ven en subecanal.com.ar. Este cambio suma lo que falta en las páginas:
  - **Administración de Mi pase, pestaña Comunidad:** una línea con la última actualización («Última actualización: …, desde la planilla de suscriptores»). Si la planilla llegara casi vacía, la sincronización se frena, no da de baja a nadie y la línea lo avisa.
  - **Aviso para quien entra con un mail que no figura:** le explica que pruebe con el mail con el que paga en Mercado Pago, o que escriba a laplatasube@gmail.com para usar otro mail.
- **Otro mail para Mi pase:** si una persona paga con un mail y quiere usar otro, finanzas puede agregar en PASAJEROS_MAIL una columna «Mail Mi pase» y completar el mail nuevo solo en esa fila. Lo respetan la sincronización automática y la carga a mano del Excel.

## Archivos

| Archivo | Qué |
|---|---|
| `assets/mi-pase.js` | Línea de última actualización en la administración; aviso nuevo de mail no encontrado; columna «Mail Mi pase» en la carga del Excel |
| `assets/mi-pase-supabase.js` | Consulta de la última sincronización |
| `assets/mi-pase-datos.js` | Lo mismo para el modo demostración |
| `supabase/05-sincronizar-planilla.sql` | Funciones y tablas de la sincronización (**ya corrido** en Supabase) |
| `supabase/sincronizar-planilla.gs` | Script que va dentro de la planilla (**ya instalado**, archivo `Sincronizar.gs` del proyecto «Carga de comercios») |
| `supabase/LEEME.md` | Sección «Socios automáticos desde la planilla» |

No se tocaron `CNAME`, `build_site.py`, el menú ni las páginas generadas.

## Seguridad

- El script solo **lee** la planilla; nunca la modifica.
- Usa una clave secreta generada dentro de la planilla; en Supabase se guarda solo su huella. Sin esa clave nadie puede mandar una lista de socios.
- Freno: si la planilla trae menos de la mitad de los socios al día de hoy (con 10 o más), no se cambia nada.

## Pruebas

- La parte de Supabase, en una base de prueba: clave equivocada rechazada, freno, altas, renovaciones, bajas y permisos.
- El script, con la estructura real de la planilla y con la columna «Mail Mi pase».
- Instalación real del 8/12: primera sincronización correcta (cifras de arriba).
- Páginas en modo demostración (`mi-pase.html?demo`): aviso nuevo y administración sin errores en la consola.
- No se pudo probar desde acá la línea de última actualización con datos reales: verla en la administración después de publicar.

## Pendiente

- Confirmar que la corrida automática de cada hora aparece en la administración.
- El viejo script de la planilla (`Código.gs`, registro de comercios) guarda contraseñas a la vista en la hoja COMERCIOS, las manda por mail y apunta al verificador viejo de Netlify. Hoy los comercios entran por Mi pase: conviene revisarlo.

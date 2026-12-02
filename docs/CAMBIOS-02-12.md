# SUBE Canal: entrega del 2/12/2026 (Mi pase)

Informe para Nahuel. Cómo subirla: **INSTRUCCIONES.md**.

## 1. Auditoría

- La web oficial está igual que el **30/10** (último cambio: `2fd02c7`). La versión definitiva del 3/11 nunca se subió.
- Tampoco tiene la carpeta `.github`, así que **la web no se actualiza sola**: programación, comercios y logos siguen con los datos de octubre.
- Menú actual: Comunidad, Contenidos y Contacto. Noticias y Tienda ocultas. No existe Mi pase.

## 2. Qué se modificó

**Base:** la versión definitiva del 3/11, armada justo sobre la web oficial de hoy. Su detalle completo (header, Comunidad, Contenidos) está en el informe del 3/11 (`docs/CAMBIOS-03-11.md` de la web de prueba). En resumen:

- Header con clima, día y hora, también en celular. Textura de fondo más liviana y textos más legibles.
- Comunidad:
  - logos de comercios solo desde la planilla;
  - «Sorteos exclusivos para pasajerxs»;
  - botón «¿No te llegan nuestros correos? Revisá el mail de tu suscripción».
- Contenidos:
  - «Conduce: …» en verde, sin «alterna con»;
  - Umbrales con sus conductores, Especiales desde la planilla;
  - equipo de cada programa en un solo bloque.
- Publicación automática cada hora.

**Mi pase (nuevo en la oficial)**, igual que en la web de prueba:

- **Pasajerxs:** entran con el mail de su suscripción y ven su boleto, con la hora en vivo para que una captura no sirva. Nuevo: pueden guardarlo como ícono en el celular.
- **Comercios:** verifican con nombre y apellido si la persona está al día. Nuevo: ven cuántas verificaciones hicieron en el mes y en total (necesita el SQL 04).
- **Equipo:** credencial con QR, administración para cargar el Excel de socios y dar de alta comercios. Son páginas no publicadas.

**Lo que quedó igual que en la oficial:**

- Noticias y Tienda ocultas. No se generan las páginas de las notas.
- El panel de Redacción viene incluido, sin botón en ningún lado y sin activar.

**Logos de los programas:** se suman los 8 logos que mandó el equipo (Streaming Copa, Marcando la cancha, FIN, El amplificador, Estación Freak, ¿De qué viven?, Chicha y limonada y Umbrales). Se muestran sin el fondo blanco, sobre el negro de la web, todos en un espacio del mismo tamaño para que el texto quede alineado. Umbrales conserva su fondo blanco porque su letra azul oscuro no se lee sobre negro (si hay una versión clara, se reemplaza). Quedan como respaldo: si el logo de Drive de la planilla no se puede bajar, la web usa estos. La programación toma la última lectura real de la planilla (3/11).

**Arreglos:** la limpieza de logos ya no corta la publicación cuando encuentra una carpeta (es lo que la frenó en la web de prueba el 3/11).

Menú final: **Comunidad, Contenidos, Contacto, Mi pase**.

## 3. Archivos

El zip trae 84 archivos nuevos o cambiados, más `PEGAR-publicar-sitio.yml`. Los principales:

- `.github/workflows/publicar-sitio.yml`
- `build_site.py`, `style.css` y las páginas `.html` regeneradas
- `mi-pase.html`, `credencial.html`, `mi-pase.webmanifest`, `assets/mi-pase*.js`, `assets/credencial.js`, `assets/icono-*.png`
- `scripts/sync_planillas.py`, `scripts/optimizar_fotos.py`
- `supabase/`: estructura, mails, Redacción y resumen del comercio
- `redaccion/`: panel y notas (ocultos)

No trae `CNAME`.

## 4. Pruebas realizadas

- Simulé subir el zip encima de la web oficial actual: el sitio se genera sin errores y queda idéntico a esta entrega.
- Simulé la actualización automática con los logos de Drive privados y sin acceso a la planilla de comercios: avisa y sigue, no se corta.
- Capturas de Home y Mi pase en celular (375 px), tablet (820 px) y computadora (1440 px): sin desbordes.
- Mi pase en modo demostración:
  - pasajerx al día ve su boleto;
  - el comercio verifica a «Ana Demo» («✔ Al día») y el resumen suma la verificación.

**Sin verificar desde acá:**

- Mi pase con la base real de Supabase (socios cargados, cuentas de comercios, mails);
- la lectura en vivo de planillas y Drive;
- el atajo en un celular de verdad.

## 5. Pendiente

- Subir y activar Actions (INSTRUCCIONES, pasos 1 y 2).
- Supabase:
  - direcciones del dominio oficial;
  - Excel de socios al día;
  - alta de comercios;
  - SQL 04 (opcional).
- Logos de programas en Drive como privados: mientras sigan así, la web usa los logos que vienen en el zip. Si se comparten, conviene que en Drive estén estos mismos archivos.
- En la planilla:
  - link de la playlist de Umbrales cortado;
  - «Juan Pelis» (¿Juan Velis?);
  - confirmar el logo de Munay.

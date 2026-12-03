# Cambios del 3/12/2026: banners animados en la Home

## Qué cambia en la web

Los 4 espacios de publicidad de la Home, que hoy tienen imágenes fijas, pasan a tener banners animados con la estética SUBE (lima sobre oscuro, boleto troquelado, flecha):

| Espacio | Antes (imagen fija) | Ahora (animado) |
|---|---|---|
| Franja de arriba | «Sponsors oficiales» (Roots, Refugio 62, Tatana) | Franja que turna cada 10 s: **Todos a bordo** (boletos de los comercios adheridos), **Próxima parada** (programa que sigue y recorrido de la semana) y **Tu recorrido como pasajerx** (pasos y aportes) |
| Cuadrado 1 | Roots | **Roots**: logo, beneficio, productos y horarios (del zócalo de su PNT) |
| Cuadrado 2 | Librería Mascaró | **Sacá tu pasaje**: próximos eventos con cuenta regresiva. A la hora de inicio se sellan «VIAJE REALIZADO» y a las 48 h salen solos. Sin eventos, aparece **Próxima parada** en su lugar |
| Cuadrado 3 | Casa Chicha | **Casa Chicha**: con su manual de uso (magenta, turquesa, amarillo). La semana de un evento en Casa Chicha lo suma |

- Medidas: las mismas de los espacios actuales (franja de 1112 × 110 px en compu y 339 × 90 en celular; cuadrados de 357 × 357 en compu y 339 × 339 en celular).
- Datos: salen de las planillas (comercios y programación) y de dos archivos nuevos: `datos/eventos.json` (próximos eventos) y `datos/roots.json` (textos del banner de Roots). Nada escrito a mano en las páginas.
- Si el celular pide «reducir movimiento», los banners quedan quietos y legibles.
- Mascaró, Refugio 62 y Tatana dejan de tener imagen propia en la Home; siguen apareciendo en la tira de «Todos a bordo» y en Comunidad.

## Archivos

| Archivo | Qué |
|---|---|
| `build_site.py` | Bloque «BANNERS ANIMADOS» (genera los banners); la Home usa los banners en lugar de las imágenes fijas; `page_html` acepta `extra_head` (fuentes de los banners solo en la Home) |
| `style.css` | Bloque «Banners animados (12/2026)» al final; la regla general de «reducir movimiento» admite la vista previa con `?animar` |
| `assets/banners.js` | Animaciones: escenas, cuenta regresiva, sello, recorrido de la semana |
| `assets/banners/` | Flecha lima, logos y elementos de Casa Chicha y Roots, fotos de productos de Roots |
| `datos/eventos.json` | Próximos eventos (fecha, textos y colores de cada flyer) |
| `datos/roots.json` | Textos y colores del banner de Roots |
| `index.html` | Regenerada |

No se tocaron `CNAME`, el menú ni las otras páginas (se regeneraron iguales).

## Pruebas

- `python build_site.py --revisar` sin errores ni avisos.
- Home en compu (1440 px), tablet (768 px) y celular (375 px): sin desbordes, sin errores en la consola.
- Fechas simuladas (`index.html?ahora=2026-12-08T12:00:00-03:00`): sello «VIAJE REALIZADO», semana del karaoke en Casa Chicha y relevo por «Próxima parada» cuando no quedan eventos.

## Mantenimiento

- **Eventos:** cargar cada evento nuevo en `datos/eventos.json` (formato en el mismo archivo). Los que pasaron salen solos.
- Para ver la versión animada en una compu con «reducir movimiento» activado: agregar `?animar` a la dirección.

## Pendiente

- Link directo de las anticipadas de Vermú Interferencia (hoy, la portada de alltickets.com.ar).
- Fotos originales de los productos de Roots (las actuales son recortes del video).

## Actualización: Mascaró y Refugio 62 en lugar de Roots y Casa Chicha

| Espacio | Antes (banner animado) | Ahora (banner animado) |
|---|---|---|
| Cuadrado 1 | Roots | **Librería Mascaró**: alterna el beneficio («10% OFF para la comunidad») y el horario de atención |
| Cuadrado 3 | Casa Chicha | **Refugio 62**: alterna el beneficio («10% OFF para la comunidad») y el horario de atención |

- Son las piezas del equipo («Banners web SUBE 2»): las escenas se turnan subiendo cada 6 s, con un zoom suave y la flecha de SUBE. Todo el banner lleva a los beneficios de Comunidad.
- Archivos nuevos: `assets/banners/mascaro/`, `assets/banners/refugio62/`, `datos/banners-fotos.json` (imágenes y su texto alternativo). Cambian `build_site.py` (función `banner_fotos_html` y los cuadrados de la Home), `style.css` (bloque «7 y 8») e `index.html`.
- Los banners de Roots y Casa Chicha quedan en el código, listos para volver a usarse.
- Probado en compu (1440 px) y celular (375 px), sin desbordes ni errores en la consola.

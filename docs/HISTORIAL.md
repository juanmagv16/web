# SUBE Canal web: historial y contexto completo

Todo lo trabajado con Claude entre octubre y noviembre de 2026, para retomar el proyecto desde Claude Code sin perder nada. Complementa a `CLAUDE.md` (reglas y mapa del código): **leé los dos antes de empezar**.

Última actualización: 2/12/2026.

---

## 1. Personas y roles

- **Juanma** (`juanmagv16`): coordinación de SUBE Canal. Lleva la web de prueba y prepara las entregas. Prefiere explicaciones en lenguaje simple, sin tecnicismos, en castellano rioplatense.
- **Nahuel**: administra la web oficial (`subecanal/web` → subecanal.com.ar). Escribe los pedidos de cambios (`docs/pedidos-nahuel/`) y sube las entregas.
- Gerencia y coordinación aprueban textos (por ejemplo, la bajada de la Home la aprobó gerencia).

## 2. Las dos webs

| | Web de prueba | Web oficial |
|---|---|---|
| Repositorio | `juanmagv16/web` | `subecanal/web` |
| Dirección | `https://juanmagv16.github.io/web/` | `https://subecanal.com.ar` |
| Quién toca | Claude y Juanma, directo | **Solo Nahuel.** Claude nunca sube nada ahí |
| Redacción en el menú | Sí (`REDACCION_EN_MENU = True`) | No (oculta en `/redaccion`) |
| `CNAME` | No tiene | Tiene (el dominio) |

**Cómo llegan los cambios a la oficial:** zip con solo los archivos nuevos o cambiados (con sus carpetas, incluida `.github/`), más `INSTRUCCIONES.md` y un informe `docs/CAMBIOS-<fecha>.md`. A futuro se propuso usar pull requests desde la web de prueba, si Nahuel acepta.

## 3. Cronología

| Fecha | Qué se hizo | Dónde está el detalle |
|---|---|---|
| 25–26/10 | **Noticias** con notas en Markdown, jerarquía (principal, destacada, normal), videos de YouTube. **Mi pase** con Supabase: login como el de BAGSA, credencial con QR, verificación para comercios, accesos ocultos del equipo. Lectura de planillas (programación y comercios), logos en WebP. Se probó un panel con Decap/Sveltia CMS (autenticación en Cloudflare): **se descartó**. | historial de commits |
| 28/10 | Primer pedido de Nahuel (`docs/pedidos-nahuel/0-…`): optimización, ocultar Noticias, Tienda y Mi pase en la oficial. | `docs/INFORME-CAMBIOS.md` |
| 29/10 | Segunda entrega: tipografía (Anton y Roboto), textura de fondo visible, logo del header, publicación automática cada hora. | `docs/CAMBIOS-29-10.md` |
| 30/10 | Nahuel sube esas entregas a la oficial (commit `2fd02c7`), **sin la carpeta `.github`**: por eso los datos y logos dejaron de actualizarse. | |
| 3/11 | **Panel de Redacción propio** en `/redaccion` (reemplaza a Decap). **Versión definitiva** con los pedidos 1, 2 y 3 de Nahuel (generales y header, Comunidad, Contenidos) más Noticias, Mi pase y Redacción. Se entregó como zip de 81 archivos. En la web de prueba: Redacción visible en el menú y arreglo de la publicación automática (se cortaba por una carpeta vieja de logos). | `docs/CAMBIOS-03-11.md`, `INSTRUCCIONES.md` |
| 9/11 | `CLAUDE.md` con reglas y guía del proyecto. | `CLAUDE.md` |
| 10/11 | Análisis de Cenital, Futurock, Indie Hoy, Tiempo Argentino, Club La Nación, elDiarioAR y Gelatina. **Mejoras en la web de prueba:** Home jerarquizada, Comunidad en grilla con filtro por rubro, preguntas frecuentes, tarjetas de programas, Contacto con tres caminos, «Sumá tu comercio», cartel con QR, atajo de Mi pase en el celular y resumen de verificaciones para comercios. **Todavía no se entregaron a la oficial.** | `docs/CAMBIOS-10-11.md` |
| 2/12 | Se confirma que la oficial sigue igual que el 30/10 (nunca se subió lo del 3/11). **Entrega «Mi pase»**: versión definitiva del 3/11 + Mi pase (con atajo y resumen del comercio), Noticias oculta, Redacción sin botón, arreglo de logos. Rama `entrega-mi-pase` en la web de prueba. | `docs/CAMBIOS-02-12.md` |
| 17/11 | Pregunta: ¿replicar WordPress? Recomendación: **no migrar a WordPress** (costo de hosting, seguridad, rehacer todo). Conviene **ampliar el panel de Redacción a un panel de administración** (textos, imágenes, secciones del menú, usuarios con roles). Quedó esperando qué quiere poder editar el equipo primero. | sección 7 |

## 4. Decisiones tomadas (no volver a discutir sin motivo)

**Arquitectura**
- Sitio estático en GitHub Pages + Supabase para cuentas + GitHub Actions para regenerar. Costo cero. **No WordPress.**
- Las planillas de Google son la fuente de programas y comercios. Se leen, nunca se escriben desde la web.
- El panel de Redacción es propio, con la estética SUBE (no Decap, no Cloudflare).

**Diseño**
- Anton para títulos, menú, botones, etiquetas, horarios y nombres de programas. Roboto para los textos largos.
- Paleta (en `style.css`, `:root`): negro `#0b0b0b`, tarjetas `#151512`, verde lima `#c1ff00`, blanco `#f5f5f0`, gris `#a8a8a2`, gris tenue `#8d8d87` (subido de contraste el 3/11). Bordes redondeados de 18 px.
- Textura de fondo `assets/textura.jpg`. En celular vertical se usa un recorte cuadrado (`textura-movil.webp`).
- Clima y hora en el header con el formato «⛅ 21° · MAR 14:33». En celular va en dos renglones arriba a la izquierda.
- Lenguaje inclusivo con x: pasajerxs, pasajerx.

**Textos aprobados que no se cambian**
- Bajada de la Home: «Somos un canal platense hecho a pulmón. Creamos contenidos, generamos encuentros y construimos comunidad alrededor de la cultura local.»
- Sorteos: título «Sorteos exclusivos para pasajerxs», se mantiene la descripción.
- Botón del mail: «¿No te llegan nuestros correos? Revisá el mail de tu suscripción».

**Contenidos**
- Debajo del nombre de cada programa va «Conduce: …» en verde. **No** se muestra «Cada dos semanas, alterna con…».
- Especiales sale de su fila de la planilla y lleva a su playlist. No tiene página propia.
- En los perfiles, el equipo va en un solo bloque arriba del video, sin links de Instagram por persona.

**Menú**
- Oficial: Home, Comunidad, Contenidos, Noticias, Mi pase, Contacto. Tienda oculta. Redacción sin botón.
- Prueba: además, Redacción.

**Redacción**
- Puede publicar cualquier persona activa en la tabla `redaccion`.
- Secciones fijas más «Otra».
- La firma se completa sola y se puede editar.
- Las notas publicadas solo las borra el equipo.

## 5. Datos técnicos de referencia

**Planillas** (en `datos/fuentes.json`)
- Comercios: `1T7-2AKnZ1Ss7LwBhUYtFCkPZxjxFTJ3yF6EhMgFnD7M`. Columnas: Nombre, Rubro, Instagram, Beneficio, Graficas (logo), Ubicación.
- Programación: `1sf038ryCAifTFDUtAlhzYzwXquH3moezDdh43rLs2to`. Columnas: nombre, descripcion, logo, playlist, dia_semana, hora, frecuencia, frecuencia_dias, fecha_referencia, activo, temporada, instagram_a1, conductor_b1–b3, produccion_c1–c2, columnista_d1–d4.
- Las dos tienen que estar compartidas como «Cualquier persona con el vínculo: Lector», y los logos de Drive también.

**Banners de sponsors (Home)**
- Cuadrados: 3 debajo de la franja; se ven hasta 357 px (compu) y 339 px (celular). Pedir 720 × 720 px.
- Franja «Sponsors oficiales»: se arma con piezas: título 628 × 396 px y logos cuadrados con fondo transparente (se ven a 84 px; pedir 600 × 600 px).

**Supabase**
- Proyecto `tbxiihqlumvmiirmlkty`. La clave pública está en `assets/mi-pase-config.js` y es pública a propósito.
- SQL, en orden:
  - `01-estructura.sql`: tablas `socios`, `comercios`, `equipo`, `redaccion`, `portal_enlaces`, `busquedas` y reglas RLS.
  - `03-redaccion-notas.sql`: tabla `notas` y funciones `puede_redactar()` y `mi_nombre_redaccion()`.
  - `04-comercio-resumen.sql`: función `mi_resumen_comercio()`.
- Mails: `02-mails.md`.
- Función «redaccion» (Deno), en `supabase/funciones/redaccion/`:
  - Escribe las notas `.md` y las fotos en el repositorio a través de la API de GitHub.
  - Secrets: `GITHUB_TOKEN` (fine-grained, Contents read/write), `GITHUB_REPO` y `GITHUB_BRANCH`.
  - «Verify JWT» tiene que estar apagado.
  - Todo paso a paso en `supabase/LEEME.md`.
- **Las claves secretas las crea y las carga Juanma o Nahuel. Claude nunca las pide ni las escribe.**

**Formato de las notas** (`redaccion/*.md`)
- Encabezado YAML: titulo, seccion, fecha, bajada, autor, imagen, epigrafe, video, portada (Foto o Video), jerarquia (Principal, Destacada o Normal), publicar.
- Cuerpo en Markdown simple: párrafos, `## ` intertítulos, `> ` citas, listas, `![alt](src)`. Un link de YouTube solo en un párrafo se muestra como video.

**Probar la web sin internet completa**
- `mi-pase.html?demo` abre Mi pase en modo demostración, con personas y comercios inventados. Las cuentas de prueba aparecen en la misma pantalla («Cuentas para probar») y lo que se prueba queda solo en el navegador.
- Para capturas, Playwright con anchos de 375, 820 y 1440 px.

## 6. Pendientes

**Para Juanma o Nahuel (fuera del código)**
- [ ] Nahuel: subir la entrega del 2/12 (Mi pase) a la oficial, verificar `.github/workflows/publicar-sitio.yml` y que Actions tenga tilde verde.
- [ ] Supabase para Mi pase en la oficial: Site URL del dominio, Excel de socios al día, alta de comercios.
- [ ] Logos de programas en Drive como privados: pasarlos a «Cualquier persona con el vínculo: Lector». Afecta a Streaming Copa, Marcando la cancha, El amplificador, Estación Freak, ¿De qué viven?, Chicha y limonada y Umbrales.
- [ ] En la planilla:
  - link de la playlist de Umbrales cortado;
  - «Juan Pelis» (¿Juan Velis?) en Chicha y limonada;
  - confirmar el logo de Munay.
- [ ] Supabase:
  - Site URL y Redirect URLs del dominio oficial;
  - activar Redacción (SQL 03, función, Secrets);
  - correr el SQL 04.
- [ ] Textos por definir:
  - nombres de los planes de aporte;
  - más preguntas frecuentes;
  - qué 4 comercios van en la Home;
  - revisar los textos de «Sumá tu comercio» y del cartel.
- [ ] Revisar que la publicación automática de la web de prueba siga corriendo. La última publicación registrada es del 10/11.

**Para hacer con Claude**
- [ ] Entregar a la oficial las mejoras del 10/11, cuando las aprueben (zip + `INSTRUCCIONES.md` + informe, con `REDACCION_EN_MENU = False`).
- [ ] Actualizar las acciones del workflow que usan Node 20.
- [ ] Aviso «EN VIVO» en la Home. Necesita una columna de duración u hora de fin en la planilla.
- [ ] Mails de bienvenida y mensual de beneficios. Falta elegir la herramienta.
- [ ] Redacción: programar notas, paso de «lista para revisar», aviso de nota abierta por otra persona. Necesita el panel activo en Supabase.
- [ ] **Panel de administración tipo WordPress** (sección 7).

## 7. Próximo proyecto propuesto: panel de administración

Idea aprobada en principio el 17/11 (falta definir por dónde empezar): convertir `/redaccion` en un panel con el mismo login y la misma estética, con:
- **Noticias:** ya existe.
- **Textos de la web:** bloques editables de la Home, Comunidad, Contacto y preguntas frecuentes. Saldrían de `build_site.py` a un archivo de datos, por ejemplo `datos/textos.json`.
- **Imágenes:** banners y sponsors.
- **Secciones:** mostrar u ocultar pestañas (hoy, `SECCIONES_OCULTAS` y `REDACCION_EN_MENU` en `build_site.py`).
- **Usuarios y roles:** administrador, editor y redactor.

Funciona igual que Redacción: el panel guarda en el repositorio mediante la función de Supabase y GitHub Actions regenera la web en uno o dos minutos. Programas y comercios siguen saliendo de las planillas.

**Antes de empezar:** preguntarle a Juanma qué quieren poder editar primero y activar Redacción en Supabase.

## 8. Lecciones aprendidas

- **Carpeta `.github`:** al subir archivos arrastrando en GitHub, las carpetas que empiezan con punto suelen no subirse. Siempre verificar que esté `.github/workflows/publicar-sitio.yml`.
- **Archivos sueltos:** si se arrastran archivos sueltos en vez de carpetas, quedan todos en la raíz. Pasó el 3/11 en la web de prueba.
- **Uniones de versiones:** dejaron restos (`=======`, llaves sin cerrar) en `style.css` que anulaban todos los estilos nuevos. Después de unir, contar las llaves y buscar marcas de conflicto.
- **Publicación congelada:** si la publicación automática falla, la web queda en la última versión buena sin avisar. Mirar Actions después de cada cambio.
- **Qué no se puede verificar desde Claude en la nube:** Google Sheets, Drive, YouTube y la web publicada. Desde Claude Code en la computadora de Juanma sí se puede.

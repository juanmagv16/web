# SUBE Canal web: historial y contexto completo

Todo lo trabajado con Claude entre octubre y noviembre de 2026, para retomar el proyecto desde Claude Code sin perder nada. Complementa a `CLAUDE.md` (reglas y mapa del código): **leé los dos antes de empezar**.

Última actualización: 8/12/2026.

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
| 2/12 | **Entrega «Mi pase» a la oficial.** La oficial seguía igual que el 30/10 (nunca se subió lo del 3/11). Se armó la entrega: versión definitiva del 3/11 + Mi pase (atajo y resumen del comercio) + los 8 logos de programas (transparentes, en `assets/programas-propios/`, con prioridad sobre Drive) + arreglo de logos. Noticias y Tienda ocultas, Redacción sin botón. Juanma la subió arrastrando archivos sueltos (quedaron 85 en la raíz); se arregló con la **propuesta de cambio #3** desde la rama `arreglo-oficial` de la web de prueba, aprobada desde la cuenta de SUBE. La publicación automática de la oficial ya corre sola. | `docs/CAMBIOS-02-12.md` |
| 2/12 | **Mi pase con datos reales.** La tabla `socios` de Supabase ya tiene personas cargadas; casi todas con «vigente hasta» de noviembre (hoy figuran vencidas) y nadie activó su cuenta todavía. Se armó la planilla del mes desde el archivo de finanzas (51 personas: 40 activas, 11 vencidas) para cargar en la administración. Documento **«Mapa de datos de SUBE»** (Claude Docs) con el gráfico de dónde sale cada dato. | sección 5 |
| 2/12 | **Identidad gráfica.** Se revisó la carpeta de identidad del equipo en Drive (201 archivos) y se armó el sistema de diseño **«SUBE · Identidad gráfica»** (artifact de tipo Design System): paleta, Syne + Inter para piezas, Anton + Roboto para la web, 14 logos, boletos de Comunidad, referencias de movimiento y fichas animadas (boleto y tira, zócalo de suscripción, cartel de recorrido, franja de portada, botón). Ideas para 5 banners animados (sección 9). | sección 9 |
| 8/12 | **Socios automáticos.** La planilla de suscriptores de finanzas (Google Sheets, privada, la editan a mano) actualiza Mi pase cada hora con un script de Apps Script que vive en la planilla y solo la lee (`supabase/sincronizar-planilla.gs`) + `supabase/05-sincronizar-planilla.sql`. Clave secreta generada en la planilla (en Supabase se guarda solo su huella). Freno si llega menos de la mitad de los activos. La administración muestra la última actualización. Columna opcional **«Mail Mi pase»** en PASAJEROS_MAIL para quien paga con un mail y usa otro (también en la carga a mano del Excel); el aviso de Mi pase le explica a la persona cómo pedirlo. Probado en una base local y con la estructura real de la planilla. **Instalado el 8/12** (Juanma): primera corrida OK, 52 personas, 36 al día, 1 nueva, 5 pasaron a vencidas, ninguna fila salteada. El script está en el proyecto de Apps Script «Carga de comercios» de la planilla, archivo `Sincronizar.gs`, junto al viejo `Código.gs` (registro de comercios, al que se le agregó la llave final que le faltaba). | `supabase/LEEME.md` |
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

**Mi pase: cómo se decide quién está al día**
- Al día = `estado` «activo» **y** «vigente hasta» igual o posterior a hoy (hora de Argentina). Sin fecha cuenta como al día.
- La lista se actualiza cargando el Excel del mes en la administración (pestaña «Cargar Excel»). El archivo de finanzas trae dos hojas, PASAJEROS (número, nombre y apellido, vencimiento) y PASAJEROS_MAIL (número, nombre, mail), que se unen por el número de pasajerx. La hoja «Hoja 4» es una lista vieja: no se usa.
- Plantilla: columnas Nombre, Apellido, Mail, Estado (Activo/Inactivo), Vigente hasta (dd/mm/aaaa).
- La administración está en la página con nombre aleatorio que figura en `ACCESO_GESTION` (`build_site.py`). Entra quien tenga su mail en la tabla `equipo`; hoy, la cuenta de SUBE. **Nunca escribir la contraseña en documentos ni chats.**
- Alta de comercios: pestaña «Comercios» con nombre y mail; el comercio activa su cuenta desde Mi pase → «Verificar membresías» → «Primera vez».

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
- [x] Entrega del 2/12 (Mi pase) subida a la oficial y arreglada con la propuesta de cambio #3.
- [ ] Confirmar en subecanal.com.ar que se vean Mi pase, el clima y los logos (no se pudo ver desde Claude).
- [x] Instalar la sincronización automática de socios (hecho 8/12). Falta confirmar que la corrida automática de cada hora aparezca en la administración («última actualización»).
- [ ] Revisar el viejo `Código.gs` de la planilla (registro de comercios): guarda contraseñas a la vista en la hoja COMERCIOS, las manda por mail y apunta al verificador viejo de Netlify. Hoy los comercios entran por Mi pase.
- [ ] Supabase para Mi pase en la oficial: Site URL `https://subecanal.com.ar/mi-pase.html`, cargar la planilla de socios de diciembre, dar de alta a los comercios.
- [ ] Cambiar la contraseña de la cuenta de administración (se escribió en un chat) y pasarla al equipo solo por privado.
- [ ] Sumar los mails del equipo a la tabla `equipo` de Supabase, para que cada uno entre con su cuenta.
- [ ] No aprobar las propuestas de cambio #1 y #2 de subecanal/web: traen la versión de prueba completa.
- [ ] Borrar las ramas temporales `traer-logos` e `identidad-grafica` de la web de prueba (Branches → tachito).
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

- **Subir arrastrando archivos sueltos los deja en la raíz** (pasó dos veces: en la prueba el 3/11 y en la oficial el 2/12). Hay que descomprimir y arrastrar las carpetas. Mejor todavía: pasar los cambios como propuesta de cambio (pull request) desde la web de prueba, como se hizo el 2/12.
- **Drive no se puede leer desde Claude en la nube**, pero sí desde GitHub Actions: con un paso temporal en una rama se bajan carpetas públicas de Drive (logos, identidad). Instagram tampoco se puede leer desde la nube: pedir el texto o una captura.
- **Un logo público en Drive pisa al propio** si no está en `assets/programas-propios/`.

- **Carpeta `.github`:** al subir archivos arrastrando en GitHub, las carpetas que empiezan con punto suelen no subirse. Siempre verificar que esté `.github/workflows/publicar-sitio.yml`.
- **Archivos sueltos:** si se arrastran archivos sueltos en vez de carpetas, quedan todos en la raíz. Pasó el 3/11 en la web de prueba.
- **Uniones de versiones:** dejaron restos (`=======`, llaves sin cerrar) en `style.css` que anulaban todos los estilos nuevos. Después de unir, contar las llaves y buscar marcas de conflicto.
- **Publicación congelada:** si la publicación automática falla, la web queda en la última versión buena sin avisar. Mirar Actions después de cada cambio.
- **Qué no se puede verificar desde Claude en la nube:** Google Sheets, Drive, YouTube y la web publicada. Desde Claude Code en la computadora de Juanma sí se puede.

## 9. Banners animados de la web (ideas del 2/12, para hacer en Claude Code)

Base: el sistema de diseño «SUBE · Identidad gráfica» (boleto de Comunidad, zócalo, cartel de recorrido). Todos en HTML y CSS, con los datos de las planillas, sin movimiento si el celular pide «reducir movimiento», y exportables a MP4 para el vivo.

1. **Tira de comercios.** Los boletos de los 17 comercios adheridos pasan en fila; cierra con el boleto «Subite a la comunidad» y el botón «Quiero ser pasajerx».
2. **Beneficios de sumarte.** Cartel de recorrido con «paradas»: beneficios en comercios, sorteos todos los meses, Mi pase en el celular, sostener el canal. Cierra con los aportes ($5.000 o $7.500 por mes, o aporte único).
3. **Casa Chicha.** Boleto propio que se troquela: 10% en birras y 10% en talleres (por cupo).
4. **Programación.** Cartel «Próxima parada» que muestra el programa que sigue con su logo, día y hora, y recorre la semana.
5. **Próximos eventos.** Boletos de entrada que rotan, ordenados por fecha, con cuenta regresiva; después de la fecha se sellan «VIAJE REALIZADO» y salen solos. Eventos cargados al 2/12 (de los posteos de Instagram):
    - **4/12, desde las 19 h · Vermú Interferencia 6 años + cierre de la 10.ª temporada de El Amplificador.** Bar de Fábrica, 64 n.º 523 entre 5 y 6. Transmisión en vivo por SUBE Canal. Conversatorio sobre los oficios detrás de escena, balance 2026 con columnistas, mano a mano con Interferencia y acústico de El Tío Valen. Últimas anticipadas en alltickets.com.ar; capacidad ultra limitada.
    - **Jueves 10/12, 20 h · «Pop para divertirse vol. II, edición karaoke».** Último programa del año de Chicha y Limonada, en Casa Chicha (15 y 61). Entrada libre y gratuita. Con Mercds, Mora de Marco, Piki Pilar, Gabo, Francesca, Rara, Kiki Victoria, Dieki, Srta. Novio y Estefantastik, Sil Dagna y Mica Cortese, Teo Roux y Santina.

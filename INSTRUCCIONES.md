# SUBE Canal: cómo subir la entrega del 2/12 (Mi pase)

Para Nahuel (administración web) · 2/12/2026

Esta entrega suma a la web publicada:

- **Mi pase**, en el menú: el boleto para quienes aportan a la comunidad y la verificación para los comercios adheridos;
- los pedidos de **Generales y header**, **Comunidad** y **Contenidos** (los tres archivos de octubre), que todavía no estaban en la web;
- la **actualización automática**: cada hora se leen las planillas, se bajan los logos y se publica.

**Noticias** y **Tienda** siguen ocultas. El panel de **Redacción** viene incluido pero sin ningún botón: queda listo para cuando se active.

Qué cambió, en detalle: `docs/CAMBIOS-02-12.md`.

## Paso 1 · Subir los archivos (una sola vez)

1. Descomprimí el .zip en tu computadora. Trae solo los archivos nuevos o cambiados (menos de 100, así entran en una sola subida).
2. En github.com/subecanal/web tocá **Add file → Upload files**.
3. Abrí la carpeta descomprimida, seleccioná **todo lo que hay adentro, carpetas incluidas**, arrastralo y tocá **Commit changes**.
   - No arrastres archivos sueltos: tienen que ir las carpetas (`assets`, `programas`, `supabase`, etc.) para que cada archivo quede en su lugar.
   - Lo que tiene el mismo nombre se reemplaza; no hace falta borrar nada.
   - El archivo `CNAME` (el dominio) no viene en el zip y queda como está.
4. **Lo más importante:** entrá a la carpeta `.github/workflows/` del repositorio y fijate que esté `publicar-sitio.yml`.
   - Las carpetas que empiezan con punto suelen no subirse al arrastrar. Sin ese archivo, la web no se actualiza sola desde las planillas.
   - Si no está: **Add file → Create new file**, escribí como nombre `.github/workflows/publicar-sitio.yml`, pegá el contenido de `PEGAR-publicar-sitio.yml` (viene en el zip, a la vista) y tocá **Commit changes**.

## Paso 2 · Activar la publicación automática (una sola vez)

1. **Settings → Pages → Build and deployment → Source:** elegí **GitHub Actions**.
2. En esa pantalla, revisá que **Custom domain** diga `subecanal.com.ar` y que **Enforce HTTPS** esté tildado.
3. **Settings → Actions → General:**
   - **Allow all actions and reusable workflows**.
   - En «Workflow permissions», **Read and write permissions** → **Save**.
4. **Actions → Publicar el sitio → Run workflow**. En uno o dos minutos tiene que aparecer un tilde verde.
   - Si aparece una cruz roja, abrí el intento y mandá una captura del paso que falló.

## Paso 3 · Mi pase en el dominio oficial (Supabase)

Mi pase usa la misma cuenta de Supabase que la versión de prueba (proyecto `sube-mi-pase`). Los pasos completos están en `supabase/LEEME.md`. Lo mínimo para la web oficial:

1. **Direcciones.** **Authentication → URL Configuration**:
   - **Site URL:** `https://subecanal.com.ar/mi-pase.html`
   - **Redirect URLs:** que estén `https://subecanal.com.ar/mi-pase.html` y `https://juanmagv16.github.io/web/mi-pase.html` (la de prueba).
   - Sin esto, los links de los mails (activar cuenta, recuperar contraseña) llevan a la versión de prueba.
2. **Lista de socios al día.** Desde la página de administración de Mi pase (su dirección no publicada está en `ACCESO_GESTION`, dentro de `build_site.py`), el equipo carga el Excel del mes.
   - Si la lista está vacía o vieja, a quien aporta le va a decir que no figura.
3. **Comercios.** Desde la misma administración se dan de alta los comercios con el mail con el que van a entrar. Cada comercio activa su cuenta desde Mi pase → «Verificar membresías» → primera vez.
4. **Opcional:** para que cada comercio vea cuántas verificaciones hizo, en **SQL Editor** pegá todo `supabase/04-comercio-resumen.sql` y tocá **Run**. Mientras no se haga, la web funciona igual y ese resumen no aparece.

## Paso 4 · Probar

1. Abrí `https://subecanal.com.ar/mi-pase.html?demo`: es el modo demostración, con personas y comercios inventados. Las cuentas para probar aparecen en la misma pantalla y nada de lo que hagas ahí toca los datos reales.
2. Después probá con una cuenta real: alguien de la comunidad («Ver mi boleto») y un comercio («Verificar membresías»).

## Planillas

Siguen siendo las mismas dos (Comercios y Programación), compartidas como **«Cualquier persona con el vínculo: Lector»**. Los logos de comercios de Drive también tienen que estar compartidos así. Los logos de los programas ahora salen de la carpeta `assets/programas-propios/` (los entregó el equipo): para cambiar uno, se reemplaza el archivo ahí.

## Interruptores (en `build_site.py`)

| Qué | Dónde | Hoy |
|---|---|---|
| Secciones ocultas | `SECCIONES_OCULTAS` | Noticias y Tienda |
| Botón «Ver qué tan cerca están» | `GEOLOCALIZACION_ACTIVA` | Apagado |
| Franja con logos de programas en la Home | `FRANJA_PROGRAMAS_ACTIVA` | Apagada |

Después de cambiar un interruptor alcanza con subir el archivo: GitHub regenera la web solo.

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Genera TODO el sitio de Sube Canal a partir de plantillas compartidas
(header, footer, nav) para que cada página quede consistente.

Correr con: python3 build_site.py
Vuelve a escribir: index.html, comunidad.html, contenidos.html,
noticias.html, tienda.html, contacto.html, y todos los archivos
dentro de programas/.

Para agregar/editar el contenido de un programa, buscar el diccionario
PROGRAMS más abajo.
"""
import os
import html
import re
import sys

ROOT = os.path.dirname(__file__)

# ============================================================
# ICONOS (SVG inline, se reusan en header/footer/tarjetas)
# ============================================================
IG_ICON = '<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"></rect><circle cx="12" cy="12" r="4"></circle><circle cx="17.3" cy="6.7" r="1"></circle></svg>'
IG_ICON_16 = IG_ICON.replace('width="14" height="14"', 'width="16" height="16"')
MAIL_ICON = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"></rect><path d="M3 7l9 6 9-6"></path></svg>'
TIKTOK_ICON = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M14 3v10.5a3.5 3.5 0 1 1-3-3.46"></path><path d="M14 3c.3 2.2 2 4 4.5 4.2"></path></svg>'
X_ICON = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 4l16 16M20 4L4 20"></path></svg>'
YOUTUBE_ICON = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2.5" y="5.5" width="19" height="13" rx="3.5"></rect><path d="M10.5 9.2v5.6l5-2.8-5-2.8z" fill="currentColor" stroke="none"></path></svg>'
CHEVRON_ICON = '<svg class="chevron" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 9l6 6 6-6"></path></svg>'
ARROW_LEFT_ICON = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M15 6l-6 6 6 6"></path></svg>'
ARROW_RIGHT_ICON = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M9 6l6 6-6 6"></path></svg>'
PIN_ICON = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 21s7-6.6 7-12a7 7 0 1 0-14 0c0 5.4 7 12 7 12z"></path><circle cx="12" cy="9" r="2.5"></circle></svg>'
TICKET_ICON = '<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 8a2 2 0 0 0 2-2h14a2 2 0 0 0 2 2v2a2 2 0 0 0 0 4v2a2 2 0 0 0-2 2H5a2 2 0 0 0-2-2v-2a2 2 0 0 0 0-4z"></path><path d="M9 6v12" stroke-dasharray="2 2"></path></svg>'
BACK_ICON = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M15 18l-6-6 6-6"></path></svg>'
BURGER_ICON = '''<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">
        <g class="line-open"><path d="M4 6h16M4 12h16M4 18h16"></path></g>
        <g class="line-close"><path d="M5 5l14 14M19 5L5 19"></path></g>
      </svg>'''

NAV_ITEMS = [
    ("comunidad", "Comunidad", "comunidad.html"),
    ("contenidos", "Contenidos", "contenidos.html"),
    ("noticias", "Noticias", "noticias.html"),
    ("tienda", "Tienda", "tienda.html"),
    ("contacto", "Contacto", "contacto.html"),
    ("mipase", "Mi pase", "mi-pase.html"),
]

# Secciones ocultas al público por ahora. Para volver a mostrar una,
# sacala de esta lista y regenerá el sitio (python3 build_site.py):
# vuelven su link en el menú, sus accesos y su página completa.
# Mientras está oculta, su página redirige a la Home y no aparece en Google.
SECCIONES_OCULTAS = {"noticias", "tienda"}


def visible(seccion):
    return seccion not in SECCIONES_OCULTAS


def up(depth):
    """Prefijo relativo según la profundidad de la página (0 = raíz)."""
    return "../" * depth


def nav_links_html(depth, active):
    links = []
    for key, label, href in NAV_ITEMS:
        if not visible(key):
            continue
        classes = []
        if key == active:
            classes.append("is-current")
        if key == "mipase":
            classes.append("nav-pass")
        cls = ' class="{}"'.format(" ".join(classes)) if classes else ""
        links.append('<a href="{u}{href}"{cls}>{label}</a>'.format(u=up(depth), href=href, cls=cls, label=label))
    return "\n      ".join(links)


def header_html(depth, active):
    return '''<header class="site-header">
  <div class="wrap">
    <div class="header-weather" id="header-weather" role="group" hidden></div>
    <a href="{u}index.html" class="brand"><img src="{u}assets/logo.png" alt="Sube Canal" width="269" height="104"></a>
    <nav class="nav-links" id="nav-links">
      {links}
    </nav>
    <button class="nav-toggle" id="nav-toggle" aria-label="Abrir menú" aria-expanded="false" aria-controls="nav-links">
      {burger}
    </button>
  </div>
</header>'''.format(u=up(depth), links=nav_links_html(depth, active), burger=BURGER_ICON)


def footer_html(depth):
    u = up(depth)
    return '''<footer>
  <div class="wrap">
    <div class="footer-strip">
      <picture>
        <source srcset="{u}assets/colectivo.webp" type="image/webp">
        <img class="footer-bus" src="{u}assets/colectivo.png" alt="Sube Canal — un viaje colectivo" width="919" height="288" loading="lazy" decoding="async">
      </picture>
      <div class="footer-channels">
        <a href="mailto:laplatasube@gmail.com">{mail}<span>laplatasube@gmail.com</span></a>
        <a href="https://www.instagram.com/subecanal" target="_blank" rel="noopener">{ig}<span>Instagram</span></a>
        <a href="https://www.tiktok.com/@subecanal" target="_blank" rel="noopener">{tiktok}<span>TikTok</span></a>
        <a href="https://x.com/SUBEcanal" target="_blank" rel="noopener">{x}<span>X</span></a>
        <a href="https://www.youtube.com/@subecanal" target="_blank" rel="noopener">{yt}<span>YouTube</span></a>
      </div>
    </div>
  </div>
</footer>'''.format(u=u, mail=MAIL_ICON, ig=IG_ICON_16, tiktok=TIKTOK_ICON, x=X_ICON, yt=YOUTUBE_ICON)


def page_html(title, description, body, depth, active, extra_scripts=None, body_id=None, noindex=False, extra_head=""):
    extra_scripts = extra_scripts or []
    scripts = "\n".join('<script src="{u}assets/{s}"></script>'.format(u=up(depth), s=s) for s in extra_scripts)
    return '''<!DOCTYPE html>
<html lang="es-AR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{description}">{robots}
<link rel="icon" href="{u}assets/logo.png">
<link rel="manifest" href="{u}mi-pase.webmanifest">
<link rel="apple-touch-icon" href="{u}assets/icono-192.png">
<meta name="theme-color" content="#0b0b0b">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" href="{u}assets/fonts/Anton-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&display=swap">
<link rel="stylesheet" href="{u}style.css">{extra_head}
</head>
<body>

{header}

<main{body_id_attr}>
{body}
</main>

{footer}

<script src="{u}assets/nav.js"></script>
<script src="{u}assets/weather.js"></script>
{scripts}
</body>
</html>
'''.format(
        title=title,
        description=description,
        robots='\n<meta name="robots" content="noindex, nofollow">' if noindex else "",
        u=up(depth),
        header=header_html(depth, active),
        body_id_attr=(' id="' + body_id + '"') if body_id else "",
        body=body,
        footer=footer_html(depth),
        scripts=scripts,
        extra_head=("\n" + extra_head) if extra_head else "",
    ).replace("\n\n\n", "\n\n")


def write(path, html):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)
    print("generado:", path)


# ============================================================
# HOME (index.html)
# ============================================================
LIVE_PLAYLIST_ID = "PLYT7ujTIBmWat3a4FBqiq8kWbAD_kybd5"

HOME_BODY = '''{franja_programas}  <section class="hero">
    <div class="wrap">
      <div>
        <h1>Subite a este<br><span class="accent">viaje colectivo</span></h1>
        <div class="hero-sub">
          <p>Somos un canal platense hecho a pulmón. Creamos contenidos, generamos encuentros y construimos comunidad alrededor de la cultura local.</p>
          <p>La Comunidad de Pasajerxs sostiene SUBE todos los meses. Sumándote, vos también sos parte y accedés a beneficios en una red de espacios amigos.</p>
        </div>
        <div class="hero-actions">
          <a href="comunidad.html#asociate" class="btn btn-primary">Quiero ser pasajerx</a>
          <a href="comunidad.html#beneficios" class="btn btn-ghost">Ver beneficios</a>
        </div>
      </div>

      <div class="hero-player">
        <p class="hero-player-label">Último programa</p>
        <div class="video-embed">
          <iframe
            src="https://www.youtube.com/embed/videoseries?list={list_id}"
            title="SUBE — último programa"
            loading="lazy"
            allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
            allowfullscreen>
          </iframe>
        </div>

        <div class="next-stop" id="next-stop" aria-live="polite" data-perfiles="{perfiles}" hidden></div>
      </div>
    </div>
  </section>

{noticias_destacadas}  <section class="sponsors">
    <div class="wrap">
      <!-- Banners animados (12/2026): franja que turna 3 banners y 3 cuadrados.
           Se generan en build_site.py (bloque «BANNERS ANIMADOS») con los datos de datos/. -->
      <div class="sponsor-slots">
{banner_franja}

        <div class="sponsor-slot-row">
{banner_cuadros}
        </div>
      </div>
    </div>
  </section>
'''

# "Noticias destacadas" de la Home: las 3 primeras notas de Noticias.
NOTICIAS_DESTACADAS = '''  <section class="featured-news">
    <div class="wrap">
      <div class="section-head">
        <h2>Noticias destacadas</h2>
        <a class="section-head-link" href="noticias.html">Ver todas las noticias →</a>
      </div>
      <div class="news-grid">
{featured_news}
      </div>
    </div>
  </section>

'''

# ============================================================
# BENEFICIOS (beneficios.html) — grilla tal cual estaba
# ============================================================
BENEFIT_CARDS = [
    # (slug, inicial, nombre, categoria, [perks], ig, ubicacion_o_None)
    ("puntoexe.informatica", ".", ".exe informática", "Tecnología", ["15% de descuento en servicio técnico"], "puntoexe.informatica", None),
    ("carpincho.indumentaria", "C", "Carpincho", "Indumentaria", ["10% de descuento"], "carpincho.indumentaria", None),
    ("casachicha.lp", "C", "Casa Chicha", "Producción cultural", ["10% de descuento en birras", "10% de descuento en talleres (por cupo)"], "casachicha.lp", "15 1404, C. 61 996, B1900 La Plata"),
    ("imperialitosdelplata", "I", "Imperialitos del Plata", "Gastronomía", ["Sorteo de una docena"], "imperialitosdelplata", "Diag. 78 427, B1904 La Plata"),
    ("la_compostera", "L", "La Compostera", "Gastronomía", ["10% de descuento"], "la_compostera", "Av. 60 647, B1900 La Plata"),
    ("laola.indie", "L", "La Ola Indie", "Eventos", ["15% de descuento en entradas anticipadas"], "laola.indie", None),
    ("libreriamascaro", "M", "Mascaró", "Librería / Editorial", ["10% de descuento"], "libreriamascaro", "33H7+JF La Plata, Provincia de Buenos Aires"),
    ("munayarena", "M", "Munay Arena", "Gimnasio / Deportes", ["15% de descuento"], "munayarena", "3XXM+3M Gonnet, Provincia de Buenos Aires"),
    ("mundo.semilla", "M", "Mundo Semilla", "Gastronomía", ["10% de descuento en milanesas (acumulable con Cuenta DNI)"], "mundo.semilla", None),
    ("pao.tatt", "P", "Pao tatt", "Tatuajes", ["15% de descuento"], "pao.tatt", None),
    ("refugio62_", "R", "Refugio 62", "Gastronomía", ["10% de descuento en todas las cervezas"], "refugio62_", "33F5+V2 La Plata, Provincia de Buenos Aires"),
    ("roots_cooperativa", "R", "Roots Pizza", "Gastronomía", ["10% para la comunidad (acumulable con Cuenta DNI)"], "roots_cooperativa", "33H2+JP La Plata, Provincia de Buenos Aires"),
    ("tatana.ar", "T", "Tatana", "Gastronomía", ["10% de descuento en vermú seleccionados"], "tatana.ar", "33H6+R6 La Plata, Provincia de Buenos Aires"),
]


def benefit_card_html(slug, initial, name, cat, perks, ig, ubicacion=None):
    perks_html = "".join("<li>{}</li>".format(p) for p in perks)
    loc_attr = ' data-location="{}"'.format(ubicacion) if ubicacion else ""
    return '''        <article class="benefit-card"{loc_attr}>
          <div class="benefit-top">
            <div class="benefit-logo mono" data-slug="{slug}" data-name="{name}">{initial}</div>
            <div>
              <div class="benefit-name">{name}</div>
              <div class="benefit-cat">{cat}</div>
            </div>
          </div>
          <ul class="benefit-perks">
            {perks}
          </ul>
          <div class="benefit-foot">
            <a class="benefit-ig" href="https://www.instagram.com/{ig}/" target="_blank" rel="noopener">{icon}<span>@{ig}</span></a>
          </div>
        </article>'''.format(slug=slug, name=name, initial=initial, cat=cat, perks=perks_html, ig=ig, icon=IG_ICON, loc_attr=loc_attr)


# Geolocalización de comercios ("Ver qué tan cerca están"): apagada por
# ahora. Para volver a activarla, poné True. Los datos de ubicación de cada
# comercio y assets/geo.js siguen intactos.
GEOLOCALIZACION_ACTIVA = False
BOTON_UBICACION = '''      <button class="btn btn-ghost btn-location" id="activate-location" type="button">{pin} Ver qué tan cerca están</button>
'''


def comercios_planilla():
    """Copia de la planilla de comercios (datos/comercios.json). Se usa para
    que la página ya salga con los datos y logos correctos; después
    assets/benefits.js la actualiza en vivo desde la planilla."""
    import json
    ruta = os.path.join(ROOT, "datos", "comercios.json")
    if not os.path.exists(ruta):
        return None
    with open(ruta, encoding="utf-8") as fh:
        return json.load(fh).get("comercios") or None


def benefit_card_from_sheet(c):
    e = html.escape
    nombre = c["nombre"]
    logo_path = c["logo"] if "logo" in c else "assets/socios/planilla/{}.webp".format(c["slug"])
    if logo_path and os.path.exists(os.path.join(ROOT, logo_path)):
        # ?v=… cambia cuando cambia el archivo: el navegador no sigue mostrando el logo viejo
        import hashlib
        with open(os.path.join(ROOT, logo_path), "rb") as fh:
            version = hashlib.md5(fh.read()).hexdigest()[:8]
        logo = '<div class="benefit-logo"><img src="{}?v={}" alt="{}" width="68" height="68" loading="lazy" decoding="async"></div>'.format(e(logo_path), version, e(nombre))
    else:
        logo = '<div class="benefit-logo mono" data-slug="{}" data-name="{}">{}</div>'.format(
            e(c.get("instagram") or c["slug"]), e(nombre), e(nombre[:1].upper()))
    perks = "".join("<li>{}</li>".format(e(b)) for b in c.get("beneficios", []))
    ig = c.get("instagram")
    foot = ('<a class="benefit-ig" href="https://www.instagram.com/{0}/" target="_blank" rel="noopener">{1}<span>@{0}</span></a>'.format(e(ig), IG_ICON)
            if ig else "")
    loc = ' data-location="{}"'.format(e(c["ubicacion"])) if c.get("ubicacion") else ""
    return """        <article class="benefit-card"{loc}>
          <div class="benefit-top">
            {logo}
            <div>
              <div class="benefit-name">{nombre}</div>
              <div class="benefit-cat">{rubro}</div>
            </div>
          </div>
          <ul class="benefit-perks">
            {perks}
          </ul>
          <div class="benefit-foot">
            {foot}
          </div>
        </article>""".format(loc=loc, logo=logo, nombre=e(nombre), rubro=e(c.get("rubro", "")), perks=perks, foot=foot)


def benefit_cards_html():
    comercios = comercios_planilla()
    if comercios:
        return "\n\n".join(benefit_card_from_sheet(c) for c in comercios if c.get("tipo") != "auspiciante")
    return "\n\n".join(benefit_card_html(*c) for c in BENEFIT_CARDS)


COMUNIDAD_BODY = '''  <section class="benefits" id="beneficios">
    <div class="wrap">
      <div class="section-head">
        <h2>Beneficios para nuestra comunidad</h2>
        <p>Espacios amigos que suman descuentos exclusivos para quienes sostienen a SUBE. Mostrá tu carnet de pasajerx y viajá con beneficios.</p>
      </div>

      <div class="carousel">
        <button class="carousel-arrow carousel-arrow--prev" type="button" aria-label="Ver beneficios anteriores">{arrow_left}</button>

        <div class="benefit-grid" id="benefit-grid" data-fallback="true">

{cards}

        </div>

        <button class="carousel-arrow carousel-arrow--next" type="button" aria-label="Ver más beneficios">{arrow_right}</button>
      </div>

{{boton_ubicacion}}
      <p class="benefits-note">Los descuentos y condiciones de cada beneficio son definidos por cada espacio adherido y pueden cambiar sin aviso previo.</p>

      <div class="raffle-card">
        <span class="raffle-icon" aria-hidden="true">{ticket}</span>
        <div class="raffle-text">
          <p class="raffle-eyebrow">Todos los meses</p>
          <h3>Sorteos exclusivos para pasajerxs</h3>
          <p>En SUBE Canal hacemos sorteos todos los meses.</p>
        </div>
        <a class="btn btn-ghost raffle-btn" href="https://www.instagram.com/subecanal" target="_blank" rel="noopener">{ig} Seguinos en Instagram</a>
      </div>

      <a class="partner-cta" href="mailto:laplatasube@gmail.com?subject=Quiero%20sumar%20mi%20comercio%20a%20SUBE">
        <span class="partner-cta-title">¿Tenés un comercio o espacio en La Plata?</span>
        <span class="partner-cta-desc">Si querés formar parte de esta red, contactate con nosotros y nuestro equipo comercial te estará respondiendo.</span>
      </a>
    </div>
  </section>

  <section class="join" id="asociate">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">Asociate</p>
        <h2>Elegí cómo subirte</h2>
        <p>Tu aporte sostiene la producción de Sube Canal y te suma a la Comunidad de Pasajerxs, con acceso a todos los beneficios de la red.</p>
      </div>

      <div class="plans">

        <div class="plan">
          <h3>Aporte mensual</h3>
          <div class="price">$5.000 <span>/ mes</span></div>
          <p class="desc">Suscripción mensual vía Mercado Pago. Podés cancelarla cuando quieras.</p>
          <a class="btn btn-primary" href="https://www.mercadopago.com.ar/subscriptions/checkout?preapproval_plan_id=2c93808497c462520197c89aa36c01c1" target="_blank" rel="noopener">Sumarme por $5.000</a>
        </div>

        <div class="plan featured">
          <span class="plan-tag">Recomendado</span>
          <h3>Aporte mensual</h3>
          <div class="price">$7.500 <span>/ mes</span></div>
          <p class="desc">Suscripción mensual vía Mercado Pago. Es el aporte que más sostiene la producción del canal.</p>
          <a class="btn btn-primary" href="https://www.mercadopago.com.ar/subscriptions/checkout?preapproval_plan_id=2c93808497c876110197c89c88040016" target="_blank" rel="noopener">Sumarme por $7.500</a>
        </div>

        <div class="plan">
          <h3>Aporte único</h3>
          <div class="price">A voluntad</div>
          <p class="desc">Un pago único, del monto que quieras, vía Mercado Pago. Ideal si preferís no suscribirte.</p>
          <a class="btn btn-primary" href="https://link.mercadopago.com.ar/subecanal" target="_blank" rel="noopener">Hacer un aporte</a>
        </div>

      </div>

      <details class="email-help">
        <summary>
          <span class="email-help-icon" aria-hidden="true">✉</span>
          <span class="email-help-title">¿No te llegan nuestros correos? Revisá el mail de tu suscripción</span>
          {chevron}
        </summary>
        <div class="email-help-body">
          <p>Primero necesitamos que confirmes cuál es el mail con el que te suscribiste en Mercado Pago:</p>

          <ol class="email-help-steps">
            <li>
              <p><strong>Paso 1.</strong> Ingresá a tu App de Mercado Pago y tocá arriba en donde dice tu nombre.</p>
              <img src="assets/ayuda/cambio_1.jpeg" alt="Pantalla de Mercado Pago mostrando 'Hola, Nahuel' arriba a la izquierda" loading="lazy">
            </li>
            <li>
              <p><strong>Paso 2.</strong> Se te va a desplegar esta parte, donde aparece tu mail registrado.</p>
              <img src="assets/ayuda/cambio_2.jpeg" alt="Panel desplegado de Mercado Pago mostrando el mail registrado de la cuenta" loading="lazy">
            </li>
          </ol>

          <p>Una vez que ya sabés cuál es el correo que usás en Mercado Pago, completá el siguiente formulario:</p>
          <a class="btn btn-ghost" href="https://forms.gle/WpfyhGHWxJVBs8xD9" target="_blank" rel="noopener">Ir al formulario</a>
        </div>
      </details>

    </div>
  </section>
'''.format(
    cards=benefit_cards_html(),
    chevron=CHEVRON_ICON,
    arrow_left=ARROW_LEFT_ICON,
    arrow_right=ARROW_RIGHT_ICON,
    pin=PIN_ICON,
    ig=IG_ICON_16,
    ticket=TICKET_ICON,
)

# ============================================================
# CONTENIDOS — Programación inline + Noticias como antes (card)
# ============================================================
# Grilla de respaldo (la de siempre), por si falta la copia de la planilla.
GRILLA_RESPALDO = '''      <div class="content-schedule" id="content-schedule">

        <div class="schedule-day">
          <h3>Lunes</h3>
          <ul class="schedule-list">
            <li>
              <span class="schedule-time">18:00</span>
              <a href="programas/streaming-copa.html">Streaming Copa</a>
            </li>
            <li>
              <span class="schedule-time">19:30</span>
              <a href="programas/marcando-la-cancha.html">Marcando la cancha</a>
            </li>
            <li>
              <span class="schedule-time">21:00</span>
              <a href="programas/falopa-informativa-nacional.html">FIN! F@lopa informativa nacional</a>
            </li>
          </ul>
        </div>

        <div class="schedule-day">
          <h3>Jueves</h3>
          <ul class="schedule-list">
            <li>
              <span class="schedule-time">18:00</span>
              <a href="programas/el-amplificador.html">El Amplificador – 10ma temporada</a>
            </li>
            <li>
              <span class="schedule-time">19:30</span>
              <a href="programas/estacion-freak.html">Estación Freak</a>
            </li>
            <li>
              <span class="schedule-time">20:00</span>
              <a href="programas/de-que-viven.html">¿De qué viven?</a>
            </li>
            <li>
              <span class="schedule-time">21:30</span>
              <a href="programas/chicha-y-limonada.html">Chicha y limonada</a>
            </li>
          </ul>
        </div>

        <div class="schedule-day" id="schedule-ondemand-block">
          <h3>On demand</h3>
          <ul class="ondemand-list">
            <li>
              <a href="programas/umbrales.html">
                <span class="ondemand-main">
                  <span class="ondemand-name">Umbrales</span>
                </span>
                <span class="ondemand-tag">Programa</span>
              </a>
            </li>
            <li>
              <a href="https://www.youtube.com/watch?v=2E0gkC1fRDY&list=PLYT7ujTIBmWbglZ7Mmi-r4RnP1NqsDMt6" target="_blank" rel="noopener">
                <span class="ondemand-main">
                  <span class="ondemand-name">Especiales</span>
                  <span class="ondemand-desc">Navegá en todos nuestros especiales</span>
                </span>
                <span class="ondemand-tag">Playlist</span>
              </a>
            </li>
          </ul>
        </div>

      </div>

'''

# Bloque "Noticias" de Contenidos: se muestra solo si Noticias está visible.
BLOQUE_NOTICIAS = '''      <div class="content-subhead content-subhead--noticias">
        <span class="content-subhead-eyebrow">Redacción SUBE</span>
        <h3>Noticias</h3>
      </div>

      <a class="hub-card" href="noticias.html">
        <span class="hub-card-title">Coberturas, notas y actualidad</span>
        <span class="hub-card-desc">La parte informativa de SUBE: lo que pasa en La Plata y en el país, contado por nuestra redacción.</span>
        <span class="hub-card-arrow">→</span>
      </a>

    </div>
  </section>
'''

CONTENIDOS_BODY = '''  <section class="content">
    <div class="wrap">
      <div class="section-head">
        <h2>Contenidos</h2>
        <p>Todo lo que produce SUBE, en un solo lugar.</p>
      </div>

      <div class="content-subhead">
        <span class="content-subhead-eyebrow">En vivo y on demand</span>
        <h3>Programación</h3>
      </div>

{grilla}
{bloque_noticias}'''

# ============================================================
# NOTICIAS (noticias.html + noticias/*.html)
# ============================================================
# Cada nota es un archivo de texto dentro de la carpeta redaccion/.
# El formato está explicado en redaccion/ayuda/LEEME.md y hay una plantilla
# lista para copiar en redaccion/_plantilla.txt. Los archivos que
# empiezan con "_" o que no terminan en .txt se ignoran.
NEWS_SOURCE_DIR = os.path.join(ROOT, "redaccion")
NEWS_DEFAULT_AUTHOR = "Redacción SUBE"
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
WHATSAPP_ICON = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M20 11.5a8.5 8.5 0 0 1-12.6 7.4L3 20l1.2-4.2A8.5 8.5 0 1 1 20 11.5z"></path></svg>'
LINK_ICON = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"></path><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"></path></svg>'

SI = ("si", "sí", "yes", "true", "1")


AVISOS = []


def avisar(msg):
    """Problemas que no frenan la generación del sitio, pero que la
    revisión automática de GitHub marca como error (ver --revisar)."""
    if msg not in AVISOS:
        AVISOS.append(msg)
        print("AVISO: " + msg)


def _meta_decap(raw, path):
    """Notas .md que guarda el panel de redacción (Decap): encabezado YAML
    entre dos líneas '---' y debajo el cuerpo en Markdown."""
    import yaml
    m = re.match(r"^---\s*\n(.*?)\n---\s*(?:\n|$)(.*)$", raw, re.S)
    if not m:
        raise SystemExit("ERROR en redaccion/{}: falta el encabezado de la nota.".format(os.path.basename(path)))
    datos = yaml.safe_load(m.group(1)) or {}
    meta = {}
    for k, v in datos.items():
        if isinstance(v, bool):
            v = "si" if v else "no"
        elif v is None:
            v = ""
        elif hasattr(v, "isoformat"):
            v = v.isoformat()[:10]
        meta[_slugify(str(k))] = str(v).strip()
    img = meta.get("imagen", "")
    if img and not img.startswith("http"):
        meta["imagen"] = re.sub(r"^/?(assets/noticias/)?", "", img)
    return meta, m.group(2)


def parse_note(path):
    """Lee un archivo de redaccion/ y devuelve un diccionario con la nota."""
    with open(path, encoding="utf-8") as f:
        raw = f.read().replace("\r\n", "\n")
    if path.endswith(".md"):
        meta, body = _meta_decap(raw, path)
        return _armar_nota(meta, body, path)
    if "\n---" in raw:
        head, body = raw.split("\n---", 1)
        body = body.split("\n", 1)[1] if "\n" in body else ""
    else:
        head, body = raw, ""
    meta = {}
    for line in head.split("\n"):
        if ":" in line and not line.strip().startswith("#"):
            key, value = line.split(":", 1)
            meta[_slugify(key.strip())] = value.strip()
    return _armar_nota(meta, body, path)


JERARQUIAS = ("principal", "destacada", "normal")


def _jerarquia(meta):
    """Lugar de la nota en la portada de Noticias y en la home:
    'principal' (la grande de arriba), 'destacada' o 'normal'.
    Las notas viejas con 'destacada: si' cuentan como destacadas."""
    j = _slugify(meta.get("jerarquia", ""))
    if j in JERARQUIAS:
        return j
    return "destacada" if meta.get("destacada", "").lower() in SI else "normal"


def _armar_nota(meta, body, path):
    name = os.path.splitext(os.path.basename(path))[0]
    if not meta.get("titulo"):
        raise SystemExit("ERROR en redaccion/{}: falta la línea 'titulo:'".format(os.path.basename(path)))
    fecha = meta.get("fecha", "")
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", fecha):
        raise SystemExit("ERROR en redaccion/{}: la fecha tiene que tener el formato AAAA-MM-DD (por ejemplo 2026-10-19)".format(os.path.basename(path)))
    if meta.get("video") and not youtube_id(meta["video"]):
        avisar("la nota '{}' tiene un video que no es un link de YouTube: no se muestra.".format(os.path.basename(path)))
    return {
        "slug": _slugify(meta.get("slug") or re.sub(r"^\d{4}-\d{2}-\d{2}-?", "", name)) or "nota",
        "titulo": meta["titulo"],
        "seccion": meta.get("seccion") or "Actualidad",
        "bajada": meta.get("bajada", ""),
        "autor": meta.get("autor") or NEWS_DEFAULT_AUTHOR,
        "fecha": fecha,
        "imagen": meta.get("imagen", ""),
        "epigrafe": meta.get("epigrafe", ""),
        "video": meta.get("video", ""),
        # La portada es el video si así se eligió, o si hay video y no hay foto
        "portada_video": bool(youtube_id(meta.get("video"))) and (
            _slugify(meta.get("portada", "")).startswith("video") or not meta.get("imagen")),
        "jerarquia": _jerarquia(meta),
        "publicar": meta.get("publicar", "si").lower() in SI,
        "cuerpo": body.strip(),
    }


def load_news():
    """Todas las notas publicables, de la más nueva a la más vieja."""
    if not os.path.isdir(NEWS_SOURCE_DIR):
        return []
    notes = []
    for fname in sorted(os.listdir(NEWS_SOURCE_DIR)):
        if fname.startswith("_") or not (fname.endswith(".txt") or fname.endswith(".md")) or fname.upper().startswith("LEEME"):
            continue
        note = parse_note(os.path.join(NEWS_SOURCE_DIR, fname))
        if note["publicar"]:
            notes.append(note)
    notes.sort(key=lambda n: (n["fecha"], n["slug"]), reverse=True)
    # Solo la principal más nueva va arriba; las principales anteriores
    # pasan a contar como destacadas.
    principales = [n for n in notes if n["jerarquia"] == "principal"]
    for n in principales[1:]:
        n["jerarquia"] = "destacada"
    notes.sort(key=lambda n: JERARQUIAS.index(n["jerarquia"]))  # estable: mantiene la fecha
    seen = set()
    for n in notes:
        if n["slug"] in seen:
            raise SystemExit("ERROR: hay dos notas con la misma dirección '{}'. Cambiale el nombre a una de las dos.".format(n["slug"]))
        seen.add(n["slug"])
    return notes


def fecha_larga(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return "{} de {} de {}".format(d, MESES[m - 1], y)


def fecha_corta(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return "{} {} {}".format(d, MESES[m - 1][:3], y)


def _inline(text):
    """Escapa el texto y aplica **negrita**, *cursiva* y [texto](link)."""
    t = html.escape(text, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<em>\1</em>", t)
    t = re.sub(r"(?<![\w_])_(?!\s)(.+?)(?<!\s)_(?![\w_])", r"<em>\1</em>", t)

    def link(m):
        href = m.group(2).replace('"', "%22")
        external = href.startswith("http")
        attrs = ' target="_blank" rel="noopener"' if external else ""
        return '<a href="{}"{}>{}</a>'.format(href, attrs, m.group(1))
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, t)


def _src_relativa(src, depth):
    if src.startswith("http"):
        return src
    return up(depth) + src.lstrip("/")


def youtube_id(url):
    """ID de un video de YouTube a partir de cualquier link habitual
    (youtube.com/watch?v=, youtu.be/, /shorts/, /live/, /embed/). '' si no es."""
    m = re.search(r"(?:youtube\.com/(?:watch\?(?:[^#\s]*&)?v=|shorts/|live/|embed/)|youtu\.be/)([A-Za-z0-9_-]{11})", str(url or ""))
    return m.group(1) if m else ""


def video_html(url, titulo=""):
    vid = youtube_id(url)
    if not vid:
        return ""
    return ('<div class="video-embed article-video"><iframe src="https://www.youtube-nocookie.com/embed/{}" title="{}" '
            'loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" '
            'allowfullscreen></iframe></div>').format(vid, html.escape(titulo or "Video de YouTube"))


def body_to_html(body, depth=1):
    """Convierte el cuerpo de la nota: párrafos separados por una línea en
    blanco, '## ' para un intertítulo, '> ' para una cita destacada, listas
    con '- ' o '1. ' e imágenes con ![epígrafe](foto)."""
    blocks = [b.strip() for b in re.split(r"\n\s*\n", body) if b.strip()]
    out = []
    for b in blocks:
        lineas = [l.rstrip() for l in b.split("\n")]
        img = re.fullmatch(r"!\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", b)
        # Un link de YouTube solo en su párrafo (o como [texto](link)) se muestra como video
        solo = re.fullmatch(r"<?(https?://\S+)>?|\[[^\]]*\]\((https?://[^)\s]+)\)", b.replace("\\_", "_"))
        if solo and youtube_id(solo.group(1) or solo.group(2)):
            out.append(video_html(solo.group(1) or solo.group(2)))
        elif img:
            alt = html.escape(img.group(1))
            cap = "<figcaption>{}</figcaption>".format(alt) if alt else ""
            out.append('<figure class="article-figure"><img src="{}" alt="{}" loading="lazy">{}</figure>'.format(
                html.escape(_src_relativa(img.group(2), depth)), alt, cap))
        elif re.match(r"^#{2,6} ", b):
            out.append("<h2>{}</h2>".format(_inline(re.sub(r"^#{2,6} ", "", b).strip())))
        elif b.startswith(">"):
            text = " ".join(line.lstrip("> ").strip() for line in lineas)
            out.append("<blockquote>{}</blockquote>".format(_inline(text)))
        elif all(re.match(r"^\s*[-*+] ", l) for l in lineas):
            out.append("<ul>{}</ul>".format("".join("<li>{}</li>".format(_inline(re.sub(r"^\s*[-*+] ", "", l))) for l in lineas)))
        elif all(re.match(r"^\s*\d+[.)] ", l) for l in lineas):
            out.append("<ol>{}</ol>".format("".join("<li>{}</li>".format(_inline(re.sub(r"^\s*\d+[.)] ", "", l))) for l in lineas)))
        else:
            partes = []
            for l in lineas:
                corte = l.endswith("\\") or l.endswith("  ")
                partes.append(_inline(l.rstrip("\\").strip()) + ("<br>" if corte else " "))
            out.append("<p>{}</p>".format("".join(partes).strip()))
    return "\n        ".join(out)


def _img_src(note, depth):
    img = note["imagen"]
    if not img:
        return ""
    if img.startswith("http"):
        return img
    if not os.path.isfile(os.path.join(ROOT, "assets", "noticias", img)):
        avisar("la nota '{}' usa la imagen '{}', pero no está en assets/noticias/. "
               "Se muestra sin foto hasta que la subas.".format(note["slug"], img))
        return ""
    return "{}assets/noticias/{}".format(up(depth), img)


def news_url(note, depth):
    return "{}noticias/{}.html".format(up(depth), note["slug"])


def news_card_html(note, depth, lead=False):
    e = html.escape
    src = _img_src(note, depth)
    play = ""
    if note.get("portada_video"):
        # Tarjeta con la miniatura del video (o la foto, si la hay) y un botón de play
        src = src or "https://i.ytimg.com/vi/{}/hqdefault.jpg".format(youtube_id(note["video"]))
        play = '<span class="nc-play" aria-hidden="true"></span>'
    media = ('<span class="nc-media"><img src="{}" alt="" loading="lazy">{}</span>'.format(e(src), play)
             if src else '<span class="nc-media nc-media--empty" aria-hidden="true"><span>{}</span></span>'.format(e(note["seccion"])))
    bajada = '<span class="nc-bajada">{}</span>'.format(e(note["bajada"])) if note["bajada"] else ""
    return '''<a class="nc{lead}" href="{url}" data-seccion="{sec_key}">
          {media}
          <span class="nc-body">
            <span class="nc-meta"><span class="nc-sec">{sec}</span><span class="nc-date">{fecha}</span></span>
            <span class="nc-title">{titulo}</span>
            {bajada}
          </span>
        </a>'''.format(
        lead=" nc--lead" if lead else "",
        url=news_url(note, depth),
        sec_key=e(_slugify(note["seccion"])),
        media=media,
        sec=e(note["seccion"]),
        fecha=fecha_corta(note["fecha"]),
        titulo=e(note["titulo"]),
        bajada=bajada,
    )


def news_index_body(notes):
    if not notes:
        listing = '<p class="news-empty">Todavía no hay notas publicadas. Volvé pronto.</p>'
        filters = ""
    else:
        sections = []
        for n in notes:
            if n["seccion"] not in sections:
                sections.append(n["seccion"])
        filters = ""
        if len(sections) > 1:
            chips = ['<button type="button" class="news-chip is-active" data-filter="">Todas</button>']
            chips += ['<button type="button" class="news-chip" data-filter="{}">{}</button>'.format(
                html.escape(_slugify(sec)), html.escape(sec)) for sec in sections]
            filters = '<div class="news-filters" role="group" aria-label="Filtrar por sección">\n        {}\n      </div>'.format("\n        ".join(chips))
        lead = news_card_html(notes[0], 0, lead=True)
        rest = "\n        ".join(news_card_html(n, 0) for n in notes[1:])
        listing = '''<div class="news-list" id="news-list">
        {lead}
        {rest}
      </div>
      <p class="news-empty" id="news-empty" hidden>No hay notas en esta sección todavía.</p>'''.format(lead=lead, rest=rest)

    return '''  <section class="news-page">
    <div class="wrap">
      <div class="news-page-head">
        <span class="eyebrow">Redacción SUBE</span>
        <h1>Noticias</h1>
        <p>Actualidad, coberturas y notas desde La Plata.</p>
      </div>
      {filters}
      {listing}
    </div>
  </section>
'''.format(filters=filters, listing=listing)


def news_article_body(note, notes):
    e = html.escape
    src = _img_src(note, 1)
    figure = ""
    video = video_html(note["video"], note["titulo"])
    if note.get("portada_video"):
        # El video ocupa el lugar de la foto principal, con el epígrafe debajo
        caption = '<figcaption>{}</figcaption>'.format(e(note["epigrafe"])) if note["epigrafe"] else ""
        figure = '<figure class="article-figure article-figure--video">{}{}</figure>'.format(video, caption)
        video = ""
    elif src:
        caption = '<figcaption>{}</figcaption>'.format(e(note["epigrafe"])) if note["epigrafe"] else ""
        figure = '<figure class="article-figure"><img src="{}" alt="{}">{}</figure>'.format(
            e(src), e(note["epigrafe"] or note["titulo"]), caption)
    if note["cuerpo"]:
        body = body_to_html(note["cuerpo"])
    else:
        body = '<p class="article-pending">Esta nota está en redacción. Volvé pronto para leerla completa.</p>'
    bajada = '<p class="article-bajada">{}</p>'.format(e(note["bajada"])) if note["bajada"] else ""

    others = [n for n in notes if n["slug"] != note["slug"]]
    same = [n for n in others if n["seccion"] == note["seccion"]]
    more = (same + [n for n in others if n not in same])[:3]
    more_html = ""
    if more:
        more_html = '''<aside class="article-more">
        <h2>Seguí leyendo</h2>
        <div class="news-list news-list--more">
        {}
        </div>
      </aside>'''.format("\n        ".join(news_card_html(n, 1) for n in more))

    return '''  <article class="article">
    <div class="wrap">
      <a class="back-link" href="../noticias.html">{back}Volver a Noticias</a>
      <header class="article-head">
        <p class="article-meta"><span class="nc-sec">{sec}</span><time datetime="{iso}">{fecha}</time></p>
        <h1>{titulo}</h1>
        {bajada}
        <p class="article-byline">Por {autor}</p>
      </header>
      {figure}
      {video}
      <div class="article-body">
        {body}
      </div>
      <div class="article-share" data-share>
        <span>Compartir</span>
        <a class="share-btn" data-share-to="whatsapp" href="#" target="_blank" rel="noopener">{wa}WhatsApp</a>
        <a class="share-btn" data-share-to="x" href="#" target="_blank" rel="noopener">{x}X</a>
        <button type="button" class="share-btn" data-share-to="copy">{link}<span>Copiar link</span></button>
      </div>
      {more}
    </div>
  </article>
'''.format(
        back=BACK_ICON,
        sec=e(note["seccion"]),
        iso=note["fecha"],
        fecha=fecha_larga(note["fecha"]),
        titulo=e(note["titulo"]),
        bajada=bajada,
        autor=e(note["autor"]),
        figure=figure,
        video=video,
        body=body,
        wa=WHATSAPP_ICON,
        x=X_ICON,
        link=LINK_ICON,
        more=more_html,
    )


def home_featured_news_html(notes):
    """Las 3 tarjetas de 'Noticias destacadas' de la home: el mismo orden
    de la portada de Noticias (principal, destacadas y después las más
    nuevas)."""
    picked = notes[:3]
    cards = []
    for n in picked:
        cards.append('''        <a class="news-card" href="{url}">
          <span class="news-tag">{sec}</span>
          <span class="news-title">{titulo}</span>
        </a>'''.format(url=news_url(n, 0), sec=html.escape(n["seccion"]), titulo=html.escape(n["titulo"])))
    return "\n".join(cards)


def write_news_articles(notes):
    out_dir = os.path.join(ROOT, "noticias")
    current = {n["slug"] + ".html" for n in notes}
    # Borra páginas de notas que ya no existen (o que se despublicaron)
    if os.path.isdir(out_dir):
        for fname in os.listdir(out_dir):
            if fname.endswith(".html") and fname not in current:
                os.remove(os.path.join(out_dir, fname))
                print("borrado:", "noticias/" + fname)
    for n in notes:
        desc = n["bajada"] or n["titulo"]
        write(
            "noticias/{}.html".format(n["slug"]),
            page_html(
                "{} · Noticias · SUBE".format(html.escape(n["titulo"])),
                html.escape(desc),
                news_article_body(n, notes),
                depth=1,
                active="noticias",
                extra_scripts=["news.js"],
            ),
        )


# ============================================================
# MI PASE (mi-pase.html): socios, comercios y equipo Sube
# ============================================================
# La página es un "esqueleto": las pantallas las arma assets/mi-pase.js
# y los datos los maneja assets/mi-pase-datos.js (hoy en modo
# demostración; después se conecta a Supabase).
AVISO_PRIVACIDAD = '''<h3>Aviso de privacidad de Mi pase</h3>
<p><em>Borrador para revisar por el equipo de Sube.</em></p>
<p><strong>Quién es responsable.</strong> Sube Canal (La Plata) es responsable de los datos que se usan en Mi pase. Podés escribirnos a <a href="mailto:laplatasube@gmail.com">laplatasube@gmail.com</a>.</p>
<p><strong>Qué datos usamos.</strong> Tu nombre y apellido, tu mail, el estado de tu aporte a la Comunidad de pasajeros y la fecha hasta la que está vigente. No guardamos datos de tarjetas ni de pagos: los pagos se hacen en Mercado Pago.</p>
<p><strong>Para qué.</strong> Para que puedas ingresar a tu cuenta, ver tu boleto y usar los beneficios de la comunidad.</p>
<p><strong>Comercios adheridos.</strong> Los comercios de la red pueden buscarte por nombre y apellido para confirmar si estás al día. Solo ven la respuesta (al día o no), nunca tu mail ni otros datos. Sube registra qué comercio hizo cada verificación y cuándo, para cuidar el buen uso de la herramienta y conocer cómo se usan los beneficios.</p>
<p><strong>Tus derechos.</strong> Podés pedir ver, corregir o borrar tus datos escribiéndonos al mail de arriba, según la Ley 25.326 de Protección de Datos Personales. La Agencia de Acceso a la Información Pública es el organismo de control de esta ley.</p>'''

# Accesos no publicados (no figuran en el menú ni en ninguna página).
# Quien tenga la dirección igual tiene que ingresar con su cuenta: lo que
# protege los datos es el inicio de sesión, no que la dirección sea secreta.
ACCESO_EQUIPO = "equipo-pqgywm1wqr.html"     # equipo de trabajo: credencial y portal
ACCESO_GESTION = "gestion-chnqrjwuq6.html"   # administración del equipo Sube (finanzas)

MI_PASE_BODY = '''  <section class="pase-page">
    <div class="wrap">
      <div class="pase-head">
        <span class="eyebrow">{eyebrow}</span>
        <h1>{titulo}</h1>
        <p>{bajada}</p>
      </div>

      <div id="pase-app" class="pase-app" aria-live="polite" data-modo="{modo}" data-acceso-equipo="{acceso_equipo}">
        <noscript><p class="pase-error">Para usar Mi pase necesitás tener JavaScript activado en el navegador.</p></noscript>
      </div>

      <template id="aviso-privacidad-texto">{aviso}</template>

      <details class="pase-privacy-footer" id="privacidad">
        <summary>Aviso de privacidad</summary>
        <div class="pase-privacidad-body">{aviso}</div>
      </details>
    </div>
  </section>
'''


def mi_pase_body(modo="publico"):
    textos = {
        "publico": ("Comunidad de pasajeros", "Mi pase",
                    "Tu boleto para usar los beneficios de la comunidad, y la herramienta de verificación para los comercios adheridos."),
        "equipo": ("Equipo de trabajo · SUBE", "Acceso del equipo",
                   "Credencial y herramientas de trabajo para quienes integran SUBE."),
        "admin": ("Administración · SUBE", "Gestión de Mi pase",
                  "Comunidad de pasajeros, comercios adheridos y credenciales del equipo."),
    }[modo]
    return MI_PASE_BODY.format(eyebrow=textos[0], titulo=textos[1], bajada=textos[2], modo=modo,
                               acceso_equipo=ACCESO_EQUIPO, aviso=AVISO_PRIVACIDAD)


# Página pública que abre el código QR de las credenciales de la redacción.
# No figura en el menú.
CREDENCIAL_BODY = '''  <section class="pase-page">
    <div class="wrap">
      <div class="pase-head">
        <span class="eyebrow">Equipo de trabajo · SUBE</span>
        <h1>Verificar credencial</h1>
        <p>Verificación de credenciales emitidas por SUBE a integrantes de su equipo de trabajo.</p>
      </div>
      <div id="cred-verif" class="cred-verif" aria-live="polite">
        <p class="pase-loading">Verificando…</p>
        <noscript><p class="pase-error">Para comprobar la credencial necesitás tener JavaScript activado.</p></noscript>
      </div>
    </div>
  </section>
'''


TIENDA_BODY = '''  <section class="soon">
    <div class="wrap">
      <div class="section-head">
        <h2>Tienda</h2>
        <p>Muy pronto vas a poder comprar acá con nuestra tienda online.</p>
      </div>
    </div>
  </section>
'''

CONTACTO_BODY = '''  <section class="soon">
    <div class="wrap">
      <div class="section-head">
        <h2>Contacto</h2>
        <p>Esta sección la vamos a ir completando. Mientras tanto, escribinos directamente:</p>
      </div>
      <a class="btn btn-primary" href="mailto:laplatasube@gmail.com">Escribirnos por mail</a>
    </div>
  </section>
'''


# ============================================================
# PÁGINAS DE PROGRAMA (programas/*.html)
# ============================================================
# Cada persona es (nombre, handle_o_None)
PROGRAMS = [
    {
        "slug": "streaming-copa",
        "name": "Streaming Copa",
        "video_id": "V1ggB4EdYsg",
        "list_id": "PLYT7ujTIBmWb0QoWKs0vVNdaJGhMFRCdU",
        "schedule": "Lunes · 18:00 · Todas las semanas",
        "subtitle": "El programa del Torneo Copa del Rey",
        "instagram": "streamingcopa",
        "hosts": [("Mati Cañas", "matiascanasm"), ("Chipi Ardaiz", "chipiarda")],
        "columnists": [],
        "production": [],
    },
    {
        "slug": "marcando-la-cancha",
        "name": "Marcando la cancha",
        "video_id": "4S4S8tfHEok",
        "list_id": "PLYT7ujTIBmWYogyJY-uOZ4T5qc6VLCZzS",
        "schedule": "Lunes · 19:30 · Todas las semanas",
        "subtitle": None,
        "instagram": "marcandolacancha.sube",
        "hosts": [
            ("Agustina Coto", "aguscoto_"),
            ("Joaquín De Martino", "joacodemartino"),
            ("Santino Meli", "tinomeli_"),
        ],
        "columnists": [
            ("Eze", None),
            ("El perlas", None),
            ("Rulo", None),
            ("Juani Perone", "juaape_"),
        ],
        "production": [("Cami Del Canto", "camidelcant0")],
    },
    {
        "slug": "falopa-informativa-nacional",
        "name": "FIN! F@lopa informativa nacional",
        "video_id": "Vrjjcu1UXfA",
        "list_id": "PLYT7ujTIBmWbzBCsllEBDI-sC8iTx60qC",
        "schedule": "Lunes · 21:00 · Todas las semanas",
        "subtitle": None,
        "instagram": None,
        "hosts": [
            ("Albertina Bidart", "albertinabidart"),
            ("Fran Panella", "franpanella4"),
            ("Federico Machado", "fede_machado_b"),
        ],
        "columnists": [],
        "production": [("Juanma García", "juanmgvieira"), ("Pau Zoppolo", "paulazoppolo")],
    },
    {
        "slug": "el-amplificador",
        "name": "El Amplificador – 10ma temporada",
        "video_id": "ECgFfdi90q8",
        "list_id": "PLYT7ujTIBmWbDt100agv2nniNoCyQI_E4",
        "schedule": "Jueves · 18:00 · Todas las semanas",
        "subtitle": None,
        "instagram": "elamplificador",
        "hosts": [("Belén Raggio", "beraggio"), ("Diego Cisternas", "diecisternas")],
        "columnists": [],
        "production": [],
    },
    {
        "slug": "estacion-freak",
        "name": "Estación Freak",
        "video_id": "cITbAH_vBrI",
        "list_id": "PLYT7ujTIBmWZWm37-X_-CzKtCt5fgRIE1",
        "schedule": "Jueves · 19:30 · Cada dos semanas",
        "subtitle": None,
        "instagram": "estacion.freak",
        "hosts": [
            ("Majo Guano", "majoguano"),
            ("Sol Gimenez", "solencolores"),
            ("Ari Vargas", "vargasari__"),
        ],
        "columnists": [("Fidel Entraigas", "fidelentraigas"), ("Juani Perone", "juaape_")],
        "production": [("Majo Guano", "majoguano"), ("Mora Gutierrez", "mora.gutierrez")],
    },
    {
        "slug": "de-que-viven",
        "name": "¿De qué viven?",
        "video_id": "xOVJ7J8DEbE",
        "list_id": "PLYT7ujTIBmWYiJVF9dSRf6__ckwOeMf_E",
        "schedule": "Jueves · 20:00 · Cada dos semanas",
        "subtitle": "Un programa de gestión cultural y coso..",
        "instagram": "dqv.sube",
        "hosts": [
            ("Agus Fornari Soto", "agussandia"),
            ("Eze Varano", "ezequiel.varano"),
            ("Kiki Victoria", "kikivictoriv"),
        ],
        "columnists": [],
        "production": [("Milagros Lucero", "luceritosinvela_"), ("Nahuel Fabián Maciel", "na.ue_")],
    },
    {
        "slug": "chicha-y-limonada",
        "name": "Chicha y limonada",
        "video_id": "vWfgmM3EDBg",
        "list_id": "PLYT7ujTIBmWbEmAmjwWQMRK0TahbqHlv2",
        "schedule": "Jueves · 21:30 · Todas las semanas",
        "subtitle": None,
        "instagram": "chichaylimonada.sube",
        "hosts": [
            ("Iña Asenjo", "inakiasag"),
            ("Mai Schneider", "mai.schnaider"),
            ("Paloma Cecilia", "palipax"),
        ],
        "columnists": [("Azu", None), ("Majo Guano", "majoguano"), ("Juan Velis", "juan_velis")],
        "production": [("Male Escaray", "malenaescaray"), ("Nani Sanchez", "nanisan___")],
    },
    {
        "slug": "umbrales",
        "name": "Umbrales",
        "video_id": "192gtJRG9KI",
        "list_id": "PLSOqo_jyCCX8",
        "schedule": "On demand",
        "subtitle": None,
        "instagram": None,
        "hosts": [("Euge Gallo", "eugegallo._"), ("Juan Velis", "juan_velis")],
        "columnists": [],
        "production": [("Nani Sanchez", "nanisan___")],
    },
]


# ------------------------------------------------------------
# Programación desde la copia de la planilla (datos/programacion.csv).
# Sirve para que Contenidos ya salga con descripciones y logos; después
# assets/schedule-grid.js la actualiza en vivo desde la planilla.
# ------------------------------------------------------------
DIAS_SEMANA = ["lunes", "martes", "miercoles", "jueves", "viernes", "sabado", "domingo"]
DIA_LABEL_ES = {"lunes": "Lunes", "martes": "Martes", "miercoles": "Miércoles", "jueves": "Jueves",
                "viernes": "Viernes", "sabado": "Sábado", "domingo": "Domingo"}


def _slugify(text):
    import unicodedata
    t = unicodedata.normalize("NFD", str(text or ""))
    t = "".join(c for c in t if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def _handle(url):
    m = re.search(r"instagram\.com/([^/?#\s]+)", str(url or ""), re.I)
    v = (m.group(1) if m else str(url or "")).lstrip("@").strip().strip("/")
    return v if re.fullmatch(r"[A-Za-z0-9._]{1,30}", v or "") else None


def _video(url):
    """(id del video, id de la lista) a partir del link de la planilla."""
    u = str(url or "")
    v = re.search(r"(?:[?&]v=|youtu\.be/|/embed/|/shorts/|/live/)([A-Za-z0-9_-]{11})", u)
    l = re.search(r"[?&]list=([A-Za-z0-9_-]+)", u)
    return (v.group(1) if v else ""), (l.group(1) if l else "")


def _horario(fila):
    dia = _slugify(fila.get("dia_semana", ""))
    if dia in DIA_LABEL_ES and fila.get("hora"):
        frec = {"7": "Todas las semanas", "14": "Cada dos semanas"}.get(fila.get("frecuencia_dias", ""), fila.get("frecuencia", "").capitalize())
        return " · ".join(x for x in (DIA_LABEL_ES[dia], fila["hora"][:5], frec) if x)
    return "On demand" if _slugify(fila.get("frecuencia", "")) == "on-demand" else ""


def conductores(fila):
    return [fila[k] for k in ("conductor_b1", "conductor_b2", "conductor_b3") if fila.get(k)]


def es_programa(fila):
    """Una fila de la planilla tiene perfil propio si es un programa con
    horario o con quien lo conduce. Lo demás (por ejemplo, «Especiales»)
    es una playlist y lleva directo a YouTube."""
    return bool(_horario(fila) and _horario(fila) != "On demand") or bool(conductores(fila))


def programa_desde_fila(f):
    video_id, list_id = _video(f.get("playlist"))
    gente = lambda claves: [(f[n], _handle(f.get(i))) for n, i in claves if f.get(n)]
    logo = "assets/programas/{}.webp".format(f["slug"])
    return {
        "slug": f["slug"],
        "name": f["nombre"],
        "video_id": video_id,
        "list_id": list_id,
        "schedule": _horario(f),
        "subtitle": f.get("descripcion", ""),
        "instagram": _handle(f.get("instagram_a1")),
        "hosts": gente([("conductor_b1", "instagram_b1"), ("conductor_b2", "instagram_b2"), ("conductor_b3", "instagram_b3")]),
        "production": gente([("produccion_c1", "instagram_c1"), ("produccion_c2", "instagram_c2")]),
        "columnists": [(f[k], None) for k in ("columnista_d1", "columnista_d2", "columnista_d3", "columnista_d4") if f.get(k)],
        "logo": logo_programa(f),
    }


def programas_perfiles():
    """Programas con perfil: salen de la planilla de programación. Si no hay
    copia de la planilla, se usa la lista fija PROGRAMS."""
    filas = programacion_planilla()
    if filas:
        return [programa_desde_fila(f) for f in filas if es_programa(f)]
    return [dict(p, logo="") for p in PROGRAMS]


def perfiles():
    """Perfiles de programa que existen en Contenidos: slug → nombre."""
    return {p["slug"]: p["name"] for p in programas_perfiles()}


def perfiles_json():
    import json
    return html.escape(json.dumps(perfiles(), ensure_ascii=False))


def programacion_planilla():
    import csv
    ruta = os.path.join(ROOT, "datos", "programacion.csv")
    if not os.path.exists(ruta):
        return []
    with open(ruta, encoding="utf-8") as fh:
        filas = [f for f in csv.reader(fh) if any(c.strip() for c in f)]
    if len(filas) < 2:
        return []
    titulos = [_slugify(t).replace("-", "_") for t in filas[0]]
    out = []
    for f in filas[1:]:
        d = {t: (f[k].strip() if k < len(f) else "") for k, t in enumerate(titulos)}
        d["nombre"] = d.get("nombre") or d.get("programa", "")
        if d["nombre"] and d.get("activo", "si").lower() in ("si", "sí"):
            d["slug"] = _slugify(d["nombre"])
            out.append(d)
    return out


def nombre_programa(fila):
    return perfiles().get(fila["slug"], fila["nombre"])


def link_programa(fila):
    e = html.escape
    if fila["slug"] in perfiles():
        return '<a href="programas/{}.html">{}</a>'.format(fila["slug"], e(nombre_programa(fila)))
    return "<span>{}</span>".format(e(fila["nombre"]))


def conduce_html(fila):
    """Renglón «Conduce: …» con los nombres de la planilla (conductor_b1..b3)."""
    nombres = conductores(fila)
    if not nombres:
        return ""
    texto = nombres[0] if len(nombres) == 1 else ", ".join(nombres[:-1]) + " y " + nombres[-1]
    return '<p class="schedule-conduce"><span class="conduce-label">Conduce:</span> {}</p>'.format(html.escape(texto))


def logo_programa(fila):
    """Logo del programa bajado de la planilla (columna «logo»), si existe."""
    logo = "assets/programas/{}.webp".format(fila["slug"])
    ruta = os.path.join(ROOT, logo)
    if not (fila.get("logo") and os.path.exists(ruta)):
        return ""
    import hashlib
    with open(ruta, "rb") as fh:
        return "{}?v={}".format(logo, hashlib.md5(fh.read()).hexdigest()[:8])


def item_programa_html(fila, hora=None, tag=None, href=None, externo=False):
    """Un programa en Contenidos: nombre, debajo «Conduce», y la descripción
    con el logo al costado (el logo no queda debajo de «Conduce»)."""
    e = html.escape
    nombre = nombre_programa(fila)
    if href is None and fila["slug"] in perfiles():
        href = "programas/{}.html".format(fila["slug"])
    destino = ' target="_blank" rel="noopener"' if externo else ""
    titulo = ('<a href="{}"{}>{}</a>'.format(e(href), destino, e(nombre)) if href else "<span>{}</span>".format(e(nombre)))
    if tag:
        titulo += ' <span class="ondemand-tag">{}</span>'.format(e(tag))
    logo = logo_programa(fila)
    img = ('<img class="schedule-logo" src="{}" alt="{}" loading="lazy" decoding="async">'.format(e(logo), e("Logo de " + nombre))
           if logo else "")
    desc = fila.get("descripcion", "")
    texto = conduce_html(fila) + ('<p class="schedule-desc">{}</p>'.format(e(desc)) if desc else "")
    detalle = '\n                <div class="prog-detail">{}<div class="prog-text">{}</div></div>'.format(img, texto) if (img or texto) else ""
    return """            <li class="prog-item{od}">
              {hora}<div class="prog-body">
                <h4 class="prog-name">{titulo}</h4>{detalle}
              </div>
            </li>""".format(od="" if hora else " prog-item--od",
                            hora='<span class="schedule-time">{}</span>\n              '.format(e(hora)) if hora else "",
                            titulo=titulo, detalle=detalle)


def grilla_contenidos_html():
    filas = programacion_planilla()
    if not filas:
        return GRILLA_RESPALDO.replace('id="content-schedule"', 'id="content-schedule" data-perfiles="{}"'.format(perfiles_json()))
    por_dia = {}
    for f in filas:
        dia = _slugify(f.get("dia_semana", ""))
        if dia in DIAS_SEMANA and re.match(r"^\d{1,2}:\d{2}", f.get("hora", "")):
            por_dia.setdefault(dia, []).append(f)
    bloques = []
    for dia in DIAS_SEMANA:
        if dia not in por_dia:
            continue
        lista = sorted(por_dia[dia], key=lambda f: [int(x) for x in f["hora"].split(":")[:2]])
        items = [item_programa_html(f, hora=f["hora"][:5]) for f in lista]
        bloques.append("""        <div class="schedule-day">
          <h3>{}</h3>
          <ul class="schedule-list">
{}
          </ul>
        </div>""".format(DIA_LABEL_ES[dia], "\n".join(items)))
    # On demand: mismo formato que el resto. Los que tienen perfil (por ejemplo
    # Umbrales) llevan a su página; los demás (por ejemplo Especiales), a su playlist.
    ondemand = []
    for f in filas:
        if _slugify(f.get("frecuencia", "")) != "on-demand":
            continue
        if f["slug"] in perfiles():
            ondemand.append(item_programa_html(f, tag="Programa"))
            continue
        video_id, list_id = _video(f.get("playlist"))
        if not (video_id or list_id):
            avisar("«{}» está como on demand pero no tiene link de YouTube en la columna playlist: no se muestra.".format(f["nombre"]))
            continue
        ondemand.append(item_programa_html(f, tag="Playlist", href=f["playlist"], externo=True))
    bloque_od = ""
    if ondemand:
        bloque_od = """

        <div class="schedule-day" id="schedule-ondemand-block">
          <h3>On demand</h3>
          <ul class="schedule-list schedule-list--ondemand">
{}
          </ul>
        </div>""".format("\n".join(ondemand))
    return """      <div class="content-schedule" id="content-schedule" data-origen="planilla" data-perfiles="{perfiles}">

{dias}{od}

      </div>
""".format(perfiles=perfiles_json(), dias="\n\n".join(bloques), od=bloque_od)


# Franja con los logos de los programas entre el header y la portada.
# Está lista pero apagada hasta que se apruebe y estén todos los logos en la
# planilla. Para mostrarla, poné True y regenerá el sitio.
FRANJA_PROGRAMAS_ACTIVA = False


def franja_programas_html():
    if not FRANJA_PROGRAMAS_ACTIVA:
        return ""
    e = html.escape
    items = []
    for p in programas_perfiles():
        if p.get("logo"):
            icono = '<img src="{}" alt="" loading="lazy" decoding="async">'.format(p["logo"])
        else:
            icono = '<span class="program-strip-initial">{}</span>'.format(e(p["name"][:1].upper()))
        items.append('<a class="program-strip-item" href="programas/{}.html" title="{}">{}<span class="sr-only">{}</span></a>'.format(
            p["slug"], e(p["name"]), icono, e(p["name"])))
    return """  <nav class="program-strip" aria-label="Programas de SUBE">
    <div class="wrap program-strip-row">
      {}
    </div>
  </nav>

""".format("\n      ".join(items))


def pagina_oculta(titulo):
    """Página de una sección oculta: no aparece en buscadores y lleva a la Home."""
    return """<!DOCTYPE html>
<html lang="es-AR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex, nofollow">
<meta http-equiv="refresh" content="0; url=index.html">
<title>{} · SUBE</title>
<link rel="canonical" href="index.html">
<script>location.replace("index.html");</script>
</head>
<body>
<p>Esta sección no está disponible por ahora. <a href="index.html">Ir al inicio de SUBE</a>.</p>
</body>
</html>
""".format(titulo)


def ig_url(handle):
    return "https://www.instagram.com/" + handle.lstrip("@") + "/"


def person_html(name, handle):
    if handle:
        return '<li><a href="{url}" target="_blank" rel="noopener">{icon}<span>{name}</span></a></li>'.format(
            url=ig_url(handle), icon=IG_ICON, name=name
        )
    return '<li><span class="person-plain">{name}</span></li>'.format(name=name)


def people_list_html(people):
    return '<ul class="people-list">' + "".join(person_html(n, h) for n, h in people) + "</ul>"


PENDING_HOSTS_NOTE = (
    '<p class="pending-note">⚠️ Todavía no tenemos cargado quién conduce y quién '
    "produce este programa. Pasame los nombres (y roles) y los agrego acá.</p>"
)
PENDING_IG_NOTE = (
    '<p class="pending-note">⚠️ Todavía no tenemos las redes sociales propias de '
    "este programa. Si tiene Instagram/otras redes, pasámelas y las agrego acá.</p>"
)


def info_grid_html(p):
    """Equipo del programa en un solo bloque (conducción, columnistas y
    producción), con los nombres de la planilla y sin links."""
    e = html.escape
    filas = []
    for gente, uno, varios in ((p["hosts"], "Conductor", "Conductores"),
                               (p["columnists"], "Columnista", "Columnistas"),
                               (p["production"], "Producción", "Producción")):
        nombres = [n for n, _ in gente if n]
        if not nombres:
            continue  # sin categorías vacías
        filas.append('<div class="team-row"><dt>{}</dt><dd>{}</dd></div>'.format(
            uno if len(nombres) == 1 else varios,
            "".join('<span class="team-name">{}</span>'.format(e(n)) for n in nombres)))
    if not filas:
        return ""
    return '<dl class="program-team" aria-label="Equipo del programa">{}</dl>'.format("".join(filas))


def subtitle_html(p):
    return '<p class="program-subtitle">{}</p>'.format(html.escape(p["subtitle"])) if p.get("subtitle") else ""


def ig_chip_html(p):
    if p.get("instagram"):
        return '<a class="program-ig-chip" href="{url}" target="_blank" rel="noopener">{icon}<span>@{handle}</span></a>'.format(
            url=ig_url(p["instagram"]), icon=IG_ICON, handle=p["instagram"]
        )
    return ""


def video_programa_html(p):
    if p.get("video_id"):
        src = "https://www.youtube.com/embed/{}{}".format(p["video_id"], "?list=" + p["list_id"] if p.get("list_id") else "")
    elif p.get("list_id"):
        src = "https://www.youtube.com/embed/videoseries?list=" + p["list_id"]
    else:
        return ""
    return """<div class="video-embed">
        <iframe
          src="{}"
          title="{} — SUBE"
          loading="lazy"
          allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
          allowfullscreen>
        </iframe>
      </div>""".format(src, html.escape(p["name"]))


def program_body(p):
    return '''  <section class="program-hero">
    <div class="wrap">
      <a class="back-link" href="../contenidos.html">{back}Volver a Contenidos</a>
      <div class="program-title">
        {logo}<div>
          <p class="eyebrow">Programa</p>
          <h1>{name}</h1>
        </div>
      </div>
      {subtitle}
      <div class="program-meta">
        {schedule}
        {ig_chip}
      </div>
      {info_grid}
    </div>
  </section>

  <section class="program-body">
    <div class="wrap">
      {video}
    </div>
  </section>
'''.format(
        back=BACK_ICON,
        name=html.escape(p["name"]),
        logo='<img class="program-logo" src="../{}" alt="Logo de {}" decoding="async">'.format(p["logo"], html.escape(p["name"])) if p.get("logo") else "",  # noqa: E501
        subtitle=subtitle_html(p),
        schedule='<span class="program-schedule">{}</span>'.format(p["schedule"]) if p.get("schedule") else "",
        ig_chip=ig_chip_html(p),
        video=video_programa_html(p),
        info_grid=info_grid_html(p),
    )


# ============================================================
# ESCRITURA DE ARCHIVOS
# ============================================================
# ============================================================
# BANNERS ANIMADOS (rama «banners», 12/2026)
# Formato: cuadrado, como los espacios de publicidad de la Home de
# subecanal.com.ar (357 × 357 px en compu, 339 × 339 en celular; se
# pide a 720 × 720). Todo se mide en cqw (centésimas del ancho del
# banner), así el diseño escala entero.
# Se generan con los datos de datos/: nada escrito a mano.
# ============================================================
def comercios_adheridos():
    """Comercios de la planilla con beneficios (sin los auspiciantes)."""
    comercios = comercios_planilla()
    return [c for c in comercios if c.get("tipo") != "auspiciante"] if comercios else None


FLECHA = '<img class="bnr-flecha" src="assets/banners/flecha-lima.webp" alt="" width="26" height="25">'


def _version(path):
    import hashlib
    with open(os.path.join(ROOT, path), "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()[:8]


def _estilo_colores(col):
    """Colores de un flyer → variables CSS --evt-… (solo valores #hex)."""
    return ";".join("--evt-{}:{}".format(k.replace("_", "-"), v) for k, v in (col or {}).items()
                    if re.match(r"^#[0-9a-fA-F]{3,8}$", str(v)))


def _boleto_beneficio(beneficios):
    """«15% de descuento en servicio técnico» → ("15% OFF", "Servicio técnico").
    Solo reacomoda el texto de la planilla: si no tiene la forma «N% …», va entero."""
    grande, condiciones = None, []
    for b in beneficios:
        m = re.match(r"^\s*(\d+\s*%)\s*(de descuento)?\s*(.*)$", b, re.I)
        if not m:
            return None, " · ".join(beneficios)
        pct = m.group(1).replace(" ", "") + (" OFF" if m.group(2) else "")
        if grande and pct != grande:
            return None, " · ".join(beneficios)
        grande = pct
        resto = re.sub(r"^en\s+", "", m.group(3).strip(), flags=re.I)
        if resto:
            condiciones.append(resto)
    condicion = " y ".join(condiciones)
    return grande, condicion[:1].upper() + condicion[1:]


def _logo_comercio(c, alt=True, ancho=96):
    e = html.escape
    logo_path = c.get("logo") or "assets/socios/planilla/{}.webp".format(c["slug"])
    if logo_path and os.path.exists(os.path.join(ROOT, logo_path)):
        return '<img src="{}?v={}" alt="{}" width="{w}" height="{w}" decoding="async">'.format(
            e(logo_path), _version(logo_path), e(c["nombre"]) if alt else "", w=ancho)
    avisar("Banners: falta el logo de {}".format(c["nombre"]))
    return '<span class="bol-inicial">{}</span>'.format(e(c["nombre"][:1].upper()))


def _escenas(escenas, etiqueta, cada=6):
    """Escenas que se turnan (una a la vez; la siguiente sube). Los puntos
    permiten elegir una; con «reducir movimiento» no cambian solas."""
    return """<div class="esc-pista" data-cada="{cada}" aria-roledescription="carrusel" aria-label="{et}">
{esc}
  </div>
  <div class="esc-puntos"></div>""".format(cada=cada, et=html.escape(etiqueta), esc="\n".join(
        '    <div class="esc{act}"{extra}>{html}</div>'.format(act=" esc--activa" if k == 0 else "", extra=x, html=h)
        for k, (h, x) in enumerate(escenas)))


# ---------- Banner 1 · Todos a bordo ----------
def boleto_comercio_html(c, oculto=False):
    e = html.escape
    grande, condicion = _boleto_beneficio(c.get("beneficios") or [])
    return """<li class="boleto"{oculto}>
          <span class="bol-etq">Parada<br>amiga</span>
          <span class="bol-disco">{disco}</span>
          <span class="bol-ben"><small>Beneficio</small>{grande}<span class="bol-cond">{cond}</span></span>
          <img class="bol-flecha" src="assets/banners/flecha-lima.webp" alt="" width="26" height="25">
        </li>""".format(
        oculto=' aria-hidden="true"' if oculto else "",
        disco=_logo_comercio(c, alt=not oculto),
        grande="<strong>{}</strong>".format(e(grande)) if grande else "",
        cond=e(condicion))


def banner_todos_a_bordo_html():
    comercios = comercios_adheridos()
    if not comercios:
        avisar("Banner «Todos a bordo»: no hay copia de la planilla de comercios (datos/comercios.json)")
        return ""
    return """<section class="bnr bnr-cuadro bnr-bordo" aria-label="Comercios adheridos a la Comunidad de Pasajerxs">
  <div class="bnr-bordo-tira">
    <ul class="bnr-bordo-col" style="--n:{n}" tabindex="0" aria-label="{n} comercios adheridos">
        {boletos}
        {copia}
    </ul>
  </div>
  <div class="bnr-bordo-cierre">
    <span class="bnr-etq">Línea 404</span>
    <p class="bnr-bordo-titulo">Subite a la <em>comunidad</em></p>
    <a href="comunidad.html#asociate" class="bnr-btn">Quiero ser pasajerx</a>
    {flecha}
  </div>
</section>""".format(n=len(comercios), flecha=FLECHA,
                     boletos="\n        ".join(boleto_comercio_html(c) for c in comercios),
                     copia="\n        ".join(boleto_comercio_html(c, oculto=True) for c in comercios))


# ---------- Banner 5 · Sacá tu pasaje ----------
EVENTO_VISIBLE_DESPUES_HORAS = 48   # con el sello «VIAJE REALIZADO», y después sale solo


def eventos_proximos():
    """Eventos de datos/eventos.json ordenados por fecha, sin los que ya
    pasaron hace más de EVENTO_VISIBLE_DESPUES_HORAS."""
    import json
    from datetime import datetime, timedelta, timezone
    ruta = os.path.join(ROOT, "datos", "eventos.json")
    if not os.path.exists(ruta):
        return []
    with open(ruta, encoding="utf-8") as fh:
        eventos = json.load(fh).get("eventos") or []
    ahora = datetime.now(timezone.utc)
    vigentes = []
    for ev in eventos:
        try:
            inicio = datetime.fromisoformat(ev["inicio"])
        except (KeyError, ValueError):
            avisar("Banner «Sacá tu pasaje»: fecha mal escrita en el evento {}".format(ev.get("slug", "?")))
            continue
        if inicio + timedelta(hours=EVENTO_VISIBLE_DESPUES_HORAS) > ahora:
            vigentes.append((inicio, ev))
    return [ev for _, ev in sorted(vigentes, key=lambda x: x[0])]


def boleto_evento_html(ev):
    e = html.escape
    detalles = " · ".join(e(d) for d in ev.get("detalles") or [])
    boton = ('<a class="evt-btn" href="{}" target="_blank" rel="noopener">{}</a>'.format(e(ev["link"]), e(ev.get("link_texto") or ev["link"]))
             if ev.get("link") else "")
    return """<article class="evt" style="{estilo}" data-inicio="{inicio}" data-dura-horas="{horas}">
        <div class="evt-cuerpo">
          <p class="evt-cuando"><span>{fecha}</span><span>{hora}</span></p>
          <h3 class="evt-titulo">{titulo} <em>{destacado}</em></h3>
          <p class="evt-bajada">{bajada}</p>
          <p class="evt-lugar">{lugar} <span>{direccion}</span></p>
          <p class="evt-detalles">{detalles}</p>
        </div>
        <div class="evt-talon">
          <div class="evt-cuenta" aria-hidden="true"></div>
          <p class="evt-entrada">{entrada}</p>
          {boton}
        </div>
        <p class="evt-sello" hidden>Viaje realizado</p>
      </article>""".format(
        estilo=e(_estilo_colores(ev.get("colores"))), inicio=e(ev["inicio"]), horas=EVENTO_VISIBLE_DESPUES_HORAS,
        fecha=e(ev.get("fecha_texto", "")), hora=e(ev.get("hora_texto", "")),
        titulo=e(ev.get("titulo", "")), destacado=e(ev.get("titulo_destacado", "")),
        bajada=e(ev.get("bajada", "")), lugar=e(ev.get("lugar", "")), direccion=e(ev.get("direccion", "")),
        detalles=detalles, entrada=e(ev.get("entrada", "")), boton=boton)


def banner_eventos_html():
    eventos = eventos_proximos()
    if not eventos:
        return ""
    return """<section class="bnr bnr-cuadro bnr-eventos" aria-label="Próximos eventos">
  <p class="bnr-eventos-h">Sacá tu pasaje {flecha}</p>
  {escenas}
</section>""".format(flecha=FLECHA, escenas=_escenas([(boleto_evento_html(ev), "") for ev in eventos], "Próximos eventos", cada=7))


# ---------- Banner 4 · Próxima parada ----------
def programas_con_horario():
    """Programas de datos/programacion.csv con día, hora, frecuencia y fecha
    de referencia: lo necesario para calcular la próxima emisión."""
    out = []
    for f in programacion_planilla():
        dia = _slugify(f.get("dia_semana", ""))
        if not (dia in DIA_LABEL_ES and re.match(r"^\d{1,2}:\d{2}", f.get("hora", ""))
                and f.get("frecuencia_dias", "").isdigit() and re.match(r"^\d{4}-\d{2}-\d{2}$", f.get("fecha_referencia", ""))):
            continue
        out.append({
            "slug": f["slug"],
            "nombre": nombre_programa(f),
            "conduce": conductores(f),
            "dia": dia,
            "hora": f["hora"][:5].zfill(5),
            "cada": int(f["frecuencia_dias"]),
            "ref": f["fecha_referencia"],
            "logo": logo_programa(f),
            "perfil": "programas/{}.html".format(f["slug"]) if f["slug"] in perfiles() else "",
        })
    return out


def banner_proxima_parada_html():
    import json
    progs = programas_con_horario()
    if not progs:
        avisar("Banner «Próxima parada»: no hay programas con día y hora en datos/programacion.csv")
        return ""
    datos = html.escape(json.dumps(progs, ensure_ascii=False, separators=(",", ":")))
    return """<section class="bnr bnr-cuadro bnr-parada" data-programas="{datos}" aria-label="Próxima parada de la programación">
  <div class="bnr-led" aria-hidden="true"><div class="bnr-led-corre"></div></div>
  <div class="bnr-parada-panel" aria-live="polite">
    <div class="bnr-parada-logo"></div>
    <p class="bnr-parada-etq">Próxima parada</p>
    <p class="bnr-parada-nombre"></p>
    <p class="bnr-parada-cuando"></p>
    <p class="bnr-parada-conduce"></p>
  </div>
  <ol class="bnr-recorrido" aria-label="Recorrido de la semana"></ol>
</section>""".format(datos=datos)


# ---------- Banner 2 · Tu recorrido como pasajerx ----------
# Textos tomados de Comunidad (COMUNIDAD_BODY): pasos, sorteos y aportes.
# Si cambian allá, cambiarlos también acá.
RECORRIDO_PARADAS = [
    ("Asociate", "Elegí tu aporte y sumate a la Comunidad de Pasajerxs."),
    ("Activá tu pase", "Si aportás a la comunidad, ya estás en la lista: no hace falta registrarte."),
    ("Mostralo", "Mostrá tu pase en los comercios adheridos y usá el beneficio."),
    ("Sorteos exclusivos para pasajerxs", "En SUBE Canal hacemos sorteos todos los meses."),
]
RECORRIDO_APORTES = [("Aporte mensual", "$5.000", "/ mes", False),
                     ("Aporte mensual", "$7.500", "/ mes", True),
                     ("Aporte único", "A voluntad", "", False)]


def banner_recorrido_html():
    e = html.escape
    paradas = "".join(
        '<li class="rec-parada" style="--i:{i}"><strong>{t}</strong><span>{d}</span></li>'.format(i=k, t=e(t), d=e(d))
        for k, (t, d) in enumerate(RECORRIDO_PARADAS))
    aportes = "".join(
        '<li{cls}><span>{t}</span><b>{p}</b><small>{s}</small>{tag}</li>'.format(
            cls=' class="es-recomendado"' if rec else "", t=e(t), p=e(p), s=e(s),
            tag='<em>Recomendado</em>' if rec else "")
        for t, p, s, rec in RECORRIDO_APORTES)
    escena1 = """<p class="bnr-volanta">Comunidad de pasajerxs</p>
      <h3 class="rec-titulo">Tu recorrido como <em>pasajerx</em></h3>
      <ol class="rec-linea" style="--paradas:{n}">{paradas}</ol>""".format(n=len(RECORRIDO_PARADAS), paradas=paradas)
    escena2 = """<p class="bnr-etq bnr-etq--lima">Elegí cómo subirte</p>
      <p class="rec-terminal-txt">Tu aporte sostiene la producción de Sube Canal y te suma a la Comunidad de Pasajerxs, con acceso a todos los beneficios de la red.</p>
      <ul class="rec-aportes">{aportes}</ul>
      <a href="comunidad.html#asociate" class="bnr-btn">Quiero ser pasajerx</a>
      {flecha}""".format(aportes=aportes, flecha=FLECHA)
    return """<section class="bnr bnr-cuadro bnr-recorrido-p" aria-label="Tu recorrido como pasajerx">
  {escenas}
</section>""".format(escenas=_escenas([(escena1, ' data-anim="rec"'), (escena2, "")], "Tu recorrido como pasajerx", cada=7))


# ---------- Banner 3 · Casa Chicha ----------
BANNER_COMERCIO_EXCLUSIVO = "casachicha-lp"   # slug de datos/comercios.json


def evento_en_lugar(nombre_lugar):
    """Evento de datos/eventos.json en ese lugar y su ventana: del lunes de su
    semana hasta que sale del banner 5. Devuelve (evento, desde, hasta) o None."""
    from datetime import datetime, timedelta, timezone
    ahora = datetime.now(timezone.utc)
    for ev in eventos_proximos():
        if ev.get("lugar", "").strip().lower() != nombre_lugar.strip().lower():
            continue
        inicio = datetime.fromisoformat(ev["inicio"])
        desde = (inicio - timedelta(days=inicio.weekday())).replace(hour=0, minute=0, second=0)
        hasta = inicio + timedelta(hours=EVENTO_VISIBLE_DESPUES_HORAS)
        if hasta > ahora:
            return ev, desde, hasta
    return None


def banner_casa_chicha_html():
    """Banner 3: boleto exclusivo de un comercio, con un talón por beneficio.
    La semana de un evento en ese lugar suma una segunda escena con el evento."""
    e = html.escape
    c = next((x for x in (comercios_adheridos() or []) if x["slug"] == BANNER_COMERCIO_EXCLUSIVO), None)
    if not c:
        avisar("Banner Casa Chicha: no está {} en datos/comercios.json".format(BANNER_COMERCIO_EXCLUSIVO))
        return ""
    talones = "".join(
        '<div class="chi-talon" style="--i:{i}"><small>Beneficio</small>{grande}<span>{cond}</span><i class="chi-agujero" aria-hidden="true"></i></div>'.format(
            i=k, grande="<strong>{}</strong>".format(e(g)) if g else "", cond=e(cond))
        for k, (g, cond) in enumerate(_boleto_beneficio([b]) for b in c.get("beneficios") or []))
    ig = c.get("instagram")
    # Identidad de Casa Chicha (manual de uso): magenta, turquesa, amarillo; logo
    # blanco con el pañuelo, arcos amarillos, cruz con línea, caja turquesa con sombra blanca.
    a = "assets/banners/chicha/"
    escena1 = """<img class="chi-arcos" src="{a}arcos-amarillos.webp?v={v_arcos}" alt="" width="420" height="391">
      <img class="chi-logo" src="{a}logo-blanco.webp?v={v_logo}" alt="{nombre}" width="360" height="279">
      <span class="bnr-etq chi-etq">Parada amiga</span>
      <p class="chi-cruz" aria-hidden="true">×</p>
      <div class="chi-talones">{talones}</div>""".format(a=a, v_arcos=_version(a + "arcos-amarillos.webp"), v_logo=_version(a + "logo-blanco.webp"),
                       nombre=e(c["nombre"]), talones=talones)
    pie = """<div class="chi-pie">
    <a href="comunidad.html#asociate" class="bnr-btn">Quiero ser pasajerx</a>
    {ig}
    {flecha}
  </div>""".format(flecha=FLECHA,
                   ig='<a class="chi-ig" href="https://www.instagram.com/{0}/" target="_blank" rel="noopener">@{0}</a>'.format(e(ig)) if ig else "")
    escenas = [(escena1, ' data-anim="chi"')]
    hay = evento_en_lugar(c["nombre"])
    if hay:
        ev, desde, hasta = hay
        escenas.append(("""<div class="chi-evento" style="{estilo}">
        <p class="chi-evento-cuando">{fecha} · {hora}</p>
        <p class="chi-evento-titulo">{titulo} <em>{destacado}</em></p>
        <p class="chi-evento-bajada">{bajada}</p>
        <p class="chi-evento-lugar">{lugar} <span>{direccion}</span></p>
        <p class="chi-evento-entrada">{entrada}</p>
        <img class="chi-evento-logo" src="{a}logo-blanco.webp?v={v_logo}" alt="" width="360" height="279">
      </div>""".format(estilo=e(_estilo_colores(ev.get("colores"))), fecha=e(ev.get("fecha_texto", "")), hora=e(ev.get("hora_texto", "")),
                       titulo=e(ev.get("titulo", "")), destacado=e(ev.get("titulo_destacado", "")), bajada=e(ev.get("bajada", "")),
                       lugar=e(ev.get("lugar", "")), direccion=e(ev.get("direccion", "")), entrada=e(ev.get("entrada", "")),
                       a=a, v_logo=_version(a + "logo-blanco.webp")),
                        ' data-desde="{}" data-hasta="{}" hidden'.format(desde.isoformat(), hasta.isoformat())))
    return """<section class="bnr bnr-cuadro bnr-chicha" aria-label="Beneficio exclusivo de {nombre} para pasajerxs">
  {escenas}
  {pie}
</section>""".format(nombre=e(c["nombre"]), escenas=_escenas(escenas, "Casa Chicha", cada=6), pie=pie)


# ---------- Banner 6 · Roots (exclusivo, adaptado del zócalo de su PNT) ----------
def banner_roots_html():
    import json
    e = html.escape
    ruta = os.path.join(ROOT, "datos", "roots.json")
    if not os.path.exists(ruta):
        return ""
    with open(ruta, encoding="utf-8") as fh:
        r = json.load(fh)
    c = next((x for x in (comercios_adheridos() or []) if x["slug"] == r.get("slug")), None)
    if not c:
        avisar("Banner Roots: no está {} en datos/comercios.json".format(r.get("slug")))
        return ""
    col = r.get("colores") or {}
    estilo = ";".join("--roots-{}:{}".format(k, v) for k, v in col.items() if re.match(r"^#[0-9a-fA-F]{3,8}$", str(v)))
    grande, cond = _boleto_beneficio(c.get("beneficios") or [])
    logo = '<img class="roots-logo" src="{}?v={}" alt="Roots Cooperativa" width="520" height="470">'.format(e(r["logo"]), _version(r["logo"]))
    escena1 = """{logo}
      <div class="roots-ben"><small>Beneficio</small>{grande}<span>{cond}</span></div>""".format(
        logo=logo, grande="<strong>{}</strong>".format(e(grande)) if grande else "", cond=e(cond))
    escena2 = '<ul class="roots-fotos">{}</ul>'.format("".join(
        '<li class="roots-foto--{}" style="--i:{}"><img src="{}?v={}" alt="{}" loading="lazy" decoding="async"></li>'.format(
            e(os.path.splitext(os.path.basename(src))[0]), k, e(src), _version(src), e(alt))
        for k, (src, alt) in enumerate(r.get("fotos") or [])))
    escena3 = """<p class="roots-h">{titulo}</p>
      <dl class="roots-horarios">{horarios}</dl>
      <p class="roots-ig"><a href="https://www.instagram.com/{ig}/" target="_blank" rel="noopener">@{ig}</a></p>
      <p class="roots-wsp">WSP: {wsp}</p>
      <p class="roots-envios">{envios}</p>""".format(
        titulo=e(r.get("horario_titulo", "")), ig=e(r.get("instagram", "")), wsp=e(r.get("whatsapp", "")), envios=e(r.get("envios", "")),
        horarios="".join("<div><dt>{}</dt><dd>{}</dd></div>".format(e(d), e(h)) for d, h in r.get("horarios") or []))
    return """<section class="bnr bnr-cuadro bnr-roots" style="{estilo}" aria-label="Beneficio de Roots Cooperativa para pasajerxs">
  <span class="bnr-etq roots-etq">Parada amiga</span>
  {escenas}
  <div class="roots-pie">
    <a href="comunidad.html#asociate" class="bnr-btn">Quiero ser pasajerx</a>
    {flecha}
  </div>
</section>""".format(estilo=e(estilo), flecha=FLECHA,
                     escenas=_escenas([(escena1, ""), (escena2, ' data-anim="roots"'), (escena3, "")], "Roots Cooperativa", cada=5))


# ============================================================
# VERSIÓN HORIZONTAL FINA: la franja de la Home de subecanal.com.ar
# (1112 × 110 px en compu, 339 × 90 en celular). Misma lógica y datos que
# los cuadrados; medidas en cqh (alto de la franja). En celular el botón
# queda reducido a la flecha.
# ============================================================
def _cta_fino(texto="Quiero ser pasajerx", href="comunidad.html#asociate"):
    return ('<a href="{h}" class="bnr-btn fino-btn">{t}</a>'
            '<a href="{h}" class="fino-btn-flecha" aria-label="{t}">{f}</a>').format(h=href, t=html.escape(texto), f=FLECHA)


def banner_todos_a_bordo_fino_html():
    e = html.escape
    comercios = comercios_adheridos()
    if not comercios:
        return ""

    def bolito(c, oculto=False):
        g, cond = _boleto_beneficio(c.get("beneficios") or [])
        return ('<li class="bolito"{o}><span class="bolito-disco">{logo}</span>'
                '<span class="bolito-ben">{g}<small>{c}</small></span></li>').format(
            o=' aria-hidden="true"' if oculto else "", logo=_logo_comercio(c, alt=not oculto, ancho=64),
            g="<strong>{}</strong>".format(e(g)) if g else "", c=e(cond))
    return """<section class="bnr bnr-fino bnr-bordo" aria-label="Comercios adheridos a la Comunidad de Pasajerxs">
  <p class="fino-titulo"><span class="bnr-etq">Línea 404</span>Subite a la <em>comunidad</em></p>
  <div class="bnr-bordo-tira">
    <ul class="bnr-bordo-col" style="--n:{n}" tabindex="0" aria-label="{n} comercios adheridos">{a}{b}</ul>
  </div>
  {cta}
</section>""".format(n=len(comercios), cta=_cta_fino(),
                     a="".join(bolito(c) for c in comercios), b="".join(bolito(c, True) for c in comercios))


def banner_recorrido_fino_html():
    e = html.escape
    paradas = "".join('<li class="rec-parada" style="--i:{}"><strong>{}</strong></li>'.format(k, e(t))
                      for k, (t, _) in enumerate(RECORRIDO_PARADAS))
    aportes = "".join(
        '<li{cls}><span>{t}</span><b>{p}</b><small>{s}</small></li>'.format(
            cls=' class="es-recomendado"' if rec else "", t=e(t), p=e(p), s=e(s))
        for t, p, s, rec in RECORRIDO_APORTES)
    escena1 = """<p class="fino-titulo">Tu recorrido como <em>pasajerx</em></p>
      <ol class="rec-linea" style="--paradas:{n}">{p}</ol>""".format(n=len(RECORRIDO_PARADAS), p=paradas)
    escena2 = """<p class="fino-titulo"><span class="bnr-etq bnr-etq--lima">Asociate</span>Elegí cómo subirte</p>
      <ul class="rec-aportes">{}</ul>""".format(aportes)
    return """<section class="bnr bnr-fino bnr-recorrido-p" aria-label="Tu recorrido como pasajerx">
  {escenas}
  {cta}
</section>""".format(escenas=_escenas([(escena1, ' data-anim="rec"'), (escena2, "")], "Tu recorrido como pasajerx", cada=7), cta=_cta_fino())


def banner_casa_chicha_fino_html():
    e = html.escape
    c = next((x for x in (comercios_adheridos() or []) if x["slug"] == BANNER_COMERCIO_EXCLUSIVO), None)
    if not c:
        return ""
    a = "assets/banners/chicha/"
    talones = "".join(
        '<div class="chi-talon" style="--i:{i}">{g}<span>{cond}</span><i class="chi-agujero" aria-hidden="true"></i></div>'.format(
            i=k, g="<strong>{}</strong>".format(e(g)) if g else "", cond=e(cond))
        for k, (g, cond) in enumerate(_boleto_beneficio([b]) for b in c.get("beneficios") or []))
    escena1 = """<img class="chi-logo" src="{a}logo-blanco.webp?v={v}" alt="{n}" width="360" height="279">
      <span class="bnr-etq chi-etq">Parada amiga</span>
      <div class="chi-talones">{t}</div>""".format(a=a, v=_version(a + "logo-blanco.webp"), n=e(c["nombre"]), t=talones)
    escenas = [(escena1, ' data-anim="chi"')]
    hay = evento_en_lugar(c["nombre"])
    if hay:
        ev, desde, hasta = hay
        escenas.append(("""<div class="chi-evento" style="{estilo}">
        <p class="chi-evento-cuando">{fecha} · {hora}</p>
        <p class="chi-evento-titulo">{titulo} <em>{destacado}</em></p>
        <p class="chi-evento-entrada">{entrada}</p>
      </div>""".format(estilo=e(_estilo_colores(ev.get("colores"))), fecha=e(ev.get("fecha_texto", "")), hora=e(ev.get("hora_texto", "")),
                       titulo=e(ev.get("titulo", "")), destacado=e(ev.get("titulo_destacado", "")), entrada=e(ev.get("entrada", ""))),
                        ' data-desde="{}" data-hasta="{}" hidden'.format(desde.isoformat(), hasta.isoformat())))
    return """<section class="bnr bnr-fino bnr-chicha" aria-label="Beneficio exclusivo de {n} para pasajerxs">
  <img class="chi-arcos" src="{a}arcos-amarillos.webp?v={v}" alt="" width="420" height="391">
  {escenas}
  <div class="chi-pie">{cta}</div>
</section>""".format(n=e(c["nombre"]), a=a, v=_version(a + "arcos-amarillos.webp"),
                     escenas=_escenas(escenas, "Casa Chicha", cada=6), cta=_cta_fino())


def banner_proxima_parada_fino_html():
    html_cuadro = banner_proxima_parada_html()
    return html_cuadro.replace("bnr bnr-cuadro bnr-parada", "bnr bnr-fino bnr-parada", 1)


def banner_eventos_fino_html():
    eventos = eventos_proximos()
    if not eventos:
        return ""
    return """<section class="bnr bnr-fino bnr-eventos" aria-label="Próximos eventos">
  <p class="bnr-eventos-h">Sacá tu<br>pasaje {flecha}</p>
  {escenas}
</section>""".format(flecha=FLECHA, escenas=_escenas([(boleto_evento_html(ev), "") for ev in eventos], "Próximos eventos", cada=7))


def banner_rotador_fino_html():
    """Franja de la Home (espacio «Sponsors oficiales»): turna tres banners finos."""
    finos = [h for h in (banner_todos_a_bordo_fino_html(), banner_proxima_parada_fino_html(), banner_recorrido_fino_html()) if h]
    if not finos:
        return ""
    return """<section class="bnr bnr-rotador" aria-label="Banners de SUBE">
  {}
</section>""".format(_escenas([(h, "") for h in finos], "Banners de SUBE", cada=10))


def banners_fotos():
    """Banners de comercios hechos con piezas del equipo (datos/banners-fotos.json)."""
    import json
    ruta = os.path.join(ROOT, "datos", "banners-fotos.json")
    if not os.path.exists(ruta):
        return {}
    with open(ruta, encoding="utf-8") as fh:
        return {b["slug"]: b for b in json.load(fh).get("banners") or []}


def banner_fotos_html(slug):
    """Banner cuadrado de un comercio con sus piezas: las escenas se turnan
    (la siguiente sube), la foto hace un zoom suave y lleva la flecha de SUBE.
    Todo el banner lleva al enlace; los puntos quedan por encima."""
    e = html.escape
    b = banners_fotos().get(slug)
    if not b:
        return ""
    escenas = []
    for src, alt in b.get("escenas") or []:
        if not os.path.exists(os.path.join(ROOT, src)):
            avisar("Banner de {}: falta la imagen {}".format(b["nombre"], src))
            continue
        escenas.append(('<img src="{}?v={}" alt="{}" width="720" height="720" decoding="async">'.format(e(src), _version(src), e(alt)), ""))
    if not escenas:
        return ""
    return """<section class="bnr bnr-cuadro bnr-fotos" aria-label="{nombre}">
  {escenas}
  <a class="bnr-fotos-enlace" href="{enlace}" aria-label="{nombre}: ver beneficios de la Comunidad de Pasajerxs"></a>
  {flecha}
</section>""".format(nombre=e(b["nombre"]), enlace=e(b.get("enlace") or "comunidad.html#beneficios"), flecha=FLECHA,
                     escenas=_escenas(escenas, b["nombre"], cada=6))


def banner_relevo_html(primero, respaldo):
    """Un espacio que nunca queda vacío: si el primer banner se oculta solo
    (por ejemplo, «Sacá tu pasaje» sin eventos), aparece el de respaldo."""
    hijos = [h for h in (primero, respaldo) if h]
    return '<div class="bnr-relevo">{}</div>'.format("\n".join(hijos)) if hijos else ""


def banner_roots_fino_html():
    cuadro = banner_roots_html()
    return cuadro.replace("bnr bnr-cuadro bnr-roots", "bnr bnr-fino bnr-roots", 1) if cuadro else ""


# Letra monoespaciada de las etiquetas de boleto (solo en las páginas con banners)
FUENTE_MONO = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Roboto+Mono:wght@500;700&family=Barlow+Semi+Condensed:wght@500;900&display=swap">'


if __name__ == "__main__":
    NEWS = load_news()
    write(
        "index.html",
        page_html(
            "SUBE :: Un viaje colectivo por La Plata",
            "SUBE es un medio de comunicación autogestivo con identidad platense. Conocé los beneficios de la Comunidad de Pasajerxs y sumate como socix.",
            HOME_BODY.format(
                list_id=LIVE_PLAYLIST_ID,
                perfiles=perfiles_json(),
                franja_programas=franja_programas_html(),
                noticias_destacadas=NOTICIAS_DESTACADAS.replace("{featured_news}", home_featured_news_html(NEWS))
                if visible("noticias") and NEWS else "",
                banner_franja=banner_rotador_fino_html(),
                banner_cuadros="\n".join(h for h in (
                    banner_fotos_html("mascaro"),
                    banner_relevo_html(banner_eventos_html(), banner_proxima_parada_html()),
                    banner_fotos_html("refugio62"),
                ) if h),
            ),
            depth=0,
            active=None,
            extra_scripts=["planillas.js", "schedule.js", "next-stop.js", "banners.js"],
            extra_head=FUENTE_MONO,
        ),
    )
    write(
        "comunidad.html",
        page_html(
            "Comunidad · SUBE",
            "La Comunidad de Pasajerxs de SUBE: beneficios en comercios amigos y cómo sumarte con tu aporte.",
            COMUNIDAD_BODY.replace("{boton_ubicacion}", BOTON_UBICACION.format(pin=PIN_ICON) if GEOLOCALIZACION_ACTIVA else ""),
            depth=0,
            active="comunidad",
            # Con la planilla, los logos salen solo de ahí (no de imágenes viejas cargadas a mano)
            extra_scripts=(([] if comercios_planilla() else ["logo-autoload.js"])
                           + (["geo.js", "carousel.js"] if GEOLOCALIZACION_ACTIVA else ["carousel.js"])),
        ),
    )
    write(
        "contenidos.html",
        page_html(
            "Contenidos · SUBE",
            "Programación y noticias de SUBE.",
            CONTENIDOS_BODY.replace("{grilla}", grilla_contenidos_html()).replace(
                "{bloque_noticias}", BLOQUE_NOTICIAS if visible("noticias") else "    </div>\n  </section>\n"),
            depth=0,
            active="contenidos",
            extra_scripts=["planillas.js", "schedule.js", "schedule-grid.js"],
        ),
    )
    if visible("noticias"):
        write(
            "noticias.html",
            page_html(
                "Noticias · SUBE",
                "Noticias de actualidad, coberturas y notas de la redacción de SUBE, desde La Plata.",
                news_index_body(NEWS),
                depth=0,
                active="noticias",
                extra_scripts=["news.js"],
            ),
        )
        write_news_articles(NEWS)
    else:
        write("noticias.html", pagina_oculta("Noticias"))
    write(
        "mi-pase.html",
        page_html(
            "Mi pase · SUBE",
            "Mi pase: el boleto de la Comunidad de Pasajerxs de SUBE y la verificación de membresías para comercios adheridos.",
            mi_pase_body("publico"),
            depth=0,
            active="mipase",
            extra_scripts=["mi-pase-config.js", "mi-pase-inicio.js"],
        ),
    )
    for ruta, modo, titulo in ((ACCESO_EQUIPO, "equipo", "Acceso del equipo · SUBE"),
                               (ACCESO_GESTION, "admin", "Gestión de Mi pase · SUBE")):
        write(ruta, page_html(titulo, "Acceso interno de SUBE.", mi_pase_body(modo), depth=0, active=None,
                              extra_scripts=["mi-pase-config.js", "mi-pase-inicio.js"], noindex=True))
    write(
        "credencial.html",
        page_html(
            "Verificar credencial · SUBE",
            "Verificación de credenciales del equipo de trabajo de SUBE.",
            CREDENCIAL_BODY,
            depth=0,
            active=None,
            extra_scripts=["mi-pase-config.js", "mi-pase-inicio.js"],
        ),
    )
    write(
        "tienda.html",
        page_html(
            "Tienda · SUBE",
            "Tienda de SUBE. Próximamente.",
            TIENDA_BODY,
            depth=0,
            active="tienda",
        ) if visible("tienda") else pagina_oculta("Tienda"),
    )
    write(
        "contacto.html",
        page_html(
            "Contacto · SUBE",
            "Contactate con SUBE.",
            CONTACTO_BODY,
            depth=0,
            active="contacto",
        ),
    )

    for p in programas_perfiles():
        write(
            "programas/{}.html".format(p["slug"]),
            page_html(
                "{} · SUBE".format(p["name"]),
                "{} — programa de SUBE. Playlist, quiénes lo hacen y redes.".format(p["name"]),
                program_body(p),
                depth=1,
                active="contenidos",
            ),
        )

    # Modo revisión (lo usa GitHub al publicar): cualquier aviso cuenta como
    # error para que se vea la cruz roja y no se publique algo roto.
    if "--revisar" in sys.argv and AVISOS:
        for msg in AVISOS:
            print("::error::" + msg)
        sys.exit(1)

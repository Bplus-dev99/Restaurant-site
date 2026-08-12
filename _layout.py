"""
ELAIA — SHARED LAYOUT
=====================
Every page is built from these pieces so the navigation, footer and <head>
boilerplate stay identical across all six pages. Running build.py writes
plain, readable static HTML — there is no framework or build tool needed to
serve the site, only to regenerate it.
"""

BRAND = "Elaia"
PHONE_DISPLAY = "+357 25 761 480"
PHONE_LINK = "+35725761480"
EMAIL = "reservations@elaia-cy.example"
ADDRESS_1 = "14 Odos Ippokratous"
ADDRESS_2 = "Neapolis, Limassol 3106, Cyprus"

NAV = [
    ("index.html", "Home"),
    ("menu.html", "Menu"),
    ("about.html", "About"),
    ("gallery.html", "Gallery"),
    ("reservations.html", "Reservations"),
    ("contact.html", "Contact"),
]

HOURS = [
    ("Tuesday – Thursday", "18:00 – 23:00"),
    ("Friday – Saturday", "12:30 – 15:00, 18:00 – 00:00"),
    ("Sunday", "12:30 – 17:00"),
    ("Monday", "Closed"),
]


def head(title, description, page, extra_head=""):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">

  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#faf7f1">
  <link rel="canonical" href="https://elaia-cy.example/{page}">

  <!-- Open Graph: controls the preview card when the link is shared -->
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{BRAND}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="https://elaia-cy.example/{page}">
  <meta name="twitter:card" content="summary_large_image">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">

  <link rel="stylesheet" href="css/style.css">
{extra_head}</head>
<body>

<a class="skip-link" href="#main">Skip to main content</a>
'''


def structured_data():
    """
    Restaurant schema. This is what lets Google surface hours, address and
    price range directly in search results — high value for a local business
    and cheap to add.
    """
    hours_json = """
      { "@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday","Wednesday","Thursday"], "opens": "18:00", "closes": "23:00" },
      { "@type": "OpeningHoursSpecification", "dayOfWeek": ["Friday","Saturday"], "opens": "12:30", "closes": "15:00" },
      { "@type": "OpeningHoursSpecification", "dayOfWeek": ["Friday","Saturday"], "opens": "18:00", "closes": "00:00" },
      { "@type": "OpeningHoursSpecification", "dayOfWeek": "Sunday", "opens": "12:30", "closes": "17:00" }"""
    return f'''  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "Restaurant",
    "name": "{BRAND}",
    "description": "Modern Mediterranean cooking in Limassol, Cyprus.",
    "servesCuisine": ["Mediterranean", "Modern European", "Cypriot"],
    "priceRange": "€€€",
    "telephone": "{PHONE_DISPLAY}",
    "email": "{EMAIL}",
    "address": {{
      "@type": "PostalAddress",
      "streetAddress": "{ADDRESS_1}",
      "addressLocality": "Limassol",
      "postalCode": "3106",
      "addressCountry": "CY"
    }},
    "acceptsReservations": "True",
    "openingHoursSpecification": [{hours_json}
    ]
  }}
  </script>
'''


def logo(tag="span"):
    return (f'<{tag} class="brand__name">{BRAND}</{tag}>'
            f'<span class="brand__sub">Limassol</span>')


def header(current):
    """`current` is the filename of the page being rendered."""
    links = []
    for href, label in NAV:
        active = href == current
        # aria-current is the accessible way to mark the current page —
        # the underline alone would be colour/style only, which fails
        # "don't rely on visuals alone to communicate state".
        attrs = ' class="nav__link is-current" aria-current="page"' if active \
            else ' class="nav__link"'
        links.append(f'        <li><a href="{href}"{attrs}>{label}</a></li>')
    links_html = "\n".join(links)

    return f'''<header class="site-header" id="siteHeader">
  <nav class="nav" aria-label="Primary">
    <a class="brand" href="index.html" aria-label="{BRAND} — home">
      {logo()}
    </a>

    <button class="nav__toggle" id="navToggle"
            aria-expanded="false" aria-controls="navMenu" aria-label="Open menu">
      <span class="nav__bar"></span>
      <span class="nav__bar"></span>
      <span class="nav__bar"></span>
    </button>

    <div class="nav__panel" id="navMenu">
      <ul class="nav__list">
{links_html}
      </ul>
      <a class="btn btn--primary btn--sm nav__cta" href="reservations.html">Reserve a table</a>
    </div>
  </nav>
</header>

<main id="main">
'''


def footer():
    hours_rows = "\n".join(
        f'          <div class="fhours__row"><dt>{d}</dt><dd>{t}</dd></div>'
        for d, t in HOURS)
    nav_links = "\n".join(
        f'          <li><a href="{h}">{l}</a></li>' for h, l in NAV)

    return f'''</main>

<footer class="site-footer">
  <div class="container footer__grid">

    <div class="footer__brand">
      <p class="brand brand--footer">{logo()}</p>
      <p class="footer__blurb">
        Modern Mediterranean cooking on the Limassol seafront. Family-run
        since 2011, built on Cypriot produce and a short, seasonal menu.
      </p>
      <ul class="social" role="list">
        <li><a href="#" aria-label="{BRAND} on Instagram">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true">
            <rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/>
            <circle cx="17.2" cy="6.8" r="1.1" fill="currentColor" stroke="none"/>
          </svg></a></li>
        <li><a href="#" aria-label="{BRAND} on Facebook">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true">
            <path d="M14.6 8.4H17V5.1h-2.4a3.5 3.5 0 0 0-3.5 3.5v2.3H8.8v3.3h2.3V21h3.4v-6.8H17l.5-3.3h-2.9V9.1a.7.7 0 0 1 .7-.7Z"/>
          </svg></a></li>
        <li><a href="#" aria-label="{BRAND} on TripAdvisor">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true">
            <circle cx="7.3" cy="12" r="4.3"/><circle cx="16.7" cy="12" r="4.3"/>
            <circle cx="7.3" cy="12" r="1.3" fill="currentColor" stroke="none"/>
            <circle cx="16.7" cy="12" r="1.3" fill="currentColor" stroke="none"/>
          </svg></a></li>
      </ul>
    </div>

    <nav class="footer__col" aria-label="Footer">
      <h2 class="footer__h">Explore</h2>
      <ul role="list">
{nav_links}
      </ul>
    </nav>

    <div class="footer__col">
      <h2 class="footer__h">Find us</h2>
      <address class="footer__address">
        {ADDRESS_1}<br>{ADDRESS_2}<br><br>
        <a href="tel:{PHONE_LINK}">{PHONE_DISPLAY}</a><br>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
      </address>
    </div>

    <div class="footer__col">
      <h2 class="footer__h">Hours</h2>
      <dl class="fhours">
{hours_rows}
      </dl>
    </div>

  </div>

  <div class="container footer__base">
    <p>&copy; <span id="year">2026</span> {BRAND}, Limassol. All rights reserved.</p>
    <p class="footer__credit">Site by <a href="#">Barrie</a></p>
  </div>
</footer>

<script src="js/script.js"></script>
</body>
</html>
'''


def page_hero(eyebrow, h1, lede, img_html, *, compact=False):
    """Shared banner used at the top of every inner page."""
    cls = "pagehero pagehero--compact" if compact else "pagehero"
    return f'''<section class="{cls}">
  <div class="pagehero__media">
    {img_html}
  </div>
  <div class="container pagehero__inner">
    <p class="eyebrow">{eyebrow}</p>
    <h1>{h1}</h1>
    <p class="pagehero__lede">{lede}</p>
  </div>
</section>
'''

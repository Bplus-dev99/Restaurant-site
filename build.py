#!/usr/bin/env python3
"""Generate the six static HTML pages for Elaia."""
import pathlib
from _images import picture, src
from _layout import (head, header, footer, structured_data, page_hero,
                     BRAND, PHONE_DISPLAY, PHONE_LINK, EMAIL,
                     ADDRESS_1, ADDRESS_2, HOURS)

OUT = pathlib.Path(__file__).parent


def write(name, html):
    (OUT / name).write_text(html)
    print(f"  wrote {name}")


# ===================================================================
# HOME
# ===================================================================
def build_home():
    featured = [
        ("greens", "Horta & Burnt Lemon", "Wild winter greens, charred lemon, Kalamata olive oil.", "€11"),
        ("clams", "Clams Avgolemono", "Local clams, egg-lemon broth, wild fennel, grilled sourdough.", "€19"),
        ("roast", "Slow Lamb, Nine Hours", "Troodos lamb shoulder, cracked wheat, yoghurt, mint.", "€32"),
    ]
    cards = []
    for i, (key, name, desc, price) in enumerate(featured):
        cards.append(f'''      <article class="dish reveal{f' reveal--d{i}' if i else ''}">
        <div class="dish__media">
          {picture(key, 700, 875, sizes="(min-width:900px) 33vw, 90vw")}
        </div>
        <div class="dish__body">
          <h3 class="dish__name">{name}</h3>
          <p class="dish__desc">{desc}</p>
          <p class="dish__price">{price}</p>
        </div>
      </article>''')
    cards_html = "\n".join(cards)

    quotes = [
        ("The kind of place you cancel other plans for. We came for one course and stayed four hours.",
         "Eleni P.", "Nicosia"),
        ("Everything tasted of the island — the tomatoes, the oil, the lamb. Nothing was trying to be French.",
         "Marcus R.", "Visiting from Berlin"),
        ("They remembered my mother's name and her wine. That is rarer than good cooking.",
         "Christos A.", "Regular since 2014"),
    ]
    q_html = "\n".join(f'''      <li class="quote reveal{f' reveal--d{i}' if i else ''}">
        <div class="quote__stars" role="img" aria-label="Rated 5 out of 5">★★★★★</div>
        <blockquote><p>{t}</p></blockquote>
        <p class="quote__by"><strong>{n}</strong><span>{c}</span></p>
      </li>''' for i, (t, n, c) in enumerate(quotes))

    hours_rows = "\n".join(
        f'            <div class="hours__row"><dt>{d}</dt><dd>{t}</dd></div>'
        for d, t in HOURS)

    body = f'''
<section class="hero">
  <div class="hero__media">
    {picture("hero_home", 1600, 1000, sizes="100vw", lazy=False, fetch="high")}
  </div>
  <div class="container hero__inner">
    <p class="eyebrow eyebrow--light reveal">Limassol &middot; Modern Mediterranean</p>
    <h1 class="hero__title reveal reveal--d1">
      The island on<br><em>a single table.</em>
    </h1>
    <p class="hero__lede reveal reveal--d2">
      Elaia cooks what Cyprus grows, catches and presses — plainly, and
      in season. Fourteen tables, one short menu, and a kitchen that
      changes it whenever the market does.
    </p>
    <div class="hero__actions reveal reveal--d3">
      <a class="btn btn--primary" href="reservations.html">Reserve a table</a>
      <a class="btn btn--ghost" href="menu.html">See the menu</a>
    </div>
  </div>
  <p class="hero__note reveal reveal--d4">
    Dinner from 18:00, Tuesday to Sunday &middot; <a href="tel:{PHONE_LINK}">{PHONE_DISPLAY}</a>
  </p>
</section>

<section class="section intro">
  <div class="container intro__grid">
    <div class="reveal">
      <p class="eyebrow">Since 2011</p>
      <h2>A short menu,<br><em>because the island is small.</em></h2>
    </div>
    <div class="intro__text reveal reveal--d1">
      <p>
        We buy from eleven growers, three fishermen and one mill — all of
        them within an hour of the door. That limits us, and the limit is
        the point. If the sea is rough, the fish comes off the menu. If
        the tomatoes are not worth eating, we do not serve them.
      </p>
      <p>
        What arrives at your table was almost certainly on the island
        yesterday.
      </p>
      <a class="text-link" href="about.html">Read our story</a>
    </div>
  </div>
</section>

<section class="section section--tint">
  <div class="container">
    <header class="section__head section__head--split reveal">
      <div>
        <p class="eyebrow">This week</p>
        <h2>On the menu now.</h2>
      </div>
      <a class="text-link" href="menu.html">Full menu</a>
    </header>
    <div class="dish-grid">
{cards_html}
    </div>
  </div>
</section>

<section class="section split">
  <div class="container split__grid">
    <figure class="split__media reveal">
      {picture("atmosphere", 900, 1100, sizes="(min-width:900px) 45vw, 90vw")}
    </figure>
    <div class="split__body reveal reveal--d1">
      <p class="eyebrow">The room</p>
      <h2>Old stone, low light,<br><em>no hurry.</em></h2>
      <p>
        The building was a carob warehouse until 1974. We kept the stone,
        the beams and the awkward pillar in the middle of the room, and
        added fourteen tables, linen, and enough space between them to
        have a conversation nobody else can hear.
      </p>
      <p>
        Service is unhurried by design. A table is yours for the evening —
        we do not turn them.
      </p>
      <a class="text-link" href="gallery.html">See the room</a>
    </div>
  </div>
</section>

<section class="section section--dark">
  <div class="container">
    <header class="section__head reveal">
      <p class="eyebrow eyebrow--light">Guests</p>
      <h2>What people say.</h2>
    </header>
    <ul class="quote-grid" role="list">
{q_html}
    </ul>
  </div>
</section>

<section class="section">
  <div class="container visit__grid">
    <div class="reveal">
      <p class="eyebrow">Visit</p>
      <h2>Find us.</h2>
      <address class="visit__address">
        {ADDRESS_1}<br>{ADDRESS_2}
      </address>
      <p class="visit__contact">
        <a href="tel:{PHONE_LINK}">{PHONE_DISPLAY}</a><br>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
      </p>
      <dl class="hours">
{hours_rows}
      </dl>
      <p class="visit__note">
        Kitchen closes 45 minutes before the listed time. Last orders 30
        minutes before.
      </p>
    </div>
    <figure class="visit__media reveal reveal--d1">
      {picture("terrace", 900, 900, sizes="(min-width:900px) 45vw, 90vw")}
    </figure>
  </div>
</section>

<section class="cta-band">
  <div class="container cta-band__inner reveal">
    <h2>Book a table.</h2>
    <p>Evenings fill first at the weekend. Larger parties, give us a day's notice.</p>
    <div class="cta-band__actions">
      <a class="btn btn--light" href="reservations.html">Reserve online</a>
      <a class="btn btn--outline-light" href="tel:{PHONE_LINK}">{PHONE_DISPLAY}</a>
    </div>
  </div>
</section>
'''
    return (head(
        f"{BRAND} — Modern Mediterranean Restaurant in Limassol, Cyprus",
        "Elaia is a modern Mediterranean restaurant in Limassol, Cyprus. "
        "Seasonal Cypriot produce, a short daily menu and fourteen tables. "
        "Open Tuesday to Sunday — book online.",
        "index.html",
        extra_head=structured_data())
        + header("index.html") + body + footer())


# ===================================================================
# MENU
# ===================================================================
def build_menu():
    sections = [
        ("starters", "Starters", "meze",
         "Small plates, meant for the middle of the table.", [
             ("Horta & Burnt Lemon", "Wild winter greens, charred lemon, Kalamata olive oil.", "11", []),
             ("Elaia Bread & Oil", "Sourdough baked hourly, first-press oil from the Chrysanthou mill, sea salt.", "7", ["v"]),
             ("Grilled Halloumi, Honey & Thyme", "Nine-month halloumi from Kalo Chorio, thyme honey, cracked pepper.", "13", ["v"]),
             ("Taramasalata, Whipped Cold", "Smoked roe, potato, lemon; served with warm flatbread.", "12", []),
             ("Tomatoes & Anari", "Three varieties, fresh anari cheese, wild oregano, oil.", "12", ["v"]),
         ]),
        ("mains", "Main Courses", "roast",
         "Cooked over charcoal or slowly, rarely in between.", [
             ("Slow Lamb, Nine Hours", "Troodos lamb shoulder, cracked wheat, sheep's yoghurt, mint.", "32", []),
             ("Charcoal Chicken, Lemon & Bay", "Free-range from Pyrgos, brined overnight, grilled whole for two.", "28", []),
             ("Pork Belly & Coriander Seed", "Afelia-style, red wine, crushed coriander, roast potato.", "26", []),
             ("Beef Short Rib, Commandaria", "Braised four hours in Commandaria wine, celeriac, bitter leaves.", "34", []),
         ]),
        ("seafood", "From the Sea", "clams",
         "Landed at Zygi and Latchi. What is listed is what came in.", [
             ("Clams Avgolemono", "Local clams, egg-lemon broth, wild fennel, grilled sourdough.", "19", []),
             ("Whole Sea Bream, Charcoal", "Grilled on the bone, oregano, lemon, oil. Priced by weight.", "9 / 100g", []),
             ("Grilled Prawns, Garlic & Ouzo", "Head-on prawns, ouzo, parsley, plenty of bread.", "24", []),
             ("Octopus & Fava", "Slow-cooked octopus, yellow split pea purée, caper leaves, onion.", "22", []),
         ]),
        ("vegetarian", "Vegetarian", "grain_bowl",
         "Not an afterthought — these run all year.", [
             ("Louvi & Chard", "Black-eyed beans, chard, lemon, olive oil. The way it is made at home.", "16", ["v", "vg"]),
             ("Aubergine, Burnt Honey & Walnut", "Charred whole, split, dressed warm.", "18", ["v"]),
             ("Warm Grain & Herb Bowl", "Cracked wheat, whatever herbs are good, toasted seeds, yoghurt.", "17", ["v"]),
             ("Stuffed Vine Leaves", "Rice, mint, dill, lemon; rolled each morning by Androulla.", "14", ["v", "vg"]),
         ]),
        ("desserts", "Desserts", "fruit",
         "Short, sweet, and never too sweet.", [
             ("Anari, Honey & Orange", "Fresh anari cheese, thyme honey, orange in syrup.", "9", ["v"]),
             ("Loukoumades", "Fried to order, honey, cinnamon, crushed almond. Ten minutes.", "10", ["v"]),
             ("Fruit of the Week", "Whatever is at its best, plated simply. Ask your server.", "8", ["v", "vg"]),
             ("Mahalepi & Rosewater", "Set milk pudding, rosewater syrup, pistachio.", "9", ["v"]),
         ]),
        ("drinks", "Drinks", "coffee",
         "A Cypriot-leaning list. Every wine below is available by the glass.", [
             ("Xynisteri, Vasa Vineyards", "Dry white, citrus and stone. Glass 7 / Bottle 32", "7 / 32", []),
             ("Maratheftiko, Tsiakkas", "Indigenous red, dark fruit, soft tannin. Glass 9 / Bottle 42", "9 / 42", []),
             ("Commandaria, Aged 8 Years", "Dessert wine, served in 50ml. The oldest named wine in the world.", "8", []),
             ("Cyprus Coffee", "Ground to order. Sketo, metrio or glykys.", "3.5", ["v", "vg"]),
             ("Zivania, House Pour", "Traditional grape spirit. On the house after dinner, if you ask.", "5", []),
         ]),
    ]

    nav_chips = " ".join(
        f'<li><a class="chip" href="#{sid}">{title}</a></li>'
        for sid, title, _, _, _ in sections)

    blocks = []
    for sid, title, imgkey, blurb, items in sections:
        rows = []
        for name, desc, price, tags in items:
            tag_html = ""
            if tags:
                labels = {"v": ("Vegetarian", "V"), "vg": ("Vegan", "VG")}
                spans = " ".join(
                    f'<span class="tag" title="{labels[t][0]}">'
                    f'<span aria-hidden="true">{labels[t][1]}</span>'
                    f'<span class="sr-only">{labels[t][0]}</span></span>'
                    for t in tags)
                tag_html = f'<span class="mrow__tags">{spans}</span>'
            rows.append(f'''          <li class="mrow">
            <div class="mrow__head">
              <h3 class="mrow__name">{name}{tag_html}</h3>
              <span class="mrow__dots" aria-hidden="true"></span>
              <span class="mrow__price">&euro;{price}</span>
            </div>
            <p class="mrow__desc">{desc}</p>
          </li>''')
        rows_html = "\n".join(rows)

        blocks.append(f'''<section class="menu-block" id="{sid}">
  <div class="container menu-block__grid">
    <figure class="menu-block__media reveal">
      {picture(imgkey, 800, 1000, sizes="(min-width:1000px) 34vw, 90vw")}
    </figure>
    <div class="menu-block__body reveal reveal--d1">
      <h2 class="menu-block__title">{title}</h2>
      <p class="menu-block__blurb">{blurb}</p>
      <ul class="mlist" role="list">
{rows_html}
      </ul>
    </div>
  </div>
</section>''')

    body = page_hero(
        "Menu",
        "What we are cooking.",
        "The menu changes with the market, so treat this as a strong "
        "indication rather than a promise. Printed fresh each morning.",
        picture("spread", 1600, 900, sizes="100vw", lazy=False, fetch="high")
    ) + f'''
<nav class="menu-nav" aria-label="Menu sections">
  <div class="container">
    <ul class="chip-row" role="list">{nav_chips}</ul>
  </div>
</nav>

<div class="menu-page">
{''.join(blocks)}
</div>

<section class="section">
  <div class="container notes reveal">
    <h2 class="notes__title">Before you order</h2>
    <ul class="notes__list" role="list">
      <li><strong>Allergies.</strong> Tell us when you book and again when you sit down. Most dishes can be adapted; we will say plainly when they cannot.</li>
      <li><strong>Prices</strong> are in euro and include VAT. There is no cover charge and no automatic service charge.</li>
      <li><strong>V / VG</strong> mark vegetarian and vegan dishes. Several others can be made vegan — ask.</li>
      <li><strong>Fish</strong> is priced by weight and depends entirely on the morning's landing.</li>
    </ul>
    <a class="btn btn--primary" href="reservations.html">Reserve a table</a>
  </div>
</section>
'''

    return (head(
        f"Menu — {BRAND} | Mediterranean Restaurant, Limassol",
        "The seasonal menu at Elaia, Limassol: meze and starters, charcoal "
        "mains, daily seafood, vegetarian dishes, desserts and a Cypriot "
        "wine list. Prices in euro, VAT included.",
        "menu.html")
        + header("menu.html") + body + footer())


# ===================================================================
# ABOUT
# ===================================================================
def build_about():
    values = [
        ("Eleven growers", "Everything green comes from within an hour of the door. We pay their price, not ours.",
         "chef_prep"),
        ("Three boats", "Zygi and Latchi. If the sea is rough there is no fish that night, and we say so.",
         "chef_knife"),
        ("One mill", "The Chrysanthou family have pressed our oil since the first year. It is on every table.",
         "olive_oil"),
    ]
    v_html = "\n".join(f'''      <article class="value reveal{f' reveal--d{i}' if i else ''}">
        <div class="value__media">
          {picture(k, 640, 480, sizes="(min-width:800px) 30vw, 90vw")}
        </div>
        <h3>{t}</h3>
        <p>{d}</p>
      </article>''' for i, (t, d, k) in enumerate(values))

    body = page_hero(
        "About",
        "A carob warehouse,<br><em>and a stubborn family.</em>",
        "Elaia has been run by the same family since 2011. The menu has "
        "changed a thousand times. The reason for it has not.",
        picture("room_wide", 1600, 900, sizes="100vw", lazy=False, fetch="high")
    ) + f'''
<section class="section">
  <div class="container prose reveal">
    <p class="lede">
      In 2011 my mother sold a flat in Nicosia and bought a derelict carob
      warehouse two streets from the Limassol seafront. Everyone told her
      it was a bad idea. The roof leaked, the neighbourhood was quiet, and
      she had never run a restaurant.
    </p>
    <p>
      She had, however, fed eleven people every Sunday for thirty years,
      and she had an opinion about tomatoes that could not be argued with.
      Elaia opened that November with nine tables, four dishes, and no
      printed menu — she simply told you what there was.
    </p>
    <p>
      Fifteen years on we have fourteen tables and a printed menu, mostly
      because guests kept asking for one. Everything else is unchanged.
      The menu is still short. It is still decided in the morning, after
      the deliveries, not the week before. And it is still perfectly
      possible that we will run out of the thing you came for — which we
      consider a feature, though we understand if you do not.
    </p>
  </div>
</section>

<section class="section split split--reverse">
  <div class="container split__grid">
    <figure class="split__media reveal">
      {picture("chef_portrait", 900, 1100, sizes="(min-width:900px) 45vw, 90vw")}
      <figcaption class="split__caption">Andreas Christofi, head chef since 2016</figcaption>
    </figure>
    <div class="split__body reveal reveal--d1">
      <p class="eyebrow">The kitchen</p>
      <h2>Andreas cooks it<br><em>the way his grandmother did.</em></h2>
      <p>
        Andreas trained in Athens and London, came home in 2016, and spent
        his first month here unlearning most of it. He will tell you the
        hardest part of this job is leaving things alone.
      </p>
      <p>
        There are no foams, no smoke, and no tweezers in this kitchen. A
        lamb shoulder goes in at nine in the morning and comes out at six.
        A fish is grilled whole over charcoal, dressed with oil and lemon,
        and sent out. The skill is in the buying and the timing, and it is
        invisible on the plate — which is how it should be.
      </p>
      <blockquote class="pull">
        <p>"If you can taste what I did to it, I did too much."</p>
        <footer>— Andreas Christofi</footer>
      </blockquote>
    </div>
  </div>
</section>

<section class="section section--tint">
  <div class="container">
    <header class="section__head reveal">
      <p class="eyebrow">Sourcing</p>
      <h2>Where it comes from.</h2>
      <p class="section__lede">
        We are not certified anything. We simply know the people who grow
        and catch our food, and we have been buying from most of them for
        over a decade.
      </p>
    </header>
    <div class="value-grid">
{v_html}
    </div>
  </div>
</section>

<section class="section split">
  <div class="container split__grid">
    <figure class="split__media reveal">
      {picture("kitchen_fire", 900, 1100, sizes="(min-width:900px) 45vw, 90vw")}
    </figure>
    <div class="split__body reveal reveal--d1">
      <p class="eyebrow">What makes us different</p>
      <h2>We do not turn tables.</h2>
      <p>
        Most restaurants of our size seat a table twice an evening. It is
        better business and we understand why they do it. We decided early
        that we would rather serve half as many people properly, and we
        have priced the menu so that this works.
      </p>
      <p>
        Practically, it means the table you book is yours until we close.
        Nobody will bring the bill you did not ask for. If you want to sit
        with the last of the wine for another hour, that is the whole
        point.
      </p>
      <a class="text-link" href="reservations.html">Book a table →</a>
    </div>
  </div>
</section>

<section class="cta-band">
  <div class="container cta-band__inner reveal">
    <h2>Come and eat.</h2>
    <p>Tuesday to Sunday. We will keep a table as long as you want it.</p>
    <div class="cta-band__actions">
      <a class="btn btn--light" href="reservations.html">Reserve a table</a>
      <a class="btn btn--outline-light" href="menu.html">See the menu</a>
    </div>
  </div>
</section>
'''
    return (head(
        f"About — {BRAND} | Our Story, Kitchen &amp; Sourcing",
        "The story behind Elaia in Limassol: a family restaurant since 2011, "
        "head chef Andreas Christofi, and the eleven growers, three boats and "
        "one olive mill the kitchen depends on.",
        "about.html")
        + header("about.html") + body + footer())


# ===================================================================
# GALLERY
# ===================================================================
def build_gallery():
    shots = [
        ("room_wide", "wide"), ("meze", ""), ("chef_plating", "tall"),
        ("terrace", ""), ("clams", ""), ("bar", "wide"),
        ("chef_sauce", ""), ("evening", "tall"), ("platter", ""),
        ("detail_table", ""), ("prawns", ""), ("guest_glass", ""),
        ("saffron", ""), ("chef_knife", "wide"), ("tart", ""),
        ("dining_hands", ""),
    ]
    items = []
    for i, (key, mod) in enumerate(shots):
        cls = f"gitem gitem--{mod}" if mod else "gitem"
        w, h = (1000, 700) if mod == "wide" else (700, 1000) if mod == "tall" else (800, 800)
        full = src(key, 1600, 1600, q=80)
        items.append(f'''      <li class="{cls} reveal">
        <button class="gitem__btn" type="button"
                data-full="{full}"
                aria-haspopup="dialog">
          {picture(key, w, h, sizes="(min-width:1000px) 33vw, (min-width:640px) 50vw, 100vw")}
          <span class="gitem__zoom" aria-hidden="true">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round">
              <circle cx="11" cy="11" r="6.5"/><path d="M15.8 15.8 20 20M11 8.6v4.8M8.6 11h4.8"/>
            </svg>
          </span>
          <span class="sr-only">View larger</span>
        </button>
      </li>''')
    items_html = "\n".join(items)

    body = page_hero(
        "Gallery",
        "The room, the kitchen,<br><em>the plates.</em>",
        "Photographs taken during ordinary service — nothing styled, "
        "nothing staged for the camera.",
        picture("evening", 1600, 900, sizes="100vw", lazy=False, fetch="high"),
        compact=True
    ) + f'''
<section class="section">
  <div class="container">
    <ul class="gallery" role="list">
{items_html}
    </ul>
    <p class="gallery__note">
      Select any photograph to view it larger. Press <kbd>Esc</kbd> to close.
    </p>
  </div>
</section>

<!-- Lightbox. Hidden until JS opens it; if JS fails the thumbnails simply
     stay as thumbnails and nothing breaks. -->
<div class="lightbox" id="lightbox" role="dialog" aria-modal="true"
     aria-label="Enlarged photograph" hidden>
  <button class="lightbox__close" id="lightboxClose" type="button" aria-label="Close">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true">
      <path d="M6 6l12 12M18 6 6 18"/>
    </svg>
  </button>
  <figure class="lightbox__figure">
    <img id="lightboxImg" src="" alt="">
  </figure>
</div>

<section class="cta-band">
  <div class="container cta-band__inner reveal">
    <h2>See it in person.</h2>
    <p>Photographs only get you so far.</p>
    <div class="cta-band__actions">
      <a class="btn btn--light" href="reservations.html">Reserve a table</a>
    </div>
  </div>
</section>
'''
    return (head(
        f"Gallery — {BRAND} | The Dining Room, Kitchen &amp; Dishes",
        "Photographs of Elaia in Limassol: the converted carob-warehouse "
        "dining room, the terrace, the open kitchen and the plates that "
        "leave it.",
        "gallery.html")
        + header("gallery.html") + body + footer())


# ===================================================================
# RESERVATIONS
# ===================================================================
def build_reservations():
    times = ["12:30", "13:00", "13:30", "14:00",
             "18:00", "18:30", "19:00", "19:30",
             "20:00", "20:30", "21:00", "21:30"]
    time_opts = "\n".join(
        f'              <option value="{t}">{t}</option>' for t in times)
    guest_opts = "\n".join(
        f'              <option value="{n}">{n} {"guest" if n == 1 else "guests"}</option>'
        for n in range(1, 9))

    hours_rows = "\n".join(
        f'          <div class="hours__row"><dt>{d}</dt><dd>{t}</dd></div>'
        for d, t in HOURS)

    body = page_hero(
        "Reservations",
        "Book a table.",
        "Tuesday to Sunday. Tables are yours for the whole evening — we do "
        "not seat them twice.",
        picture("detail_table", 1600, 900, sizes="100vw", lazy=False, fetch="high"),
        compact=True
    ) + f'''
<section class="section">
  <div class="container res__grid">

    <div class="res__form-wrap reveal">
      <h2 class="res__h">Request a reservation</h2>
      <p class="res__intro">
        We reply by email within a few hours during opening times. For same-day
        bookings or parties over eight, please call us on
        <a href="tel:{PHONE_LINK}">{PHONE_DISPLAY}</a>.
      </p>

      <!--
        PROTOTYPE NOTE
        ==============
        This form does NOT submit anywhere. Validation and the success
        message are client-side only — no reservation is actually made or
        stored, and js/script.js says so in the console on submit.

        To make it real, pick one:
          a) Add action="https://…" method="post" pointing at a form service
             (Formspree / Basin / Netlify Forms), and delete the simulated
             success branch in script.js.
          b) POST to a booking provider's API (OpenTable, ResDiary, Quandoo)
             from a small server-side endpoint — never from the browser,
             since that would expose the API key.
        Until then this must not be presented to guests as a live booking.
      -->
      <form class="form" id="resForm" novalidate>
        <div class="field-row">
          <div class="field">
            <label for="name">Full name <span class="req" aria-hidden="true">*</span></label>
            <input type="text" id="name" name="name" autocomplete="name" required
                   aria-describedby="nameErr">
            <p class="field__err" id="nameErr" role="alert"></p>
          </div>
          <div class="field">
            <label for="phone">Phone <span class="req" aria-hidden="true">*</span></label>
            <input type="tel" id="phone" name="phone" autocomplete="tel" required
                   aria-describedby="phoneErr" placeholder="+357 …">
            <p class="field__err" id="phoneErr" role="alert"></p>
          </div>
        </div>

        <div class="field">
          <label for="email">Email <span class="req" aria-hidden="true">*</span></label>
          <input type="email" id="email" name="email" autocomplete="email" required
                 aria-describedby="emailErr">
          <p class="field__err" id="emailErr" role="alert"></p>
        </div>

        <div class="field-row field-row--3">
          <div class="field">
            <label for="date">Date <span class="req" aria-hidden="true">*</span></label>
            <input type="date" id="date" name="date" required aria-describedby="dateErr">
            <p class="field__err" id="dateErr" role="alert"></p>
          </div>
          <div class="field">
            <label for="time">Time <span class="req" aria-hidden="true">*</span></label>
            <select id="time" name="time" required aria-describedby="timeErr">
              <option value="">Select…</option>
{time_opts}
            </select>
            <p class="field__err" id="timeErr" role="alert"></p>
          </div>
          <div class="field">
            <label for="guests">Guests <span class="req" aria-hidden="true">*</span></label>
            <select id="guests" name="guests" required aria-describedby="guestsErr">
              <option value="">Select…</option>
{guest_opts}
            </select>
            <p class="field__err" id="guestsErr" role="alert"></p>
          </div>
        </div>

        <div class="field">
          <label for="notes">Special requests <span class="opt">(optional)</span></label>
          <textarea id="notes" name="notes" rows="4"
                    placeholder="Allergies, a birthday, a table away from the door…"></textarea>
          <p class="field__hint">
            Please list any allergies here. We will confirm what we can adapt.
          </p>
        </div>

        <button class="btn btn--primary btn--block" type="submit">Request reservation</button>

        <p class="form__status" id="formStatus" role="status" aria-live="polite"></p>
      </form>
    </div>

    <aside class="res__side">
      <figure class="res__media reveal">
        {picture("bar", 800, 600, sizes="(min-width:1000px) 32vw, 90vw")}
      </figure>

      <div class="card reveal reveal--d1">
        <h2 class="card__h">Good to know</h2>
        <ul class="ticks" role="list">
          <li>Your table is held for the whole evening.</li>
          <li>We hold tables 20 minutes past the booked time.</li>
          <li>Parties of 9 or more: please call.</li>
          <li>The terrace cannot be reserved — it is first come.</li>
          <li>Children are welcome; we have three high chairs.</li>
        </ul>
      </div>

      <div class="card reveal reveal--d2">
        <h2 class="card__h">Hours</h2>
        <dl class="hours">
{hours_rows}
        </dl>
      </div>

      <div class="card reveal reveal--d2">
        <h2 class="card__h">Find us</h2>
        <address class="card__address">
          {ADDRESS_1}<br>{ADDRESS_2}<br><br>
          <a href="tel:{PHONE_LINK}">{PHONE_DISPLAY}</a><br>
          <a href="mailto:{EMAIL}">{EMAIL}</a>
        </address>
      </div>
    </aside>

  </div>
</section>
'''
    return (head(
        f"Reservations — {BRAND} | Book a Table in Limassol",
        "Reserve a table at Elaia, Limassol. Open Tuesday to Sunday; tables "
        "are held for the whole evening. Book online or call "
        f"{PHONE_DISPLAY}.",
        "reservations.html")
        + header("reservations.html") + body + footer())


# ===================================================================
# CONTACT
# ===================================================================
def build_contact():
    hours_rows = "\n".join(
        f'            <div class="hours__row"><dt>{d}</dt><dd>{t}</dd></div>'
        for d, t in HOURS)

    body = page_hero(
        "Contact",
        "Get in touch.",
        "For reservations use the booking form — it reaches us fastest. "
        "For anything else, here is everything you need.",
        picture("hero_alt", 1600, 900, sizes="100vw", lazy=False, fetch="high"),
        compact=True
    ) + f'''
<section class="section">
  <div class="container contact__grid">

    <div class="contact__col reveal">
      <h2 class="contact__h">Restaurant</h2>
      <address class="contact__address">
        {ADDRESS_1}<br>{ADDRESS_2}
      </address>
      <p class="contact__lines">
        <a href="tel:{PHONE_LINK}">{PHONE_DISPLAY}</a><br>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
      </p>
      <p class="contact__note">
        The phone is answered from 10:00 on days we are open. Outside those
        hours email is quicker.
      </p>
      <a class="btn btn--primary btn--sm" href="reservations.html">Book a table</a>
    </div>

    <div class="contact__col reveal reveal--d1">
      <h2 class="contact__h">Opening hours</h2>
      <dl class="hours">
{hours_rows}
      </dl>
      <p class="contact__note">
        Closed Mondays, and for two weeks each January. Public holidays
        vary — call ahead.
      </p>
    </div>

    <div class="contact__col reveal reveal--d2">
      <h2 class="contact__h">Getting here</h2>
      <ul class="plain" role="list">
        <li><strong>Walking</strong> — 6 minutes from the Old Port, along the seafront then two streets inland.</li>
        <li><strong>Parking</strong> — free municipal car park on Odos Ippokratous, 80m away. Street parking is metered until 19:00.</li>
        <li><strong>Bus</strong> — routes 30 and 101 stop at Neapolis Square, a 4-minute walk.</li>
        <li><strong>Access</strong> — step-free entrance from the side door on the north side; accessible WC. Please mention it when booking so we can seat you well.</li>
      </ul>
    </div>

  </div>
</section>

<section class="section section--tint">
  <div class="container">
    <header class="section__head reveal">
      <p class="eyebrow">Location</p>
      <h2>Two streets from the sea.</h2>
    </header>

    <!--
      PROTOTYPE NOTE — replace with a real map before launch.
      Swap the figure below for a Google Maps embed:
        <iframe src="https://www.google.com/maps/embed?pb=…"
                title="Map showing Elaia, Limassol"
                loading="lazy" allowfullscreen
                referrerpolicy="no-referrer-when-downgrade"></iframe>
      Keep the title attribute — an unlabelled iframe is a screen-reader dead end.
    -->
    <figure class="mapfig reveal">
      {picture("terrace", 1400, 700, sizes="100vw")}
      <figcaption class="mapfig__cap">
        <strong>{BRAND}</strong>
        <span>{ADDRESS_1}, {ADDRESS_2}</span>
        <a class="text-link" href="https://www.google.com/maps/search/?api=1&amp;query=Limassol+Cyprus"
           target="_blank" rel="noopener">Open in Google Maps →</a>
      </figcaption>
    </figure>
  </div>
</section>

<section class="section">
  <div class="container faq reveal">
    <h2 class="faq__h">Common questions</h2>
    <div class="faq__list">
      <details class="faq__item">
        <summary>Do you cater for allergies?</summary>
        <p>Yes, and we would rather know twice than not at all. Tell us when you book and again when you sit down. Most dishes can be adapted; we will say plainly when one cannot.</p>
      </details>
      <details class="faq__item">
        <summary>Can we book the whole restaurant?</summary>
        <p>Yes — the room seats 42 comfortably. Email us with your date and we will send options. We ask for four weeks' notice where possible.</p>
      </details>
      <details class="faq__item">
        <summary>Is there a dress code?</summary>
        <p>No. Come as you are. Plenty of guests arrive from the beach.</p>
      </details>
      <details class="faq__item">
        <summary>Do you have vegan options?</summary>
        <p>Several dishes are vegan as written and are marked VG on the menu. Others can be made vegan on request — just ask when ordering.</p>
      </details>
      <details class="faq__item">
        <summary>Do you take walk-ins?</summary>
        <p>Always, if we have room. The terrace is kept for walk-ins and cannot be reserved. Weekend evenings are usually full by 19:00.</p>
      </details>
    </div>
  </div>
</section>
'''
    return (head(
        f"Contact — {BRAND} | Address, Hours &amp; Directions, Limassol",
        "Contact Elaia in Limassol, Cyprus. Address, phone, email, opening "
        "hours, parking and directions, plus answers to common questions "
        "about allergies, private hire and walk-ins.",
        "contact.html")
        + header("contact.html") + body + footer())


# ===================================================================
if __name__ == "__main__":
    print("Building Elaia…")
    write("index.html", build_home())
    write("menu.html", build_menu())
    write("about.html", build_about())
    write("gallery.html", build_gallery())
    write("reservations.html", build_reservations())
    write("contact.html", build_contact())
    print("Done.")

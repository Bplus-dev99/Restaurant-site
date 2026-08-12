"""
ELAIA — IMAGE MANIFEST
======================
Single source of truth for every photograph on the site.

All files are free-licence Unsplash photos served from images.unsplash.com.
Sizing and cropping happen via URL parameters, so no local processing is
needed during the prototype phase:

    ?auto=format  -> serves WebP/AVIF where the browser supports it
    &fit=crop     -> crops to the box instead of squashing
    &w= &h=       -> the exact ratio the layout slot expects
    &q=72         -> quality; 70-80 is the sweet spot for photography

TO REPLACE WITH THE CLIENT'S OWN PHOTOGRAPHY
--------------------------------------------
Drop their files into images/<category>/ and change the `url` value below
to a relative path, e.g. "images/food/grilled-octopus.webp". Nothing else
in the codebase needs to change — every page pulls from this dict.

Keep the `alt` text accurate to whatever the new photo actually shows.
Alt text describes the image; it is not a place for keywords.
"""

U = "https://images.unsplash.com/"


def img(pid, alt):
    return {"url": U + pid, "alt": alt}


IMAGES = {
    # ---- hero / atmosphere -------------------------------------
    "hero_home":    img("photo-1525610553991-2bede1a236e2",
                        "Guests sharing plates around a long table in the Elaia dining room"),
    "hero_alt":     img("photo-1572715376701-98568319fd0b",
                        "A finished plate being presented at the pass"),
    "atmosphere":   img("photo-1481833761820-0509d3217039",
                        "A guest seated by the window in the late afternoon light"),
    "terrace":      img("photo-1508424757105-b6d5ad9329d0",
                        "Diners gathered on the terrace at Elaia"),
    "room_wide":    img("photo-1521017432531-fbd92d768814",
                        "The main dining room seen from the entrance"),
    "bar":          img("photo-1453614512568-c4024d13c247",
                        "The bar counter with pendant lights above it"),
    "evening":      img("photo-1542181961-9590d0c79dab",
                        "Guests dining together in the evening"),
    "detail_table": img("photo-1511081692775-05d0f180a065",
                        "A table laid with glassware and linen before service"),
    "guest_glass":  img("photo-1507914464562-6ff4ac29692f",
                        "A guest raising a glass at the table"),

    # ---- kitchen / people --------------------------------------
    "chef_portrait": img("photo-1577219492769-b63a779fac28",
                         "Head chef Andreas Christofi finishing a dish in the kitchen"),
    "chef_plating":  img("photo-1577106263724-2c8e03bfe9cf",
                         "A chef plating a course on the pass"),
    "chef_knife":    img("photo-1566554273541-37a9ca77b91f",
                         "A cook breaking down vegetables at the prep bench"),
    "chef_sauce":    img("photo-1663530761401-15eefb544889",
                         "A chef spooning sauce over a finished plate"),
    "chef_prep":     img("photo-1595257841889-eca2678454e2",
                         "Kitchen prep: slicing vegetables before service"),
    "kitchen_fire":  img("photo-1541614101331-1a5a3a194e92",
                         "Cooking over open flame in the Elaia kitchen"),

    # ---- food: menu & features ---------------------------------
    "meze":        img("photo-1653611540493-b3a896319fbf",
                       "A spread of meze bowls on a bare wooden table"),
    "greens":      img("photo-1523986371872-9d3ba2e2a389",
                       "Dressed seasonal greens in a blue ceramic bowl"),
    "vegetables":  img("photo-1511690656952-34342bb7c2f2",
                       "Roasted vegetables served in a dark ceramic bowl"),
    "spread":      img("photo-1748540459503-19efc015143b",
                       "A table of shared plates ready to be served"),
    "grain_bowl":  img("photo-1680405531955-8b4981bb1b0c",
                       "A warm grain and herb dish in a white bowl"),
    "olive_oil":   img("photo-1474979266404-7eaacbcd87c5",
                       "A glass cruet of single-estate olive oil"),
    "clams":       img("photo-1672636401225-ec3d4025a4af",
                       "Clams served in broth with a glass of white wine"),
    "platter":     img("photo-1554998171-89445e31c52b",
                       "A sharing platter plated for the table"),
    "salad":       img("photo-1542814880-7e62cf14b7c8",
                       "A seasonal salad of tomatoes, herbs and leaves"),
    "prawns":      img("photo-1672636401816-5baecca0d8d4",
                       "Grilled prawns with avocado and leaves"),
    "tart":        img("photo-1608480695771-c4bb16a829d1",
                       "A savoury tart served on a blue and white plate"),
    "roast":       img("photo-1467003909585-2f8a72700288",
                       "Slow-roasted lamb resting before carving"),
    "saffron":     img("photo-1591120583691-49d2741e55da",
                       "A saffron-hued dish in a white ceramic bowl"),
    "fruit":       img("photo-1557837201-38eaf28b3031",
                       "A tray of fresh summer fruit for dessert"),
    "brunch":      img("photo-1485963631004-f2f00b1d6606",
                       "A flat lay of small plates and preserves"),
    "dining_hands": img("photo-1621494268492-d01b98eba7e4",
                        "A guest eating a plated course at the table"),
    "coffee":      img("photo-1534234757579-8ad69d218ad4",
                       "Cyprus coffee served in a small white cup"),
}


def src(key, w, h, q=72):
    """Build a sized URL for one image."""
    i = IMAGES[key]
    u = i["url"]
    if u.startswith("http"):
        return f"{u}?auto=format&fit=crop&w={w}&h={h}&q={q}"
    return u  # local path — client's own photo


def picture(key, w, h, *, cls="", sizes="100vw", lazy=True, fetch=None, extra=""):
    """
    Render a responsive <img>.

    Always emits width/height so the browser reserves the space before the
    file arrives — this is what prevents layout shift, and it is the single
    most-missed detail when people add photography to a finished layout.
    """
    i = IMAGES[key]
    s1 = src(key, w, h)
    s2 = src(key, w * 2, h * 2)
    loading = 'loading="lazy"' if lazy else ""
    prio = f'fetchpriority="{fetch}"' if fetch else ""
    klass = f'class="{cls}" ' if cls else ""
    return (
        f'<img {klass}src="{s1}"\n'
        f'         srcset="{s1} {w}w, {s2} {w*2}w"\n'
        f'         sizes="{sizes}"\n'
        f'         alt="{i["alt"]}"\n'
        f'         width="{w}" height="{h}"\n'
        f'         {loading} {prio} decoding="async" {extra}>'
    )

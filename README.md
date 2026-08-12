# Elaia — Restaurant Website

A six-page marketing and reservations site for a fictional modern
Mediterranean restaurant in Limassol, Cyprus. Built as a portfolio piece
demonstrating a complete small-business website rather than a single
landing page.

**Stack:** semantic HTML5, CSS (custom properties, Grid, Flexbox), vanilla
JavaScript. No framework, no runtime dependencies.

---

## Pages

| URL | Purpose |
|---|---|
| `index.html` | Hero, introduction, three featured dishes, room, testimonials, hours & location, reservation CTA |
| `menu.html` | Full menu — 26 items across six categories, with a sticky category jump-bar |
| `about.html` | Restaurant story, head chef, sourcing, and what makes the business different |
| `gallery.html` | 16-image responsive masonry grid with a keyboard-accessible lightbox |
| `reservations.html` | Booking request form with client-side validation, plus policies, hours and address |
| `contact.html` | Address, hours, directions, parking, access, location panel, FAQ |

---

## Project structure

```
elaia/
├── index.html  menu.html  about.html
├── gallery.html  reservations.html  contact.html
│
├── css/style.css        16 numbered sections; tokens at the top
├── js/script.js          7 numbered modules; one file, all pages
│
├── _images.py            image manifest — every photo in one dict
├── _layout.py            shared <head>, nav and footer
├── build.py              generates the six HTML files
├── check.py              automated quality audit
└── README.md
```

### About the build step

The six HTML files are **plain static HTML** — serving the site needs
nothing but a web server.

`build.py` exists because with vanilla HTML there is no include mechanism,
and a six-page site means six copies of the navigation and footer. Editing
a nav link by hand in six places is how sites drift out of sync. The
generator keeps the shared chrome in `_layout.py` and writes it into every
page, so the markup cannot diverge.

```bash
python3 build.py     # regenerate the six pages
python3 check.py     # run the audit
```

If you would rather maintain the HTML directly, delete the three `_*.py`
files and edit the pages — they are readable, conventional HTML with no
build artefacts in them.

---

## Images

Every photograph is declared once in `_images.py`, keyed by slot, with its
alt text alongside. Nothing in the pages hardcodes a URL.

Prototype images are free-licence Unsplash files sized via URL parameters
(`?auto=format&fit=crop&w=…&h=…&q=72`), which serves WebP/AVIF where the
browser supports it.

**Replacing them with the client's photography:** drop files into
`images/<category>/` and change the `url` value in `_images.py` to a
relative path. Re-run `build.py`. Nothing else changes.

Handling, applied consistently:

- Fixed `aspect-ratio` box + `object-fit: cover` on every slot, so whatever
  the client uploads crops to the same proportions and the grids stay even
- Explicit `width`/`height` on every `<img>` — this reserves the space
  before the file arrives and is what prevents layout shift
- `srcset` + `sizes` so the browser downloads the smallest file that fits
- One `fetchpriority="high"` image per page (the hero, above the fold);
  the other 34 are `loading="lazy"`
- Alt text describes what is in the frame. Decorative-only images would
  take `alt=""`; there are none here — every photo carries meaning

---

## Features

**Navigation.** Sticky header, identical across all six pages. Current page
marked with `aria-current="page"` *and* an underline, so the state is not
communicated by colour alone. Mobile menu drops below the header rather
than covering the screen; closes on link click, Escape, outside click, or
resize past the desktop breakpoint.

**Menu page.** Sticky category chip-bar. Photo side alternates on
alternating blocks so the page does not read as one repeated component.
Dotted price leaders. V/VG markers carry visible text and a screen-reader
label.

**Gallery.** CSS Grid with `wide` and `tall` spans for visual rhythm.
Lightbox supports Escape to close, arrow keys to move between photos,
returns focus to the thumbnail that opened it, and traps Tab inside the
dialog. If JS fails the thumbnails simply stay thumbnails.

**Forms.** Validation on blur, then live-correcting only after a field has
already errored — validating every keystroke tells someone their email is
wrong while they are still typing it. Date field rejects past dates and
Mondays (the restaurant is closed). Errors are announced via `role="alert"`
and prefixed with a warning glyph, so red is never the only signal.

**Motion.** Scroll reveals via `IntersectionObserver`, unobserved after
firing. The one scroll listener (sticky header) is throttled with
`requestAnimationFrame` and marked `passive`. All animation is
`transform`/`opacity` only.

---

## Responsive design

Mobile-first: base CSS targets small screens, every media query is
`min-width`. Breakpoints are placed where the content needs them rather
than at device sizes — 560px (form rows), 640px (gallery 2-col), 700px
(dish grid), 800/860/900px (split layouts), 940px (desktop nav), 1000px
(gallery 3-col, menu two-column).

Layouts change structure rather than shrinking: the menu goes from stacked
to alternating two-column, the gallery from one to three columns with
spans, the nav from a drop panel to an inline bar.

---

## Accessibility

- Skip link to `#main`; semantic landmarks throughout (`header`, `nav`,
  `main`, `section`, `footer`, `address`, `figure`)
- One `<h1>` per page, no skipped heading levels (verified by `check.py`)
- Every form control has a matching `<label for>` (verified by `check.py`)
- Visible focus ring on everything interactive — restyled, never removed
- `aria-expanded` / `aria-current` / `aria-invalid` / `role="alert"` /
  `aria-live` used where state changes
- Lightbox: `role="dialog"`, `aria-modal`, focus restored on close
- Text over photography sits on a gradient scrim so contrast holds even if
  a lighter image is swapped in
- `prefers-reduced-motion` honoured in both CSS and JS
- No information conveyed by colour alone

---

## SEO

- Unique title and 50+ character meta description per page
- Canonical URL and Open Graph / Twitter card tags on every page
- `Restaurant` JSON-LD on the homepage with address, phone, cuisine, price
  range and full opening hours — this is what allows search engines to show
  hours and location directly in results, which for a local restaurant is
  the highest-value SEO work available
- Meaningful file names matching the URL structure
- Descriptive alt text on all 40 images

---

## Quality check

`check.py` audits all six pages and fails loudly on: unbalanced or
mis-nested tags, missing/short titles and descriptions, missing canonical,
`<h1>` count, skipped heading levels, images missing `src`/`alt`/
`width`/`height`/loading strategy, more or fewer than one priority image,
missing skip link or `#main`, form controls without labels, broken internal
links, dangling anchors, `getElementById` calls with no matching element,
and unbalanced CSS braces.

```
$ python3 check.py
=== QUALITY CHECK ===
 ✓ structure, SEO, images, a11y, links, CSS/JS all clean
 ✓ 6 pages checked
```

---

## Running locally

No build tooling is required to view the site — but opening the files with
`file://` will break relative paths in some browsers, so serve them:

```bash
cd elaia
python3 -m http.server 8000
# http://localhost:8000
```

## Deploying

Static hosting; no build command, no server runtime.

**Vercel / Netlify** — connect the repository, framework preset **Other**,
leave the build command empty and set the output directory to the project
root. Every push deploys.

**Any other host** — upload the six HTML files plus `css/` and `js/`.

---

## Known limitations

These are deliberate scope boundaries for a portfolio build, not oversights:

1. **The reservation form does not submit anywhere.** Validation and the
   confirmation message are client-side only. The success message says so
   explicitly and directs the guest to phone instead — a form that silently
   discards bookings is worse than no form. `js/script.js` §6 documents the
   three ways to connect it.
2. **The location panel on `contact.html` is a photograph, not a live map.**
   Replace it with a Google Maps embed before launch; the markup comment
   shows where and includes the required `title` attribute.
3. **Images are hotlinked from Unsplash.** Fine for a prototype, not for a
   client site — it makes the restaurant dependent on a third party's CDN.
   Host locally as WebP once real photography exists.
4. **Content is fictional**, including the address, phone number, email and
   all testimonials.

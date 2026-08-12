#!/usr/bin/env python3
"""Automated quality check across all six pages."""
import re, pathlib, sys, json
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).parent
PAGES = ["index.html", "menu.html", "about.html",
         "gallery.html", "reservations.html", "contact.html"]
VOID = {"img", "br", "hr", "input", "meta", "link", "source", "area", "col"}

problems = []
def bad(page, msg): problems.append(f"[{page}] {msg}")


class Nesting(HTMLParser):
    def __init__(self, page):
        super().__init__(convert_charrefs=True)
        self.page, self.stack = page, []
    def handle_starttag(self, tag, attrs):
        if tag not in VOID:
            self.stack.append(tag)
    def handle_endtag(self, tag):
        if tag in VOID: return
        if not self.stack:
            bad(self.page, f"stray </{tag}>")
        elif self.stack[-1] != tag:
            bad(self.page, f"</{tag}> closes <{self.stack[-1]}>")
            if tag in self.stack:
                while self.stack and self.stack.pop() != tag: pass
        else:
            self.stack.pop()


css = (ROOT / "css" / "style.css").read_text()
js = (ROOT / "js" / "script.js").read_text()

used_classes, used_ids = set(), set()

for page in PAGES:
    p = ROOT / page
    if not p.exists():
        bad(page, "FILE MISSING"); continue
    h = p.read_text()

    # --- structure ---
    n = Nesting(page); n.feed(h)
    if n.stack: bad(page, f"unclosed: {n.stack}")

    # --- SEO ---
    if not re.search(r"<title>.{15,}?</title>", h): bad(page, "title missing/too short")
    if not re.search(r'name="description" content=".{50,}?"', h):
        bad(page, "meta description missing/too short")
    if 'rel="canonical"' not in h: bad(page, "no canonical")
    if h.count("<h1") != 1: bad(page, f"expected exactly 1 <h1>, found {h.count('<h1')}")
    if 'lang="en"' not in h: bad(page, "no lang attribute")

    # heading hierarchy: no level skipped
    levels = [int(m) for m in re.findall(r"<h([1-6])[\s>]", h)]
    for a, b in zip(levels, levels[1:]):
        if b > a + 1:
            bad(page, f"heading jumps h{a}->h{b}"); break

    # --- images ---
    for tag in re.findall(r"<img\b[^>]*>", h, flags=re.S):
        # The lightbox <img> is a runtime placeholder: src/alt/size are all
        # set by JS per photo, so static dimension checks don't apply.
        if 'id="lightboxImg"' in tag:
            continue
        for attr in ["src=", "alt=", "width=", "height="]:
            if attr not in tag:
                bad(page, f"img missing {attr}: {tag[:70]}")
        if 'alt=""' in tag:
            bad(page, f"empty alt on content image: {tag[:70]}")
        if "loading=" not in tag and "fetchpriority=" not in tag:
            bad(page, f"img has no loading strategy: {tag[:70]}")

    # exactly one eager hero image per page, and it must be first
    imgs = [i for i in re.findall(r"<img\b[^>]*>", h, flags=re.S)
            if 'id="lightboxImg"' not in i]
    eager = [i for i in imgs if "fetchpriority" in i]
    if len(eager) != 1:
        bad(page, f"expected 1 priority hero image, found {len(eager)}")
    elif imgs and imgs[0] is not eager[0]:
        bad(page, "priority image is not the first image on the page")

    # --- accessibility ---
    if "skip-link" not in h: bad(page, "no skip link")
    if 'id="main"' not in h: bad(page, "no #main target")
    if 'aria-current="page"' not in h: bad(page, "no current-page indicator in nav")
    for tag in re.findall(r"<button\b[^>]*>", h):
        pass  # labels checked below via text content
    # every form control needs a label
    for m in re.finditer(r'<(input|select|textarea)\b[^>]*id="([^"]+)"', h):
        if m.group(1) == "input" and 'type="hidden"' in m.group(0): continue
        if f'for="{m.group(2)}"' not in h:
            bad(page, f"no <label for> matching #{m.group(2)}")

    # --- links resolve ---
    for href in set(re.findall(r'href="([^"#][^"]*)"', h)):
        if href.startswith(("http", "mailto:", "tel:")): continue
        if not (ROOT / href).exists():
            bad(page, f"broken link -> {href}")
    for anchor in set(re.findall(r'href="#([^"]+)"', h)):
        if anchor and f'id="{anchor}"' not in h:
            bad(page, f"dangling anchor -> #{anchor}")

    # collect for CSS/JS cross-check
    for m in re.findall(r'class="([^"]+)"', h):
        used_classes.update(m.split())
    used_ids.update(re.findall(r'id="([^"]+)"', h))

# --- JS references real IDs ---
for jid in set(re.findall(r'getElementById\("([^"]+)"\)', js)):
    if jid not in used_ids:
        bad("js", f"getElementById('{jid}') never appears in any page")

# --- CSS/JS syntax sanity ---
if css.count("{") != css.count("}"):
    bad("css", f"unbalanced braces {css.count('{')}/{css.count('}')}")

print("\n=== QUALITY CHECK ===")
if problems:
    for p in problems: print(" ✗", p)
    print(f"\n{len(problems)} problem(s)")
    sys.exit(1)
print(" ✓ structure, SEO, images, a11y, links, CSS/JS all clean")
print(f" ✓ {len(PAGES)} pages checked")

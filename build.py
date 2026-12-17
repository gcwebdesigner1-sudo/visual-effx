"""Build the site.

1. Inline minified styles.css and script.js into index.html.
2. Render every page in pages.py to <slug>/index.html, reusing the homepage's
   quote section, footer and call dock so there's one source for each.
3. Rewrite sitemap.xml.

Edit styles.css, script.js, index.html or pages.py, then run:  python build.py
"""
import html as H
import json
import re
from datetime import date
from pathlib import Path

from PIL import Image

from pages import CITIES, PAGES, REVIEWS, SERVICES, SITE

root = Path(__file__).parent
TODAY = date.today().isoformat()


def min_css(css: str) -> str:
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};,>])\s*", r"\1", css)
    css = re.sub(r":\s+", ":", css)
    css = css.replace(";}", "}")
    return css.strip()


def min_js(js: str) -> str:
    return "\n".join(s for s in (l.strip() for l in js.splitlines()) if s and not s.startswith("//"))


css = min_css((root / "styles.css").read_text(encoding="utf-8"))
js = min_js((root / "script.js").read_text(encoding="utf-8"))

# ---------------------------------------------------------------- homepage
page = root / "index.html"
home = page.read_text(encoding="utf-8")
home, n1 = re.subn(r'<style id="site-css">.*?</style>|<link rel="stylesheet" href="styles\.css[^"]*">',
                   lambda m: f'<style id="site-css">{css}</style>', home, count=1, flags=re.S)
home, n2 = re.subn(r'<script id="site-js">.*?</script>|<script src="script\.js[^"]*" defer></script>',
                   lambda m: f'<script id="site-js">{js}</script>', home, count=1, flags=re.S)
assert n1 == 1 and n2 == 1, (n1, n2)
page.write_text(home, encoding="utf-8", newline="\n")


def grab(pattern):
    m = re.search(pattern, home, flags=re.S)
    assert m, pattern
    return re.sub(r'(src|href|srcset)="assets/', r'\1="/assets/', m.group(0))


QUOTE = grab(r'<section class="quote" id="quote">.*?</section>')
FOOTER = grab(r'<footer class="foot">.*?</footer>')
DOCK = grab(r'<div class="dock" id="dock">.*?</div>')
HEAD_ICONS = ('<link rel="icon" type="image/png" href="/assets/favicon.png">\n'
              '<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">\n'
              '<link rel="preload" href="/assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>')

BUSINESS = {
    "@type": ["LocalBusiness", "AutomotiveBusiness"],
    "@id": f"{SITE}/#business",
    "name": "Visual Effx",
    "url": f"{SITE}/",
    "telephone": "+1-208-569-3775",
    "image": f"{SITE}/assets/og.jpg",
    "priceRange": "$$",
    "address": {"@type": "PostalAddress", "streetAddress": "320 1st St", "addressLocality": "Idaho Falls",
                "addressRegion": "ID", "postalCode": "83401", "addressCountry": "US"},
}

PAGE_JS = """(function(){var d=document.getElementById('dock'),q=document.getElementById('quote'),t=false;
function u(){var h=innerHeight;d.classList.toggle('show',scrollY>h*0.5&&q.getBoundingClientRect().top>=h*0.8);t=false}
addEventListener('scroll',function(){if(!t){t=true;requestAnimationFrame(u)}},{passive:true});})();"""


def hero_image(name):
    """Make sure an 800px version exists; return (src800, srcset, w, h)."""
    full = root / "assets" / f"{name}.webp"
    small = root / "assets" / f"{name}-800.webp"
    im = Image.open(full)
    w, h = im.size
    if not small.exists():
        im.load()
        r = im.resize((800, round(h * 800 / w)), Image.LANCZOS) if w > 800 else im
        r.save(small, "WEBP", quality=70, method=6)
    srcset = f"/assets/{name}-800.webp 800w, /assets/{name}.webp {w}w" if w > 800 else f"/assets/{name}-800.webp 800w"
    return f"/assets/{name}-800.webp", srcset, w, h


def esc(s):
    return H.escape(s, quote=True)


def faq_text(a):
    return re.sub(r"<[^>]+>", "", a)


def render(p, idx):
    url = f"{SITE}/{p['slug']}/"
    src, srcset, w, h = hero_image(p["image"])
    is_city = p["kind"] == "city"
    crumb_mid = ("Areas we serve", f"{SITE}/#shop") if is_city else ("Services", f"{SITE}/#services")

    # structured data
    service = {
        "@type": "Service",
        "name": p.get("service_name") or f"Window tint and clear bra for {p['city']}, ID",
        "url": url,
        "provider": BUSINESS,
        "areaServed": ({"@type": "City", "name": p["city"], "containedInPlace": {"@type": "State", "name": "Idaho"}}
                       if is_city else [{"@type": "City", "name": c} for c in
                                        ["Idaho Falls", "Ammon", "Iona", "Ucon", "Rigby", "Shelley", "Rexburg", "Blackfoot"]]),
    }
    graph = {"@context": "https://schema.org", "@graph": [
        service,
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": faq_text(a)}} for q, a in p["faqs"]]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Visual Effx", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": crumb_mid[0], "item": crumb_mid[1]},
            {"@type": "ListItem", "position": 3, "name": p["eyebrow"], "item": url}]},
    ]}

    sections = "\n".join(f'<section class="pg-sec">\n<h2>{esc(t)}</h2>\n{body.strip()}\n</section>' for t, body in p["sections"])
    faqs = "\n".join(f"<details>\n<summary>{esc(q)}</summary>\n<p>{a}</p>\n</details>" for q, a in p["faqs"])
    r1, r2 = REVIEWS[idx % len(REVIEWS)], REVIEWS[(idx + 1) % len(REVIEWS)]
    reviews = "\n".join(f'<blockquote><p>"{esc(t)}"</p><cite>{esc(n)}, Google review</cite></blockquote>' for t, n in (r1, r2))
    svc_links = "".join(f'<li><a href="/{s}/"{" aria-current=page" if s == p["slug"] else ""}>{esc(n)}</a></li>' for s, n in SERVICES)
    city_links = '<li><a href="/">Idaho Falls</a></li>' + "".join(
        f'<li><a href="/{s}/"{" aria-current=page" if s == p["slug"] else ""}>{esc(n)}</a></li>' for s, n in CITIES)

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(p['title'])}</title>
<meta name="description" content="{esc(p['description'])}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0a0a0c">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(p['title'])}">
<meta property="og:description" content="{esc(p['description'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="geo.region" content="US-ID">
<meta name="geo.placename" content="{esc(p.get('city', 'Idaho Falls'))}">
{HEAD_ICONS}
<link rel="preload" as="image" fetchpriority="high" href="{src}" imagesrcset="{srcset}" imagesizes="100vw">
<style id="site-css">{css}</style>
<script type="application/ld+json">{json.dumps(graph, ensure_ascii=False)}</script>
</head>
<body class="pg">
<a class="skip" href="#main">Skip to content</a>

<header class="nav solid" id="nav">
  <a class="nav-brand" href="/" aria-label="Visual Effx home">
    <span class="vb-a">Visual</span><span class="vb-b">Effx</span>
  </a>
  <nav aria-label="Pages">
    <ul class="tabs">
      <li><a href="/window-tint/">Window tint</a></li>
      <li><a href="/clear-bra-ppf/">Clear bra</a></li>
      <li><a href="/home-business-window-film/">Home film</a></li>
      <li><a href="/#work">Our work</a></li>
      <li><a href="/#reviews">Reviews</a></li>
      <li><a href="#quote">Free quote</a></li>
    </ul>
  </nav>
  <a class="nav-call" href="tel:+12085693775">(208) 569-3775</a>
</header>

<main id="main">
<section class="pg-hero">
  <img class="pg-hero-img" src="{src}" srcset="{srcset}" sizes="100vw" alt="{esc(p['image_alt'])}" width="{w}" height="{h}" fetchpriority="high">
  <div class="wrap pg-hero-copy">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Visual Effx</a> <span aria-hidden="true">/</span> <a href="{crumb_mid[1].replace(SITE, '')}">{esc(crumb_mid[0])}</a> <span aria-hidden="true">/</span> <span aria-current="page">{esc(p['eyebrow'])}</span></nav>
    <h1>{esc(p['h1'])}</h1>
    <p class="pg-lede">{esc(p['lede'])}</p>
    <div class="pg-actions">
      <a class="btn btn-red" href="#quote">Get a free quote</a>
      <a class="btn btn-ghost" href="tel:+12085693775">(208) 569-3775</a>
    </div>
  </div>
</section>

<div class="wrap pg-grid">
  <article class="pg-body">
{sections}
  </article>
  <aside class="pg-card" aria-label="Shop details">
    <p class="pg-card-rating"><span class="pg-card-num">5.0</span> <span class="stars" aria-hidden="true">★★★★★</span><br>23 Google reviews</p>
    <p><strong>Visual Effx</strong><br>320 1st St<br>Idaho Falls, ID 83401</p>
    <p>Mon to Fri, 9 AM to 5 PM</p>
    <a class="btn btn-red btn-block" href="tel:+12085693775">Call (208) 569-3775</a>
    <a class="btn btn-ghost btn-block" href="sms:+12085693775">Text us</a>
    <a class="link-arrow" href="https://maps.google.com/?cid=16326871859864059922" target="_blank" rel="noopener">Directions on Google Maps</a>
  </aside>
</div>

<section class="pg-reviews">
  <div class="wrap">
    <h2>What customers say</h2>
    <div class="pg-quotes">
{reviews}
    </div>
    <a class="link-arrow" href="https://maps.google.com/?cid=16326871859864059922" target="_blank" rel="noopener">Read all 23 reviews on Google</a>
  </div>
</section>

<section class="faq">
  <div class="wrap faq-wrap">
    <h2>Questions</h2>
    <div class="faq-list">
{faqs}
    </div>
  </div>
</section>

<section class="pg-links">
  <div class="wrap pg-links-grid">
    <div><h2>Services</h2><ul class="areas">{svc_links}<li><a href="/#services">Wraps, headlights and accessories</a></li></ul></div>
    <div><h2>Where customers come from</h2><ul class="areas">{city_links}</ul></div>
  </div>
</section>

{QUOTE}
</main>

{FOOTER}

{DOCK}

<script>{PAGE_JS}</script>
</body>
</html>
"""


for i, p in enumerate(PAGES):
    out = root / p["slug"] / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(render(p, i), encoding="utf-8", newline="\n")

# ---------------------------------------------------------------- sitemap
urls = [f"{SITE}/"] + [f"{SITE}/{p['slug']}/" for p in PAGES]
(root / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls)
    + "</urlset>\n", encoding="utf-8", newline="\n")

print(f"inlined css {len(css)//1024}KB, js {len(js)//1024}KB; built {len(PAGES)} pages")

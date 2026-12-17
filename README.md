# Visual Effx

Website for Visual Effx, a window tint, clear bra (PPF), wrap and truck accessories shop at 320 1st St, Idaho Falls, ID 83401. Phone (208) 569-3775.

Live at **https://visualeffxidahofalls.com**, hosted on GitHub Pages.

## How it's built

One static page, no framework and no build server.

- `index.html` is the page. Its CSS and JS are inlined so nothing blocks the first paint.
- `styles.css` and `script.js` are the editable sources.
- `assets/` holds the photos (WebP, with 600 to 1440px sizes for `srcset`) and the self-hosted Archivo font, subset to the characters the site uses.
- `thanks.html` is where the quote form lands after FormSubmit sends it to VisualEffx@yahoo.com.
- `robots.txt`, `sitemap.xml` and `llms.txt` are for search engines and AI crawlers. Local business and FAQ schema live in the `<head>` of `index.html`.

## Editing

1. Change `styles.css` or `script.js` (or the HTML in `index.html`).
2. Run `python build.py` to re-inline the CSS and JS and rebuild the service and town pages.
3. Commit and push to `main`. Pages redeploys in about a minute.

When you add a photo, export a WebP at full size plus an `-800` version and give the `<img>` a `srcset`, `width`, `height` and `loading="lazy"` (except the hero).

`pages.py` holds the copy for the service and town pages (window tint, clear bra, home film, Ammon, Rigby, Rexburg, Shelley, Blackfoot). `build.py` renders each to `<slug>/index.html` with the homepage quote form and footer, and rewrites `sitemap.xml`.

## Domain

`CNAME` points Pages at visualeffxidahofalls.com. DNS lives at Namecheap: four A records on `@` to 185.199.108-111.153 and a `www` CNAME to `gcwebdesigner1-sudo.github.io`.

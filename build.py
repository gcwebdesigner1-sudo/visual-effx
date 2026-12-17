"""Inline minified styles.css and script.js into index.html.

Edit styles.css / script.js, then run:  python build.py
The page ships with no render-blocking requests, which is what keeps
PageSpeed at 100. thanks.html still links styles.css directly.
"""
import re
from pathlib import Path

root = Path(__file__).parent


def min_css(css: str) -> str:
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};,>])\s*", r"\1", css)
    css = re.sub(r":\s+", ":", css)
    css = css.replace(";}", "}")
    # keep spaces around +/- inside calc() intact (only collapsed above)
    return css.strip()


def min_js(js: str) -> str:
    out = []
    for line in js.splitlines():
        s = line.strip()
        if not s or s.startswith("//"):
            continue
        out.append(s)
    return "\n".join(out)


page = root / "index.html"
html = page.read_text(encoding="utf-8")
css = min_css((root / "styles.css").read_text(encoding="utf-8"))
js = min_js((root / "script.js").read_text(encoding="utf-8"))

html, n1 = re.subn(r'<style id="site-css">.*?</style>|<link rel="stylesheet" href="styles\.css[^"]*">',
                   lambda m: f'<style id="site-css">{css}</style>', html, count=1, flags=re.S)
html, n2 = re.subn(r'<script id="site-js">.*?</script>|<script src="script\.js[^"]*" defer></script>',
                   lambda m: f'<script id="site-js">{js}</script>', html, count=1, flags=re.S)
assert n1 == 1 and n2 == 1, (n1, n2)
page.write_text(html, encoding="utf-8", newline="\n")
print(f"inlined css {len(css)//1024}KB, js {len(js)//1024}KB")

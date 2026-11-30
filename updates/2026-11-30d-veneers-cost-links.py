# Idempotent patch (30 Nov 2026): register the veneer price page (sitemap, llms.txt, link from veneers pages)
import pathlib, sys
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
B = "https://enhanceddental.github.io/"
sm = root / "sitemap.xml"
s = sm.read_text(encoding="utf-8")
if "veneers-cost.html" not in s:
    alt = '<xhtml:link rel="alternate" hreflang="ar" href="' + B + 'veneers-cost.html"/><xhtml:link rel="alternate" hreflang="en" href="' + B + 'en/veneers-cost.html"/>'
    s = s.replace("</urlset>", "".join('<url><loc>' + B + p + '</loc><lastmod>2026-11-30</lastmod>' + alt + '</url>\n' for p in ("veneers-cost.html", "en/veneers-cost.html")) + "</urlset>")
    sm.write_text(s, encoding="utf-8")
lt = root / "llms.txt"
if lt.exists():
    t = lt.read_text(encoding="utf-8")
    if "veneers-cost" not in t:
        lt.write_text(t.rstrip("\n") + "\n- [Veneer Cost](" + B + "en/veneers-cost.html): Veneers EGP 5,000 per tooth (Nov 2026, subject to change).\n", encoding="utf-8")
AR = '<p><a href="veneers-cost.html" style="color:var(--gold)">سعر الفينير: 5,000 جنيه للسنة ←</a></p>'
EN = '<p><a href="veneers-cost.html" style="color:var(--gold)">Veneer prices: EGP 5,000 per tooth →</a></p>'
for f, old, add in (
    ("veneers.html", "<h2>أسئلة بتتسأل كتير</h2>", AR),
    ("en/veneers.html", "<h2>Questions patients ask</h2>", EN),
):
    p = root / f
    if p.exists():
        s = p.read_text(encoding="utf-8")
        if "veneers-cost.html" not in s and old in s:
            p.write_text(s.replace(old, add + old, 1), encoding="utf-8")
print("veneer price page registered")

# Idempotent patch (30 Nov 2026): register the gum treatment page (sitemap, llms.txt, link from scaling pages)
import pathlib, sys
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
B = "https://enhanceddental.github.io/"
sm = root / "sitemap.xml"
s = sm.read_text(encoding="utf-8")
if "gum-treatment.html" not in s:
    alt = '<xhtml:link rel="alternate" hreflang="ar" href="' + B + 'gum-treatment.html"/><xhtml:link rel="alternate" hreflang="en" href="' + B + 'en/gum-treatment.html"/>'
    s = s.replace("</urlset>", "".join('<url><loc>' + B + p + '</loc><lastmod>2026-11-30</lastmod>' + alt + '</url>\n' for p in ("gum-treatment.html", "en/gum-treatment.html")) + "</urlset>")
    sm.write_text(s, encoding="utf-8")
lt = root / "llms.txt"
if lt.exists():
    t = lt.read_text(encoding="utf-8")
    if "gum-treatment" not in t:
        lt.write_text(t.rstrip("\n") + "\n- [Gum Treatment & Gum Disease](" + B + "en/gum-treatment.html): Bleeding or swollen gums, gum pocket measurement, deep cleaning and follow-up.\n", encoding="utf-8")
for f, old, new in (
    ("scaling-and-polishing.html", '<h2>اقرأ كمان</h2><ul>', '<h2>اقرأ كمان</h2><ul><li><a href="gum-treatment.html">علاج اللثة والتهاب اللثة</a></li>'),
    ("en/scaling-and-polishing.html", '<h2>Read next</h2><ul>', '<h2>Read next</h2><ul><li><a href="gum-treatment.html">Gum Treatment &amp; Gum Disease</a></li>'),
):
    p = root / f
    if p.exists():
        s = p.read_text(encoding="utf-8")
        if "gum-treatment.html" not in s and old in s:
            p.write_text(s.replace(old, new, 1), encoding="utf-8")
print("gum treatment page registered")

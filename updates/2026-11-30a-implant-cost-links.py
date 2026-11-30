# Idempotent patch (30 Nov 2026): register the dental implant price guide (sitemap, llms.txt, links from the implant pages)
import pathlib, sys
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
B = "https://enhanceddental.github.io/"
sm = root / "sitemap.xml"
s = sm.read_text(encoding="utf-8")
if "dental-implant-cost.html" not in s:
    alt = '<xhtml:link rel="alternate" hreflang="ar" href="' + B + 'dental-implant-cost.html"/><xhtml:link rel="alternate" hreflang="en" href="' + B + 'en/dental-implant-cost.html"/>'
    add = "".join('<url><loc>' + B + p + '</loc><lastmod>2026-11-30</lastmod>' + alt + '</url>\n' for p in ("dental-implant-cost.html", "en/dental-implant-cost.html"))
    s = s.replace("</urlset>", add + "</urlset>")
    sm.write_text(s, encoding="utf-8")
lt = root / "llms.txt"
if lt.exists():
    t = lt.read_text(encoding="utf-8")
    if "dental-implant-cost" not in t:
        anchor = "- [Do Dental Implants Hurt?"
        line = "- [Dental Implant Cost in 6th of October: 3 Options, Clear Prices](" + B + "en/dental-implant-cost.html): Egyptian implant EGP 6,000, Korean EGP 11,000, Swiss EGP 13,000; German zirconia crown EGP 6,500 (Nov 2026, subject to change).\n"
        t = t.replace(anchor, line + anchor, 1) if anchor in t else t + line
        lt.write_text(t, encoding="utf-8")
for f, old, new in (
    ("dental-implants.html", '<h2>اقرأ كمان</h2><ul>', '<h2>اقرأ كمان</h2><ul><li><a href="dental-implant-cost.html">سعر زراعة الأسنان في 6 أكتوبر: 3 فئات بأسعار واضحة</a></li>'),
    ("en/dental-implants.html", '<h2>Read next</h2><ul>', '<h2>Read next</h2><ul><li><a href="dental-implant-cost.html">Dental Implant Cost in 6th of October: 3 Options, Clear Prices</a></li>'),
):
    p = root / f
    if p.exists():
        s = p.read_text(encoding="utf-8")
        if "dental-implant-cost.html" not in s and old in s:
            p.write_text(s.replace(old, new, 1), encoding="utf-8")
print("implant cost page registered")

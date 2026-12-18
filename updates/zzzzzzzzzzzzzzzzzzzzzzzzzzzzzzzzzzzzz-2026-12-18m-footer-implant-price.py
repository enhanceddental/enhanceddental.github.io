"""Site footer: add "implant prices" next to "prices" in the browse list on every page (AR + EN).
Google lists the Arabic implant price page as discovered but never crawled, and only 20 pages
linked to it; a footer link reaches it from every page. Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
AR_OLD = '<!--aeo-foot--><li><a href="dental-prices.html">الأسعار</a></li>'
AR_NEW = AR_OLD + '<li><a href="dental-implant-cost.html">سعر الزراعة</a></li>'
EN_OLD = '<!--aeo-foot--><li><a href="dental-prices.html">Prices</a></li>'
EN_NEW = EN_OLD + '<li><a href="dental-implant-cost.html">Implant prices</a></li>'
n = 0
for p in list(root.glob("*.html")) + list(root.glob("en/*.html")):
    s = p.read_text(encoding="utf-8")
    old, new = (EN_OLD, EN_NEW) if p.parent.name == "en" else (AR_OLD, AR_NEW)
    if new in s or old not in s: continue
    p.write_text(s.replace(old, new, 1), encoding="utf-8"); n += 1
print(f"footer implant price link: {n} pages")

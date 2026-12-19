"""Site footer: add root canal, whitening and veneer price links next to the implant price link
in the browse list on every page (AR + EN). Search Console shows the Arabic root canal and veneer
price pages only under the old github.io address, and only 5-6 pages linked to each price page;
a footer link reaches them from every page. Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
AR_OLD = '<li><a href="dental-implant-cost.html">سعر الزراعة</a></li>'
AR_NEW = AR_OLD + '<li><a href="root-canal-cost.html">سعر حشو العصب</a></li><li><a href="whitening-cost.html">سعر التبييض</a></li><li><a href="veneers-cost.html">سعر الفينير</a></li>'
EN_OLD = '<li><a href="dental-implant-cost.html">Implant prices</a></li>'
EN_NEW = EN_OLD + '<li><a href="root-canal-cost.html">Root canal prices</a></li><li><a href="whitening-cost.html">Whitening prices</a></li><li><a href="veneers-cost.html">Veneer prices</a></li>'
n = 0
for p in list(root.glob("*.html")) + list(root.glob("en/*.html")):
    s = p.read_text(encoding="utf-8")
    old, new = (EN_OLD, EN_NEW) if p.parent.name == "en" else (AR_OLD, AR_NEW)
    if new in s or old not in s: continue
    p.write_text(s.replace(old, new, 1), encoding="utf-8"); n += 1
print(f"footer price links: {n} pages")

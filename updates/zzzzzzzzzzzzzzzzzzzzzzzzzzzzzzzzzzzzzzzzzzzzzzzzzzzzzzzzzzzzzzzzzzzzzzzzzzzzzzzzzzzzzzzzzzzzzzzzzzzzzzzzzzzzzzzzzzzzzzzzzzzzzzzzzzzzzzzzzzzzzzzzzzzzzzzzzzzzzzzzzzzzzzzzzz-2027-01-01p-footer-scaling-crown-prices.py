#!/usr/bin/env python3
"""Footer price links: scaling and crown prices join implant, root canal, whitening and veneer
prices on every AR/EN page. The scaling price page had 15 links while the others had ~110, and
"سعر تنظيف الجير" showed the full price list at position 24 instead of it (Search Console, Jan 1 2027)."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
AR_A = '<li><a href="veneers-cost.html">سعر الفينير</a></li>'
AR_ADD = '<li><a href="scaling-cost.html">سعر تنظيف الجير</a></li><li><a href="dental-crowns.html">سعر الطربوش</a></li>'
EN_A = '<li><a href="veneers-cost.html">Veneer prices</a></li>'
EN_ADD = '<li><a href="scaling-cost.html">Scaling prices</a></li><li><a href="dental-crowns.html">Crown prices</a></li>'
n = {"ar": 0, "en": 0}
for lang, files, a, add in (("ar", root.glob("*.html"), AR_A, AR_ADD), ("en", (root / "en").glob("*.html"), EN_A, EN_ADD)):
    for p in files:
        t = p.read_text(encoding="utf-8")
        if a in t and a + add not in t:
            p.write_text(t.replace(a, a + add, 1), encoding="utf-8"); n[lang] += 1
print(f"footer scaling and crown price links: {n['ar']} AR, {n['en']} EN pages")

#!/usr/bin/env python3
"""Owner, 1 Jan 2027: "Remove footer 2027 it's useless". The copyright line keeps the clinic name
and rights text, without a year. The year element is removed, so the script that filled it finds
nothing to fill. Runs after the no-2026 patch."""
import sys, re, pathlib
root = pathlib.Path(sys.argv[1])
pat = re.compile(r'(<span>©\s*)<span data-year[^>]*>\d{4}</span>\s*')
n = 0
for p in root.rglob("*.html"):
    t = p.read_text(encoding="utf-8")
    t2 = pat.sub(r"\1", t)
    if t2 != t:
        p.write_text(t2, encoding="utf-8"); n += 1
left = sum(1 for p in root.rglob("*.html") if "data-year" in p.read_text(encoding="utf-8"))
print(f"footer year removed: {n} pages; pages still with a year element: {left}")

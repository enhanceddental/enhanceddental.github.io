"""Follow-up to 2026-12-15a: the Arabic review score box ("<br>306 تقييم") was missed.
Google shows 307 reviews (checked 15 Dec). Exact phrase only. Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
OLD, NEW = "<br>306 تقييم", "<br>307 تقييم"
n = 0
for p in root.rglob("*.html"):
    s = p.read_text(encoding="utf-8")
    if OLD in s:
        n += s.count(OLD); p.write_text(s.replace(OLD, NEW), encoding="utf-8")
print("ar reviews 306->307:", n)

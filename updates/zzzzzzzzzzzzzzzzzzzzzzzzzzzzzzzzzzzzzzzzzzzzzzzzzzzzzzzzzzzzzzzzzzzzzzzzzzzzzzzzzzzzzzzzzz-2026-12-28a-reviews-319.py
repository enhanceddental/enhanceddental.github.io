"""28 Dec 2026: Google profile shows 319 reviews (owner's ask, count read from the profile). Every 318 on the site is the review count (checked on a full build), so a standalone 318 becomes 319. Idempotent."""
import sys, re, pathlib
root = pathlib.Path(sys.argv[1])
PAT = re.compile(r'(?<![\d.,])318(?!\d|[.,]\d)')
n = 0
for p in list(root.rglob("*.html")) + list(root.rglob("*.txt")):
    s = p.read_text(encoding="utf-8")
    t, k = PAT.subn("319", s)
    if k:
        p.write_text(t, encoding="utf-8"); n += k
print("reviews ->319:", n)

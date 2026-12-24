"""25 Dec 2026: owner says the Google profile now shows 318 reviews. Same rule as the earlier review-count updates: only a 315/316/317 directly followed by a review word or inside <strong>...</strong> is changed. Idempotent."""
import sys, re, pathlib
root = pathlib.Path(sys.argv[1])
PAT = re.compile(r'(?<![\d.,])31[567](?=(?:</strong>)|(?: (?:reviews|review|patient|patients|Google|تقييم|مريض)))')
n = 0
for p in list(root.rglob("*.html")) + list(root.rglob("*.txt")):
    s = p.read_text(encoding="utf-8")
    t, k = PAT.subn("318", s)
    if k:
        p.write_text(t, encoding="utf-8"); n += k
print("reviews ->318:", n)

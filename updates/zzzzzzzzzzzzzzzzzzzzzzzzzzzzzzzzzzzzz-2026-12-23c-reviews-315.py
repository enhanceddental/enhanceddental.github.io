"""23 Dec 2026: Google profile shows 315 reviews, 5.0 (owner said so; Business Profile data
agreed on 22 Dec). Same rule as the 314 update: only a 314 directly followed by a review word or
inside <strong>314</strong> is changed. Idempotent."""
import sys, re, pathlib
root = pathlib.Path(sys.argv[1])
PAT = re.compile(r'(?<![\d.,])314(?=(?:</strong>)|(?: (?:reviews|review|patient|patients|Google|تقييم|مريض)))')
n = 0
for p in list(root.rglob("*.html")) + list(root.rglob("*.txt")):
    s = p.read_text(encoding="utf-8")
    t, k = PAT.subn("315", s)
    if k:
        p.write_text(t, encoding="utf-8"); n += k
print("reviews 314->315:", n)

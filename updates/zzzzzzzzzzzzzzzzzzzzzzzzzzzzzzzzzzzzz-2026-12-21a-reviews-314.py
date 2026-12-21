"""Google profile shows 314 reviews, 5.0 (owner said so 21 Dec; Business Profile data read the
same day). Review count 310 -> 314 in visible text, FAQ/schema answers and llms.txt. Only a
310 directly followed by a review word (reviews, patients, Google, تقييم, مريض) or inside
<strong>310</strong> is changed. Idempotent."""
import sys, re, pathlib
root = pathlib.Path(sys.argv[1])
PAT = re.compile(r'(?<![\d.,])310(?=(?:</strong>)|(?: (?:reviews|review|patient|patients|Google|تقييم|مريض)))')
n = 0
for p in list(root.rglob("*.html")) + list(root.rglob("*.txt")):
    s = p.read_text(encoding="utf-8")
    t, k = PAT.subn("314", s)
    if k:
        p.write_text(t, encoding="utf-8"); n += k
print("reviews 310->314:", n)

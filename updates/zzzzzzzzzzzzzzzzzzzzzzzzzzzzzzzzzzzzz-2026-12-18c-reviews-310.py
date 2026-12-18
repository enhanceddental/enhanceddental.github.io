"""Google profile shows 310 reviews (checked 18 Dec on the owner's Business Profile).
Review count 308 -> 310 in visible text, FAQ/schema answers and llms.txt. Only a 308
directly followed by a review word (reviews, patients, Google, تقييم, مريض) or inside
<strong>308</strong> is changed. Idempotent."""
import sys, re, pathlib
root = pathlib.Path(sys.argv[1])
PAT = re.compile(r'(?<![\d.,])308(?=(?:</strong>)|(?: (?:reviews|review|patient|patients|Google|تقييم|مريض)))')
n = 0
for p in list(root.rglob("*.html")) + list(root.rglob("*.txt")):
    s = p.read_text(encoding="utf-8")
    t, k = PAT.subn("310", s)
    if k:
        p.write_text(t, encoding="utf-8"); n += k
print("reviews 308->310:", n)

"""Owner said (17 Dec) Google now shows 308 reviews. Review count 307 -> 308 in visible
text, FAQ/schema answers and llms.txt. Only a 307 directly followed by a review word
(reviews, patients, Google, تقييم, مريض) or inside <strong>307</strong> is changed.
Idempotent."""
import sys, re, pathlib
root = pathlib.Path(sys.argv[1])
PAT = re.compile(r'(?<![\d.,])307(?=(?:</strong>)|(?: (?:reviews|review|patient|patients|Google|تقييم|مريض)))')
n = 0
for p in list(root.rglob("*.html")) + list(root.rglob("*.txt")):
    s = p.read_text(encoding="utf-8")
    t, k = PAT.subn("308", s)
    if k:
        p.write_text(t, encoding="utf-8"); n += k
print("reviews 307->308:", n)

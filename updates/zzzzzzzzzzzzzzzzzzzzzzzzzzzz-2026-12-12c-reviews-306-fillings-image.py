#!/usr/bin/env python3
"""Two small fixes (owner, 12 Dec 2026). Idempotent.
1. Google review count 305 -> 306 (profile: 5.0 from 306 reviews), AR + EN, pages and llms.txt.
   Only touches 305 when it states the review count. To update later: change OLD/COUNT.
2. Cosmetic fillings page (AR + EN): remove the side picture next to the booking box.
   It was tx-fillings.jpg, which is actually a whitening before/after."""
import os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"
OLD, COUNT = "305", "306"

RULES = [
    (r"<strong>%s</strong>(?=تقييم على جوجل|Google reviews)" % OLD, "<strong>%s</strong>" % COUNT),
    (r"(?<![\d.])%s(?= (Google reviews|patient reviews|reviews|patients|تقييم|مريض))" % OLD, COUNT),
]

n = 0
for d, _, fs in os.walk(root):
    for f in fs:
        if not (f.endswith(".html") or f == "llms.txt" or f.endswith(".md")):
            continue
        p = os.path.join(d, f)
        s = t = open(p, encoding="utf-8").read()
        for pat, rep in RULES:
            t = re.sub(pat, rep, t)
        if t != s:
            open(p, "w", encoding="utf-8").write(t); n += 1
print("review count set to", COUNT, "in", n, "files")

FRAME = re.compile(r'(<aside class="aside rv">)<div class="frame outlined"><picture>(?:(?!</picture>).)*?tx-fillings(?:(?!</picture>).)*?</picture></div>', re.S)
for rel in ("cosmetic-fillings.html", "en/cosmetic-fillings.html"):
    p = os.path.join(root, rel)
    if not os.path.exists(p):
        continue
    s = open(p, encoding="utf-8").read()
    t = FRAME.sub(r"\1", s)
    if t != s:
        open(p, "w", encoding="utf-8").write(t); print("removed side picture from", rel)

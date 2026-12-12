#!/usr/bin/env python3
"""Two small fixes (owner, 12 Dec 2026). Idempotent.
1. Google review count 305 -> 306 (profile: 5.0 from 306 reviews), AR + EN, pages and llms.txt.
   Only touches 305 when it states the review count. To update later: change OLD/COUNT.
2. Cosmetic fillings page (AR + EN): remove the side picture next to the booking box.
   It was tx-fillings.jpg, which is actually a whitening before/after.
3. Everywhere else (home + treatments fillings cards), swap tx-fillings for case-13,
   a real fillings before/after (same 4:5 shape)."""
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

SWAP = [
    ("tx-fillings-480.webp 480w", "case-13-480.webp 480w"),
    ("tx-fillings.webp 1000w", "case-13.webp 1080w"),
]
IMG = re.compile(r'tx-fillings\.jpg("[^>]*?)width="1000" height="1250"')
for d, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith(".html"):
            continue
        p = os.path.join(d, f)
        s = open(p, encoding="utf-8").read()
        if "tx-fillings" not in s:
            continue
        t = s
        for a, b in SWAP:
            t = t.replace(a, b)
        t = IMG.sub(r'case-13.jpg\1width="1080" height="1350"', t)
        if t != s:
            open(p, "w", encoding="utf-8").write(t); print("fillings card photo swapped in", os.path.relpath(p, root))

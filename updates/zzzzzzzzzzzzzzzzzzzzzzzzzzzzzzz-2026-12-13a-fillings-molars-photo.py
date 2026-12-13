#!/usr/bin/env python3
"""New before/after case from the clinic (owner, 13 Dec 2026): case-16, tooth-coloured
fillings in two decayed molars, done under a rubber dam, signed by Dr. Ahmed Nasser.
The image lives in updates/ and is copied to assets/img by 2026-11-27c-treatment-images.py;
zzz-responsive-images.py makes case-16-480.webp and the deploy makes case-16.webp.
This script puts it first in the "Real results from our clinic" block of the cosmetic
fillings (restorations) page, Arabic and English. Idempotent."""
import html, os, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"
NAME, W, H = "case-16", 1080, 1350
TEXT = {
    "en": ("Before and after: ", "Tooth-coloured fillings in two decayed molars, placed under a rubber dam", " · Dr. Ahmed Nasser"),
    "ar": ("قبل وبعد: ", "حشو تجميلي بلون السن لضرسين مسوسين، بعزل الرابر دام", " · د. أحمد ناصر"),
}
GRID = '<!--case-photos--><h2>'
for lang, rel, prefix in (("ar", "cosmetic-fillings.html", ""), ("en", "en/cosmetic-fillings.html", "../")):
    p = os.path.join(root, rel)
    if not os.path.exists(p):
        print("fillings photo: missing", rel); continue
    s = open(p, encoding="utf-8").read()
    if "assets/img/%s.jpg" % NAME in s:
        continue
    i = s.find(GRID)
    j = s.find('<figure class="rv"', i) if i >= 0 else -1
    if j < 0:
        print("fillings photo: no results block in", rel); continue
    ba, cap, dr = TEXT[lang]
    fig = ('<figure class="rv" style="margin:0"><div class="frame"><picture><source type="image/webp" '
           'srcset="{p}assets/img/{n}-480.webp 480w, {p}assets/img/{n}.webp {w}w" sizes="(max-width: 700px) 100vw, 340px">'
           '<img src="{p}assets/img/{n}.jpg" alt="{a}" loading="lazy" decoding="async" width="{w}" height="{h}">'
           '</picture></div><figcaption class="cap">{c}</figcaption></figure>').format(
        p=prefix, n=NAME, w=W, h=H, a=html.escape(ba + cap), c=html.escape(cap + dr))
    open(p, "w", encoding="utf-8").write(s[:j] + fig + s[j:])
    print("fillings photo added to", rel)

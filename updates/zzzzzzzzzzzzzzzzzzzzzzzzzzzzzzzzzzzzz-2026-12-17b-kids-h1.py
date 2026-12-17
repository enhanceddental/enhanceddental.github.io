"""Search Console (last 28 days, read 17 Dec): "دكتور اسنان اطفال في اكتوبر" sits around
position 13 and "دكتور أسنان أطفال" around 46 for kids-dentistry.html. The page title
already says "دكتور أسنان أطفال في 6 أكتوبر"; the H1 said only "أسنان الأطفال". Align the
H1 with the title (AR + EN). Dr. Fatma Hesham is the clinic's pediatric dentist, so the
wording is accurate. Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
EDITS = [
    ("kids-dentistry.html", '<h1 class="display h1">أسنان الأطفال في 6 أكتوبر</h1>',
     '<h1 class="display h1">دكتور أسنان أطفال في 6 أكتوبر</h1>'),
    ("en/kids-dentistry.html", '<h1 class="display h1">Children&#x27;s Dentistry in 6th of October</h1>',
     '<h1 class="display h1">Children&#x27;s Dentist in 6th of October</h1>'),
]
for rel, old, new in EDITS:
    p = root / rel
    s = p.read_text(encoding="utf-8")
    if new in s: print(rel, "already"); continue
    if s.count(old) != 1: print(rel, "SKIP", s.count(old)); continue
    p.write_text(s.replace(old, new), encoding="utf-8"); print(rel, "ok")

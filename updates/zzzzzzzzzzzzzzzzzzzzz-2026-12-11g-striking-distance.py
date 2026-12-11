"""Pages Google already shows near page one (Search Console, last 30 days):
- EN root canal and implant cost pages: say Egypt in the title, since most searchers are abroad.
- Bridges (AR, avg position 6, no clicks): H1 with the area, 500 check-up in the snippet and text.
- Kids and bridges H1s name 6 October (AR + EN). Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])

RC_T_OLD = "Root Canal Cost in 6th of October (2026): From 3,000 EGP"
RC_T_NEW = "Root Canal Cost in Egypt (2026): From EGP 3,000 | Enhanced"
RC_D_OLD = "Root canal treatment at Enhanced, 6th of October, from EGP 3,000."
RC_D_NEW = "Root canal in Egypt at Enhanced, 6th of October, from EGP 3,000."
IM_T_OLD = "Dental Implant Cost in 6th of October: From EGP 6,000 | Enhanced"
IM_T_NEW = "Dental Implant Cost in Egypt: From EGP 6,000 | Enhanced"
IM_D_OLD = "Dental implant prices in 6th of October:"
IM_D_NEW = "Dental implant prices in 6th of October, Egypt:"
BR_D_OLD = ("كوبري الأسنان بيعوض السنة المفقودة بسنة صناعية مثبتة على طرابيش على السنتين اللي جنبها. "
            "بيتعمل إزاي، يناسب مين، والفرق بينه وبين الزرعة، في 6 أكتوبر.")
BR_D_NEW = ("كوبري الأسنان بيعوض السنة المفقودة بسنة صناعية مثبتة على طرابيش على السنتين اللي جنبها. "
            "في 6 أكتوبر: الكشف مع الأشعة بـ 500 جنيه، وبعده خطة وسعر مكتوبين.")

edits = {
    "en/root-canal-cost.html": [(RC_T_OLD, RC_T_NEW, 3), (RC_D_OLD, RC_D_NEW, 3)],
    "en/dental-implant-cost.html": [(IM_T_OLD, IM_T_NEW, 2), (IM_D_OLD, IM_D_NEW, 2)],
    "dental-bridges.html": [
        (BR_D_OLD, BR_D_NEW, 3),
        ('<h1 class="display h1">كوبري الأسنان</h1>', '<h1 class="display h1">كوبري الأسنان في 6 أكتوبر</h1>', 1),
        ("بعد كشف وأشعة، والسعر بيتحدد بعد الكشف.</p>",
         'بعد كشف وأشعة، والسعر بيتحدد بعد الكشف. <a href="dental-prices.html">الكشف مع الأشعة بـ 500 جنيه</a>.</p>', 1),
    ],
    "en/dental-bridges.html": [
        ('<h1 class="display h1">Dental Bridges</h1>', '<h1 class="display h1">Dental Bridges in 6th of October</h1>', 1),
    ],
    "kids-dentistry.html": [
        ('<h1 class="display h1">أسنان الأطفال</h1>', '<h1 class="display h1">أسنان الأطفال في 6 أكتوبر</h1>', 1),
    ],
    "en/kids-dentistry.html": [
        ('<h1 class="display h1">Children&#x27;s Dentistry</h1>',
         '<h1 class="display h1">Children&#x27;s Dentistry in 6th of October</h1>', 1),
    ],
}
for rel, triples in edits.items():
    p = root / rel
    if not p.exists():
        print("skip missing", rel); continue
    s = p.read_text(encoding="utf-8"); o = s
    for a, b, n in triples:
        if b in s:
            continue
        if s.count(a) != n:
            print("  skip pattern in", rel, "count", s.count(a)); continue
        s = s.replace(a, b)
    print(("updated " if s != o else "unchanged ") + rel)
    if s != o:
        p.write_text(s, encoding="utf-8")

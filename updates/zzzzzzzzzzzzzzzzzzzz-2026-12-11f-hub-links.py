"""Area pages (6 October, Sheikh Zayed): link the Google rating line to the reviews page
and list general dentistry (EGP 500 check-up with X-ray). AR + EN. Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
GEN_AR = ('<li><a href="general-dentistry.html">طب الأسنان العام</a> – الكشف مع الأشعة بـ 500 جنيه، '
          'وبعده خطة مكتوبة بالخطوات والتكلفة قبل أي علاج.</li>')
GEN_EN = ('<li><a href="general-dentistry.html">General Dentistry</a> – A check-up with X-ray for EGP 500, '
          'then a written plan with the steps and cost before any treatment.</li>')
edits = {
    "dentist-6th-of-october.html": [
        ("<li>تقييم 5.0 على جوجل من 305 تقييم، وبنرد على كل تقييم.</li>",
         '<li><a href="patient-reviews.html">تقييم 5.0 على جوجل من 305 تقييم</a>، وبنرد على كل تقييم.</li>'),
        ("<h2>العلاجات المتاحة</h2><ul>", "<h2>العلاجات المتاحة</h2><ul>" + GEN_AR),
    ],
    "en/dentist-6th-of-october.html": [
        ("<li>Rated 5.0 on Google from 305 reviews, and we reply to every one.</li>",
         '<li><a href="patient-reviews.html">Rated 5.0 on Google from 305 reviews</a>, and we reply to every one.</li>'),
        ("<h2>Treatments available</h2><ul>", "<h2>Treatments available</h2><ul>" + GEN_EN),
    ],
    "dentist-sheikh-zayed.html": [
        ("<li>تقييم 5.0 على جوجل من 305 تقييم.</li>",
         '<li><a href="patient-reviews.html">تقييم 5.0 على جوجل من 305 تقييم</a>.</li>'),
        ("<h2>علاجات يسأل عنها مرضى زايد</h2><ul>", "<h2>علاجات يسأل عنها مرضى زايد</h2><ul>" + GEN_AR),
    ],
    "en/dentist-sheikh-zayed.html": [
        ("<li>Rated 5.0 on Google from 305 reviews.</li>",
         '<li><a href="patient-reviews.html">Rated 5.0 on Google from 305 reviews</a>.</li>'),
        ("<h2>Treatments Zayed patients ask about</h2><ul>", "<h2>Treatments Zayed patients ask about</h2><ul>" + GEN_EN),
    ],
}
for rel, pairs in edits.items():
    p = root / rel
    if not p.exists():
        print("skip missing", rel); continue
    s = p.read_text(encoding="utf-8"); o = s
    for a, b in pairs:
        if b in s or s.count(a) != 1:
            continue
        s = s.replace(a, b)
    print(("updated " if s != o else "unchanged ") + rel)
    if s != o:
        p.write_text(s, encoding="utf-8")

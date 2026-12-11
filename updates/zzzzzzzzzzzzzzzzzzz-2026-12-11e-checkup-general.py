"""Add the EGP 500 check-up (with X-ray) to the general dentistry price sections. Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
edits = {
    "general-dentistry.html": [
        ("<h2>الأسعار</h2><p>تنظيف الجير من 700",
         "<h2>الأسعار</h2><p>الكشف مع الأشعة بـ 500 جنيه. تنظيف الجير من 700"),
        ("آخر تحديث: 2 ديسمبر 2026", "آخر تحديث: 11 ديسمبر 2026"),
        ('"dateModified": "2026-12-02"', '"dateModified": "2026-12-11"'),
    ],
    "en/general-dentistry.html": [
        ("<h2>Prices</h2><p>Scaling costs",
         "<h2>Prices</h2><p>The check-up, including the X-ray, is EGP 500. Scaling costs"),
        ("Last updated: 2 December 2026", "Last updated: 11 December 2026"),
        ('"dateModified": "2026-12-02"', '"dateModified": "2026-12-11"'),
    ],
}
for rel, pairs in edits.items():
    p = root / rel
    if not p.exists():
        print("skip missing", rel); continue
    s = p.read_text(encoding="utf-8")
    o = s
    for a, b in pairs:
        if b in s:
            continue
        s = s.replace(a, b)
    if s != o:
        p.write_text(s, encoding="utf-8"); print("updated", rel)
    else:
        print("unchanged", rel)

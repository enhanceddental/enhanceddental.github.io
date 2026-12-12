"""Match the 'how to choose a dentist' guide (AR + EN) to how people search for the best
dental clinic in 6 October, as a guide and a question, not a claim. Add a quiet link to the
guide from the home page reviews block. Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
AR_T_OLD = "إزاي تختار أحسن دكتور أسنان في 6 أكتوبر (دليل 2026)"
AR_T_NEW = "أفضل عيادة أسنان في 6 أكتوبر؟ إزاي تختار (دليل 2026)"
AR_D_OLD = "بتدور على دكتور أسنان كويس في 6 أكتوبر أو الشيخ زايد؟"
AR_D_NEW = "بتدور على أفضل دكتور أسنان في 6 أكتوبر أو الشيخ زايد؟"
EN_T_OLD = "How to Choose a Good Dentist in 6th of October (2026 Checklist)"
EN_T_NEW = "Best Dental Clinic in 6th of October? How to Choose (2026 Guide)"
EN_D_OLD = "Choosing a dentist in 6th of October or Sheikh Zayed?"
EN_D_NEW = "Best dentist in 6th of October or Sheikh Zayed?"
AR_REV = '<a class="btn btn-text" style="color:var(--ivory-ink);margin-top:14px" href="https://maps.google.com/?cid=12606563790575655761" target="_blank" rel="noopener">اقرأ كل التقييمات على جوجل</a>'
EN_REV = '<a class="btn btn-text" style="color:var(--ivory-ink);margin-top:14px" href="https://maps.google.com/?cid=12606563790575655761" target="_blank" rel="noopener">Read all reviews on Google</a>'
AR_LINK = '<a class="btn btn-text" style="color:var(--ivory-ink);margin-top:10px;display:block;opacity:.8" href="how-to-choose-a-dentist-6th-of-october.html">إزاي تختار أفضل عيادة أسنان في 6 أكتوبر</a>'
EN_LINK = '<a class="btn btn-text" style="color:var(--ivory-ink);margin-top:10px;display:block;opacity:.8" href="how-to-choose-a-dentist-6th-of-october.html">How to choose the best dental clinic in 6th of October</a>'
edits = {
  "how-to-choose-a-dentist-6th-of-october.html": [
    (AR_T_OLD, AR_T_NEW, 2),
    (AR_D_OLD, AR_D_NEW, None),
    ('<h1 class="display h1">إزاي تختار دكتور أسنان: 7 حاجات تتأكد منها</h1>',
     '<h1 class="display h1">أفضل عيادة أسنان في 6 أكتوبر: إزاي تختار؟ 7 حاجات تتأكد منها</h1>', 1),
    ('"headline": "إزاي تختار دكتور أسنان في 6 أكتوبر: 7 حاجات تتأكد منها"',
     '"headline": "أفضل عيادة أسنان في 6 أكتوبر: إزاي تختار؟ 7 حاجات تتأكد منها"', 1),
  ],
  "en/how-to-choose-a-dentist-6th-of-october.html": [
    (EN_T_OLD, EN_T_NEW, 2),
    (EN_D_OLD, EN_D_NEW, None),
    ('<h1 class="display h1">How to Choose a Dentist: 7 Things to Check</h1>',
     '<h1 class="display h1">Best Dentist in 6th of October: How to Choose (7 Things to Check)</h1>', 1),
    ('"headline": "How to Choose a Dentist in 6th of October: 7 Things to Check"',
     '"headline": "Best Dentist in 6th of October: How to Choose (7 Things to Check)"', 1),
  ],
  "index.html": [(AR_REV, AR_REV + AR_LINK, 1)],
  "en/index.html": [(EN_REV, EN_REV + EN_LINK, 1)],
}
for rel, reps in edits.items():
    p = root / rel
    if not p.exists(): print(rel, "missing"); continue
    s = p.read_text(encoding="utf-8")
    for old, new, n in reps:
        if new in s and (old not in s or old in new and s.count(new) >= s.count(old)):
            continue
        c = s.count(old)
        if c == 0 or (n is not None and c != n): print(rel, "SKIP", old[:40], c); continue
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8"); print(rel, "ok")

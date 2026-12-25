"""25 Dec 2026, chosen by the owner: the whitening and whitening price pages name 6th of October in their search titles again (AR + EN).
Every other page keeps its 24 Dec title. H1s untouched. Idempotent; stops the build on a missing title."""
import sys, pathlib

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
AR, EN = "تبييض الأسنان بالليزر في 6 أكتوبر | إنهانسد", "Teeth Whitening in 6th of October | Enhanced"
JOBS = {  # file: (new title, old titles used in <title>, og:title and schema)
 "teeth-whitening.html": (AR, ["تبييض الأسنان بالليزر | د. أحمد ناصر – إنهانسد", "تبييض الأسنان بالليزر في 6 أكتوبر | د. أحمد ناصر – إنهانسد"]),
 "en/teeth-whitening.html": (EN, ["Teeth Whitening | Dr. Ahmed Nasser", "Teeth Whitening in 6th of October | Dr. Ahmed Nasser"]),
 "whitening-cost.html": ("سعر تبييض الأسنان في 6 أكتوبر: من 3,000 جنيه | إنهانسد", ["سعر تبييض الأسنان 2026: من 3,000 جنيه | إنهانسد"]),
 "en/whitening-cost.html": ("Teeth Whitening Price, 6th of October: From EGP 3,000", ["Teeth Whitening Price: From EGP 3,000 | Enhanced Dental Clinic"]),
}
n = 0
for rel, (new, olds) in JOBS.items():
    p = root / rel; s = old = p.read_text(encoding="utf-8")
    for o in olds: s = s.replace(o, new)
    if f"<title>{new}</title>" not in s: raise SystemExit("whitening titles: title not found in " + rel)
    if s != old: p.write_text(s, encoding="utf-8"); n += 1
print("whitening titles: updated", n, "pages")

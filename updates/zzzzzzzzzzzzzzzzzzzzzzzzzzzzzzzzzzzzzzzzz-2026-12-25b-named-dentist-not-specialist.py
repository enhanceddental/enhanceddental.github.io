"""DRAFT, waiting for the owner's go-ahead. The site promises a specialist for every treatment, but whitening, fillings and scaling are done by
Dr. Ahmed Nasser, a restorative dentist (BDS). Blanket promises become "a named dentist"; pages that name a specialist for a
specialist treatment stay as they are. Idempotent; stops the build if a phrase is missing or a blanket promise is left."""
import sys, re, pathlib

root = pathlib.Path(sys.argv[1])
FIX = {
 "index.html": [("طبيب أسنان متخصص لكل حالة", "الطبيب المناسب لكل حالة"), ("فريق من الأخصائيين، ليكون كل جزء من علاجك بين يدي المتخصص فيه.", "فريق تعرفه بالاسم، ولكل علاج الطبيب المناسب له."), ("فريق من الأخصائيين: د. أحمد ناصر", "فريق العيادة: د. أحمد ناصر")],
 "treatments.html": [("علاج الأسنان | أخصائي لكل علاج – إنهانسد", "علاج الأسنان | عيادة إنهانسد"), ("مع أخصائي في كل تخصص:", "مع الطبيب المناسب لكل علاج:")],
 "dentist-6th-of-october.html": [("عيادة أسنان في 6 أكتوبر | أخصائي لكل علاج – إنهانسد", "عيادة أسنان في 6 أكتوبر | إنهانسد"), ("قريبة من الشيخ زايد: أخصائي لكل علاج،", "قريبة من الشيخ زايد: طبيب مناسب لكل علاج،")],
 "book.html": [("✓ أخصائي لكل علاج", "✓ الطبيب المناسب لكل علاج")],
 "en/index.html": [("Specialist dentists for every case", "The right dentist for every case"), ("each treatment is done by a specialist: root canals", "you know who treats you: root canals"),
                   ("A team of specialists, so every part of your treatment is in the right hands.", "A team you know by name, so every part of your treatment is in the right hands."), ("A team of specialists: Dr. Ahmed Nasser", "Our team: Dr. Ahmed Nasser")],
 "en/treatments.html": [("Dental Treatments | A Specialist for Each", "Dental Treatments | Enhanced Dental Clinic"), ("each with a specialist:", "each with a named dentist:")],
 "en/dentist-6th-of-october.html": [("Dental Clinic in 6th of October | Specialists – Enhanced", "Dental Clinic in 6th of October | Enhanced Dental"), ("a specialist for every treatment and", "a named dentist for every treatment and"),
                                    ("Specialists for every part of your treatment under one roof", "General and specialist dentists under one roof"), ("ask which specialist will treat you", "ask which dentist will treat you")],
 "en/book.html": [("✓ A specialist for every treatment", "✓ A named dentist for every treatment")],
 "llms.txt": [("each with a specialist:", "each with a named dentist:")],
}
for path, pairs in FIX.items():
    p = root / path; s = p.read_text(encoding="utf-8")
    for old, new in pairs:
        if old not in s and new not in s: raise SystemExit(f"named-dentist: {path}: not found: {old}")
        s = s.replace(old, new)
    left = re.search(r"[Ss]pecialist for (every|each)|each with a specialist|by a specialist|team of specialists|أخصائي لكل|متخصص لكل", s, re.I)
    if left: raise SystemExit(f"named-dentist: {path}: blanket promise left: {left[0]}")
    p.write_text(s, encoding="utf-8")
print("named-dentist: ok")

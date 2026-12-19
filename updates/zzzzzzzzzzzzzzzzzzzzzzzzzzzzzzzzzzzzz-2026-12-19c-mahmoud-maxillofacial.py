"""Dr. Mahmoud Atef's title, as the clinic owner stated on 19 Dec 2026: maxillofacial surgeon
(with a master's in implantology from MSA University). Replace "oral surgeon" / "جراح فم"
wording for him across Arabic and English pages, schema and llms.txt. Generic mentions of
"the surgeon" are left alone. Idempotent: no new text contains an old phrase."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
R = [
 ("جراح فم وأخصائي زراعة الأسنان", "جراح الوجه والفكين وأخصائي زراعة الأسنان"),
 ("جراح فم وأخصائي زراعة", "جراح الوجه والفكين وأخصائي زراعة"),
 ("جراح الفم وأخصائي زراعة الأسنان", "جراح الوجه والفكين وأخصائي زراعة الأسنان"),
 ("جراح الفم وأخصائي الزراعة", "جراح الوجه والفكين وأخصائي الزراعة"),
 ("جرّاح الفم", "جراح الوجه والفكين"),
 ("جراح الفم د.", "جراح الوجه والفكين د."),
 ("د. محمود عاطف، جراح فم (", "د. محمود عاطف، جراح الوجه والفكين ("),
 ("مع جراح فم", "مع جراح وجه وفكين"),
 ("| جراح فم –", "| جراح وجه وفكين –"),
 ("وجراح فم للزراعة", "وجراح وجه وفكين للزراعة"),
 ("(جراحة الفم والزراعة)", "(جراحة الوجه والفكين والزراعة)"),
 ("Dental implants for 6th of October &amp; Sheikh Zayed with an oral surgeon: X-ray bone assessment, a written plan with steps, timeline and cost, and aftercare.",
  "Dental implants in 6th of October &amp; Sheikh Zayed with a maxillofacial surgeon: X-ray bone check, a written plan with steps, timeline and cost, and aftercare."),
 ("Dental implants for 6th of October & Sheikh Zayed with an oral surgeon: X-ray bone assessment, a written plan with steps, timeline and cost, and aftercare.",
  "Dental implants in 6th of October & Sheikh Zayed with a maxillofacial surgeon: X-ray bone check, a written plan with steps, timeline and cost, and aftercare."),
 ("Wisdom tooth removal in 6th of October with oral surgeon Dr. Mahmoud Atef: X-ray first, simple or surgical extraction, local anaesthetic, written aftercare.",
  "Wisdom tooth removal in 6th of October with maxillofacial surgeon Dr. Mahmoud Atef: X-ray first, simple or surgical extraction, written aftercare."),
 ("an oral surgeon", "a maxillofacial surgeon"),
 ("Oral surgeon", "Maxillofacial surgeon"),
 ("oral surgeon", "maxillofacial surgeon"),
 ("(oral surgery and implants)", "(maxillofacial surgery and implants)"),
]
n = 0
files = list(root.glob("*.html")) + list(root.glob("en/*.html")) + [root / "llms.txt"]
for p in files:
    s = p.read_text(encoding="utf-8"); o = s
    for old, new in R:
        n += s.count(old); s = s.replace(old, new)
    if s != o: p.write_text(s, encoding="utf-8")
print(f"Mahmoud maxillofacial: {n} replaced")

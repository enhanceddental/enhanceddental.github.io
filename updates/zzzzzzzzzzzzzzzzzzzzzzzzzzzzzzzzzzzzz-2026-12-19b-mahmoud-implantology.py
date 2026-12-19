"""Dr. Mahmoud Atef: the clinic owner added on 19 Dec 2026 that his master's from MSA University
is in implantology. Name the field wherever the 19a patch added his master's (AR + EN text,
schema, llms.txt), and replace the implant price pages' "consultant in oral and maxillofacial
surgery" wording, which the owner has not confirmed, with these stated facts. Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
R = [
 ("خريج جامعة MSA 2021، ماجستير من جامعة MSA)", "خريج جامعة MSA 2021، ماجستير زراعة الأسنان من جامعة MSA)"),
 ("(MSA) 2021 · ماجستير من جامعة MSA</p>", "(MSA) 2021 · ماجستير زراعة الأسنان من جامعة MSA</p>"),
 ("MSA University graduate 2021, master&#x27;s degree from MSA University)", "MSA University graduate 2021, master&#x27;s in implantology from MSA University)"),
 ("2021 · Master&#x27;s degree, MSA University</p>", "2021 · Master&#x27;s in Implantology, MSA University</p>"),
 ('"name": "Master\'s degree", "recognizedBy": {"@type": "CollegeOrUniversity", "name": "MSA University"}',
  '"name": "Master\'s degree in Implantology", "recognizedBy": {"@type": "CollegeOrUniversity", "name": "MSA University"}'),
 ("كل عمليات الزراعة والتركيب بتتم تحت إشراف وتنفيذ استشاري جراحة الوجه والفكين.",
  "الزراعة بيعملها د. محمود عاطف، جراح فم وأخصائي زراعة الأسنان، خريج جامعة MSA 2021 وحاصل على ماجستير زراعة الأسنان من جامعة MSA."),
 ("All implant surgery and restoration is supervised and performed by a consultant in oral and maxillofacial surgery.",
  "Implants are placed by Dr. Mahmoud Atef, oral surgeon and implantologist, who graduated from MSA University in 2021 and holds a master’s in implantology from MSA University."),
 ("تُجرى جميع عمليات الزراعة والتركيب تحت إشراف وتنفيذ استشاري جراحة الوجه والفكين.",
  "الزراعة والتركيب بيعملهم د. محمود عاطف، جراح فم وأخصائي زراعة الأسنان، خريج جامعة MSA 2021 وحاصل على ماجستير زراعة الأسنان من جامعة MSA."),
 ("بإشراف استشاري جراحة الوجه والفكين.", "مع د. محمود عاطف، ماجستير زراعة الأسنان."),
 ("Led by a maxillofacial consultant.", "With Dr. Mahmoud Atef, master’s in implantology."),
]
n = 0
for p in list(root.glob("*.html")) + list(root.glob("en/*.html")):
    s = p.read_text(encoding="utf-8"); o = s
    for old, new in R:
        n += s.count(old); s = s.replace(old, new)
    if s != o: p.write_text(s, encoding="utf-8")
L = root / "llms.txt"; l = L.read_text(encoding="utf-8")
OLD_L = "master's degree from MSA University.\n"; NEW_L = "master's degree in implantology from MSA University.\n"
k = l.count(OLD_L); L.write_text(l.replace(OLD_L, NEW_L), encoding="utf-8")
print(f"Mahmoud implantology: {n} replaced, {k} llms.txt")

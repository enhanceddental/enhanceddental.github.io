"""23 Dec 2026: Dr. Mahmoud Atef's title, approved by the clinic owner. "Maxillofacial surgeon"
is replaced by "Implant dentist" until a specialist qualification is documented, and
"Teaching Staff Member at MSA University" (supplied by the owner) is added. AR + EN. Idempotent;
stops the build if the old title is still anywhere."""
import sys, re, pathlib

root = pathlib.Path(sys.argv[1])
EN_T = "Teaching Staff Member at MSA University"
AR_T = "ضمن فريق التدريس بجامعة MSA"
AMP = r"(?:&amp;|&|and)"

R = [  # (regex, replacement), most specific first
    # profile and bylines: add the teaching post
    (rf"Maxillofacial surgeon {AMP} implantologist · Graduated", f"Implant dentist · {EN_T} · Graduated"),
    (r"جراح الوجه والفكين وأخصائي زراعة الأسنان · خريج", f"طبيب زراعة الأسنان · {AR_T} · خريج"),
    (rf"maxillofacial surgeon(?: {AMP} implantologist)? \(MSA University graduate", f"implant dentist ({EN_T}, MSA University graduate"),
    (r"جراح الوجه والفكين(?: وأخصائي زراعة الأسنان)? \(خريج", f"طبيب زراعة الأسنان ({AR_T}، خريج"),
    (r"Maxillofacial surgeon & implantologist\. Graduated", f"Implant dentist. {EN_T}. Graduated"),
    # English
    (r"wisdom teeth are removed by our maxillofacial surgeon, Dr\.", "wisdom teeth are removed by Dr."),
    (r"with maxillofacial surgeon Dr\.", "with Dr."),
    (r"with a maxillofacial surgeon", "with an implant dentist"),
    (r"a maxillofacial surgeon for", "a dentist for"),
    (r"\(maxillofacial surgery and implants\)", "(implants and extractions)"),
    (rf"Our maxillofacial surgeon {AMP} implantologist", "Our implant dentist"),
    (rf"Maxillofacial surgeon {AMP} implantologist", "Implant dentist"),
    (rf"maxillofacial surgeon {AMP} implantologist", "implant dentist"),
    (r"maxillofacial surgeon", "implant dentist"),
    (r"by an experienced surgeon", "by an experienced implant dentist"),
    (r"Your surgeon", "Your dentist"),
    (r"the surgeon", "the dentist"),
    # Arabic
    (r"جراح الوجه والفكين وأخصائي الزراعة د\.", "طبيب زراعة الأسنان د."),
    (r"مع جراح الوجه والفكين د\.", "مع د."),
    (r"بيخلعها جراح الوجه والفكين د\.", "بيخلعها د."),
    (r"، مع جراح وجه وفكين وتعليمات", "، مع تعليمات"),
    (r"مع جراح وجه وفكين: أشعة قبل", "بأشعة قبل"),
    (r"\| جراح وجه وفكين – إنهانسد", "| أشعة أولًا – إنهانسد"),
    (r"مع جراح وجه وفكين", "مع طبيب زراعة الأسنان"),
    (r"وجراح وجه وفكين للزراعة", "وطبيب للزراعة"),
    (r"\(جراحة الوجه والفكين والزراعة\)", "(الزراعة وخلع الأسنان)"),
    (r"جراح الوجه والفكين وأخصائي زراعة(?: الأسنان)?", "طبيب زراعة الأسنان"),
    (r"جراح الوجه والفكين", "طبيب زراعة الأسنان"),
    (r"على يد جراح ذي خبرة", "على يد طبيب ذي خبرة"),
    (r"الجراح(?!ي|ة)", "الطبيب"),
]

n = 0
left = []
for p in list(root.rglob("*.html")) + [root / "llms.txt"]:
    s = o = p.read_text(encoding="utf-8")
    for a, b in R:
        s = re.sub(a, b, s)
    if s != o:
        p.write_text(s, encoding="utf-8"); n += 1
    if re.search(r"(?i)maxillo|جراح الوجه|جراح وجه", s):
        left.append(str(p.relative_to(root)))
if left:
    raise SystemExit(f"old title still in: {left}")
print(f"atef title: {n} files changed")

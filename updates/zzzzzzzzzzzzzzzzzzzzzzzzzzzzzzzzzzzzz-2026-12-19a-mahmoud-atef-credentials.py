"""Dr. Mahmoud Atef's credentials, as given by the clinic owner on 19 Dec 2026: graduated from
MSA University in 2021, and a master's degree from MSA University (field not stated, so none is
named). Added to the doctors pages, the "who treats you" lines, his Person schema (alumniOf,
hasCredential) and llms.txt, in Arabic and English. His title wording is left unchanged.
Idempotent: each replacement inserts text before a closing tag, so it cannot match twice."""
import sys, re, pathlib
root = pathlib.Path(sys.argv[1])
AR = " (خريج جامعة MSA 2021، ماجستير من جامعة MSA)"
EN = " (MSA University graduate 2021, master&#x27;s degree from MSA University)"
TEXT = [
 ("الطبيب المعالج: د. محمود عاطف، جراح فم وأخصائي زراعة الأسنان</a>", "الطبيب المعالج: د. محمود عاطف، جراح فم وأخصائي زراعة الأسنان" + AR + "</a>"),
 ("مين بيعالجك: د. محمود عاطف، جراح فم وأخصائي زراعة الأسنان</a>", "مين بيعالجك: د. محمود عاطف، جراح فم وأخصائي زراعة الأسنان" + AR + "</a>"),
 ("الطبيب المعالج: د. محمود عاطف، جراح فم</a>", "الطبيب المعالج: د. محمود عاطف، جراح فم" + AR + "</a>"),
 ("الطبيب المعالج: د. محمود عاطف، جراح فم</li>", "الطبيب المعالج: د. محمود عاطف، جراح فم" + AR + "</li>"),
 ("Who treats you: Dr. Mahmoud Atef, oral surgeon &amp; implantologist</a>", "Who treats you: Dr. Mahmoud Atef, oral surgeon &amp; implantologist" + EN + "</a>"),
 ("Your dentist: Dr. Mahmoud Atef, oral surgeon &amp; implantologist</a>", "Your dentist: Dr. Mahmoud Atef, oral surgeon &amp; implantologist" + EN + "</a>"),
 ("Who treats you: Dr. Mahmoud Atef, oral surgeon</a>", "Who treats you: Dr. Mahmoud Atef, oral surgeon" + EN + "</a>"),
 ("Your dentist: Dr. Mahmoud Atef, oral surgeon</li>", "Your dentist: Dr. Mahmoud Atef, oral surgeon" + EN + "</li>"),
 ('<h3>د. محمود عاطف<small lang="en">Dr. Mahmoud Atef</small></h3><div><p>جراح فم وأخصائي زراعة الأسنان</p>',
  '<h3>د. محمود عاطف<small lang="en">Dr. Mahmoud Atef</small></h3><div><p>جراح فم وأخصائي زراعة الأسنان · خريج جامعة أكتوبر للعلوم الحديثة والآداب (MSA) 2021 · ماجستير من جامعة MSA</p>'),
 ('<h3>Dr. Mahmoud Atef<small lang="ar">د. محمود عاطف</small></h3><div><p>Oral surgeon &amp; implantologist</p>',
  '<h3>Dr. Mahmoud Atef<small lang="ar">د. محمود عاطف</small></h3><div><p>Oral surgeon &amp; implantologist · Graduated from MSA University, 2021 · Master&#x27;s degree, MSA University</p>'),
]
SCHEMA_RE = re.compile(r'("@id": "https://enhanceddentalclinic\.com/#dr-mahmoud-atef", "name": "[^"]*", "alternateName": "[^"]*", "jobTitle": "[^"]*", "worksFor": \{"@id": "https://enhanceddentalclinic\.com/#clinic"\})(?!, "alumniOf")')
SCHEMA_ADD = (', "alumniOf": {"@type": "CollegeOrUniversity", "name": "MSA University", '
              '"alternateName": "جامعة أكتوبر للعلوم الحديثة والآداب"}, "hasCredential": '
              '[{"@type": "EducationalOccupationalCredential", "credentialCategory": "degree", '
              '"name": "Master\'s degree", "recognizedBy": {"@type": "CollegeOrUniversity", "name": "MSA University"}}]')
t = s_n = 0
for p in list(root.glob("*.html")) + list(root.glob("en/*.html")):
    s = p.read_text(encoding="utf-8"); o = s
    for old, new in TEXT:
        t += s.count(old); s = s.replace(old, new)
    s, k = SCHEMA_RE.subn(lambda m: m.group(1) + SCHEMA_ADD, s); s_n += k
    if s != o: p.write_text(s, encoding="utf-8")
L = root / "llms.txt"; l = L.read_text(encoding="utf-8")
OLD_L = "- Dr. Mahmoud Atef: Oral surgeon & implantologist\n"
NEW_L = "- Dr. Mahmoud Atef: Oral surgeon & implantologist. Graduated from MSA University (2021); master's degree from MSA University.\n"
ll = l.count(OLD_L); L.write_text(l.replace(OLD_L, NEW_L), encoding="utf-8")
print(f"Mahmoud Atef credentials: {t} text, {s_n} schema, {ll} llms.txt")

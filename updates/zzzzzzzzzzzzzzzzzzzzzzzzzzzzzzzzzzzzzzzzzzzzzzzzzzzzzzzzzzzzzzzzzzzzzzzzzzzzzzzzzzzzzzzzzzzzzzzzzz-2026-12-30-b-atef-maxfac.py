"""30 Dec 2026, owner's correction: Dr. Mahmoud Atef's master's degree is in maxillofacial surgery, not implantology,
and the title is maxillofacial surgeon. Replaces it in every page, structured data and llms.txt, in all languages.
Idempotent; stops the build if a page still names implantology as the degree."""
import sys, re, pathlib

root = pathlib.Path(sys.argv[1])
A = r"(?:'|&#x27;|’|&#39;)"
RULES = [(re.compile(p), r) for p, r in (
    # two search descriptions, kept under 160 characters
    (r"maxillofacial surgeon with a master(?:'|&#x27;|’)s in implantology \(MSA\), at Enhanced Dental Clinic", "maxillofacial surgeon (MSA master&#x27;s), Enhanced Dental Clinic"),
    (r"Implant dentist in 6th of October near Sheikh Zayed: Dr\. Mahmoud Atef, master(?:'|&#x27;|’)s in implantology \(MSA University\)\.", "Implant dentist near Sheikh Zayed, 6th of October: Dr. Mahmoud Atef, maxillofacial surgeon."),
    (rf"([Mm]aster{A}s(?: degree)? in )implantology", r"\1maxillofacial surgery"),
    (rf"([Mm]aster{A}s(?: degree)? in )Implantology", r"\1Maxillofacial Surgery"),
    (rf"qualification in implantology", "qualification in implant surgery"),
    ("ماجستير زراعة الأسنان", "ماجستير جراحة الوجه والفكين"),
    ("Master in Implantologie", "Master in Kiefer- und Gesichtschirurgie"),
    ("máster en Implantología", "máster en Cirugía Maxilofacial"),
    ("магистр имплантологии", "магистр челюстно-лицевой хирургии"),
    ("इम्प्लांटोलॉजी में मास्टर्स", "मैक्सिलोफ़ेशियल सर्जरी में मास्टर्स"),
    ("种植学硕士", "口腔颌面外科硕士"),
    # the title beside the name
    (r"Our implant dentist: Dr\. Mahmoud Atef", "Our maxillofacial surgeon: Dr. Mahmoud Atef"),
    (r"Dr\. Mahmoud Atef is the implant dentist at Enhanced", "Dr. Mahmoud Atef is the maxillofacial surgeon who places implants at Enhanced"),
    (r'"jobTitle": "Implant dentist"', '"jobTitle": "Maxillofacial surgeon"'),
    (r"Dr\. Mahmoud Atef, implant dentist", "Dr. Mahmoud Atef, maxillofacial surgeon"),
    ("دكتور زراعة الأسنان: د. محمود عاطف", "جراح الوجه والفكين: د. محمود عاطف"),
    ("د. محمود عاطف طبيب زراعة الأسنان في إنهانسد", "د. محمود عاطف جراح وجه وفكين يتولى زراعة الأسنان في إنهانسد"),
)]
LEFT = re.compile(rf"[Mm]aster(?:{A}s)?(?: degree)? in [Ii]mplantolog|ماجستير زراعة|Implantologie \(MSA|Implantología \(MSA|магистр имплант|种植学硕士")
changed = 0
for p in root.rglob("*"):
    if p.suffix not in (".html", ".txt"): continue
    s = old = p.read_text(encoding="utf-8")
    for pat, rep in RULES: s = pat.sub(rep, s)
    m = LEFT.search(s)
    if m: raise SystemExit(f"atef: {p.relative_to(root)} still says {s[max(0, m.start()-60):m.end()+40]!r}")
    if s != old: p.write_text(s, encoding="utf-8"); changed += 1
print(f"Dr. Atef maxillofacial: {changed} files changed")

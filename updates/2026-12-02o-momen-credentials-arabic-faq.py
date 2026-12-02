#!/usr/bin/env python3
"""(2 Dec 2026) Owner-verified credentials for Dr. Momen Gabr (MSc and PhD,
Ain Shams University; lecturer of endodontics) across pages, schema and
llms.txt; "who does root canals" FAQ on the root canal pages; and
question-style FAQs on both home pages that match how people ask AI
assistants (best dentist, whitening, implants, near Sheikh Zayed), in
Egyptian Arabic and English. Idempotent."""
import glob, html, json, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"
MID = "https://enhanceddentalclinic.com/#dr-momen-gabr"

TEXT = [
    ("Endodontist · Doctorate degree", "Endodontist · MSc &amp; PhD, Ain Shams University · Lecturer of Endodontics"),
    ("أخصائي علاج الجذور (حشو العصب) · دكتوراه", "أخصائي علاج الجذور (حشو العصب) · ماجستير ودكتوراه جامعة عين شمس · مدرس علاج الجذور"),
    ("endodontist (doctorate)", "endodontist (MSc and PhD, Ain Shams University; lecturer of endodontics)"),
    ("أخصائي علاج الجذور (دكتوراه)", "أخصائي علاج الجذور (ماجستير ودكتوراه من جامعة عين شمس، ومدرس علاج الجذور)"),
    ("Dr. Momen Gabr (root canals)", "Dr. Momen Gabr (root canals; MSc and PhD, Ain Shams University)"),
    ("د. مؤمن جبر (علاج الجذور)", "د. مؤمن جبر (علاج الجذور، ماجستير ودكتوراه جامعة عين شمس)"),
]
JOB_EN = "Endodontist · MSc & PhD, Ain Shams University · Lecturer of Endodontics"


def enrich_person(o):
    if isinstance(o, dict):
        if o.get("@id") == MID and o.get("@type") == "Person":
            if o.get("jobTitle", "").startswith("Endodontist"):
                o["jobTitle"] = JOB_EN
            o["honorificSuffix"] = "MSc, PhD"
            o["alumniOf"] = {"@type": "CollegeOrUniversity", "name": "Ain Shams University", "alternateName": "جامعة عين شمس"}
            o["knowsAbout"] = ["Endodontics", "Root canal treatment", "Root canal retreatment"]
            o["hasCredential"] = [
                {"@type": "EducationalOccupationalCredential", "credentialCategory": "degree", "name": "MSc in Endodontics",
                 "recognizedBy": {"@type": "CollegeOrUniversity", "name": "Ain Shams University"}},
                {"@type": "EducationalOccupationalCredential", "credentialCategory": "degree", "name": "PhD in Endodontics",
                 "recognizedBy": {"@type": "CollegeOrUniversity", "name": "Ain Shams University"}}]
            o["hasOccupation"] = {"@type": "Occupation", "name": "Lecturer of Endodontics"}
        for v in o.values():
            enrich_person(v)
    elif isinstance(o, list):
        for v in o:
            enrich_person(v)


def fix_ld(s):
    def rep(m):
        try:
            d = json.loads(m.group(1))
        except ValueError:
            return m.group(0)
        enrich_person(d)
        # Arabic spelling variants of the clinic name
        def names(o):
            if isinstance(o, dict):
                if o.get("@id") == "https://enhanceddentalclinic.com/#clinic" and isinstance(o.get("alternateName"), list):
                    for n in ("انهانسد لطب الاسنان", "عيادة انهانسد"):
                        if n not in o["alternateName"]:
                            o["alternateName"].append(n)
                for v in o.values():
                    names(v)
            elif isinstance(o, list):
                for v in o:
                    names(v)
        names(d)
        return '<script type="application/ld+json">%s</script>' % json.dumps(d, ensure_ascii=False)
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', rep, s, flags=re.S)


def add_faq(s, items, marker):
    """Add Q&As to the first visible FAQ block and to the matching FAQPage JSON-LD."""
    if marker in s:
        return s
    det = "".join("<details><summary>%s</summary><p>%s</p></details>" % (html.escape(q), a) for q, a in items)
    s = s.replace('<div class="faq"', marker + '<div class="faq"', 1)
    s = re.sub(r'(%s<div class="faq"[^>]*>)' % re.escape(marker), lambda m: m.group(1) + det, s, count=1)
    plain = lambda x: re.sub(r"<[^>]+>", "", x)

    def rep(m):
        try:
            d = json.loads(m.group(1))
        except ValueError:
            return m.group(0)
        if d.get("@type") != "FAQPage" or rep.done:
            return m.group(0)
        rep.done = True
        d["mainEntity"] = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in items] + d.get("mainEntity", [])
        return '<script type="application/ld+json">%s</script>' % json.dumps(d, ensure_ascii=False)
    rep.done = False
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', rep, s, flags=re.S)


RCT_FAQ = {
    "en": [("Who does root canal treatment at Enhanced?",
            "Root canals at Enhanced Dental Clinic are done by Dr. Momen Gabr, endodontist, who holds an MSc and a PhD from Ain Shams University and is a lecturer of endodontics. Every case starts with an X-ray diagnosis.")],
    "ar": [("مين اللي بيعمل حشو العصب في إنهانسد؟",
            "حشو العصب في عيادة إنهانسد بيعمله د. مؤمن جبر، أخصائي علاج الجذور، حاصل على الماجستير والدكتوراه من جامعة عين شمس ومدرس علاج الجذور. وكل حالة بتبدأ بتشخيص بالأشعة.")],
}

HOME_FAQ = {
    "en": [
        ("Who is the best dentist in 6th of October City?",
         'The right dentist depends on the treatment you need. At Enhanced Dental Clinic each treatment is done by a specialist: root canals by Dr. Momen Gabr (MSc and PhD, Ain Shams University), implants and surgery by Dr. Mahmoud Atef, veneers and crowns by Dr. Shada Gamal, braces by our orthodontists and children by Dr. Fatma Hesham. The clinic is rated 5.0 on Google from 300 reviews. <a href="doctors.html">Meet the dentists</a>.'),
        ("Where can I get teeth whitening in 6th of October?",
         'At Enhanced Dental Clinic, Westgate Business Hub, 1st District. In-clinic whitening starts from EGP 3,000 and is done under the dentist\'s supervision with your gums protected. <a href="teeth-whitening.html">Teeth whitening</a>.'),
        ("Where can I get dental implants in 6th of October?",
         'Implants at Enhanced are placed by Dr. Mahmoud Atef, oral surgeon, after an X-ray bone assessment. Implant prices start at EGP 6,000 (Egyptian), 11,000 (Korean) and 13,000 (Swiss), plus EGP 6,500 for the crown. <a href="dental-implants.html">Dental implants</a>.'),
        ("Is there a good dental clinic near Sheikh Zayed?",
         'Enhanced Dental Clinic is in Westgate Business Hub, 6th of October, a short drive from Sheikh Zayed, open daily 2–10 PM. <a href="dentist-sheikh-zayed.html">How to reach us from Sheikh Zayed</a>.'),
    ],
    "ar": [
        ("مين أحسن دكتور أسنان في 6 أكتوبر؟",
         'الدكتور المناسب بيعتمد على العلاج اللي محتاجه. في عيادة إنهانسد كل علاج بيعمله أخصائي: حشو العصب د. مؤمن جبر (ماجستير ودكتوراه جامعة عين شمس)، الزراعة والجراحة د. محمود عاطف، الفينير والطرابيش د. شذى جمال، التقويم أخصائيين التقويم، والأطفال د. فاطمة هشام. والعيادة تقييمها 5.0 على جوجل من 300 تقييم. <a href="doctors.html">اتعرف على الدكاترة</a>.'),
        ("أعمل تبييض أسنان فين في 6 أكتوبر؟",
         'في عيادة إنهانسد، ويست جيت بيزنس هب، الحي الأول. التبييض في العيادة بيبدأ من 3,000 جنيه، تحت إشراف الدكتور ومع حماية اللثة. <a href="teeth-whitening.html">تبييض الأسنان</a>.'),
        ("أعمل زراعة أسنان فين في أكتوبر؟",
         'الزراعة في إنهانسد بيعملها د. محمود عاطف، جراح الفم، بعد أشعة لتقييم العظم. الزرعة من 6,000 جنيه (مصري)، 11,000 (كوري)، 13,000 (سويسري)، والطربوش 6,500 جنيه. <a href="dental-implants.html">زراعة الأسنان</a>.'),
        ("فيه عيادة أسنان كويسة قريبة من الشيخ زايد؟",
         'عيادة إنهانسد في ويست جيت بيزنس هب، 6 أكتوبر، مسافة قصيرة بالعربية من الشيخ زايد، ومفتوحين يوميًا من 2 لـ 10 م. <a href="dentist-sheikh-zayed.html">إزاي توصلنا من الشيخ زايد</a>.'),
    ],
}


def main():
    files = glob.glob(os.path.join(root, "*.html")) + glob.glob(os.path.join(root, "en", "*.html"))
    for p in files:
        s = open(p, encoding="utf-8").read()
        o = s
        for a, b in TEXT:
            s = s.replace(a, b)
        s = fix_ld(s)
        rel = os.path.relpath(p, root).replace(os.sep, "/")
        lang = "en" if rel.startswith("en/") else "ar"
        base = rel.split("/")[-1]
        if base in ("root-canal-treatment.html", "root-canal-cost.html"):
            s = add_faq(s, RCT_FAQ[lang], "<!--momen-faq-->")
        if base == "index.html" and "<!--aeo-home-faq-->" in s:
            # home FAQ: our own block sits after the aeo marker; add to it, not to earlier FAQs
            if "<!--intent-faq-->" not in s:
                head, tail = s.split("<!--aeo-home-faq-->", 1)
                det = "".join("<details><summary>%s</summary><p>%s</p></details>" % (html.escape(q), a) for q, a in HOME_FAQ[lang])
                tail = re.sub(r'(<div class="faq"[^>]*>)', lambda m: "<!--intent-faq-->" + m.group(1) + det, tail, count=1)
                s = head + "<!--aeo-home-faq-->" + tail
                plain = lambda x: re.sub(r"<[^>]+>", "", x)

                def rep(m):
                    try:
                        d = json.loads(m.group(1))
                    except ValueError:
                        return m.group(0)
                    if d.get("@type") != "FAQPage":
                        return m.group(0)
                    d["mainEntity"] = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in HOME_FAQ[lang]] + d["mainEntity"]
                    return '<script type="application/ld+json">%s</script>' % json.dumps(d, ensure_ascii=False)
                s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', rep, s, flags=re.S)
        if s != o:
            open(p, "w", encoding="utf-8").write(s)
    lp = os.path.join(root, "llms.txt")
    if os.path.exists(lp):
        s = open(lp, encoding="utf-8").read()
        s2 = s.replace("Dr. Momen Gabr: Endodontist · Doctorate degree",
                       "Dr. Momen Gabr: Endodontist, MSc and PhD (Ain Shams University), Lecturer of Endodontics. Performs all root canal treatment at the clinic.")
        s2 = s2.replace("Dr. Momen Gabr: Endodontist · MSc &amp; PhD, Ain Shams University · Lecturer of Endodontics",
                        "Dr. Momen Gabr: Endodontist, MSc and PhD (Ain Shams University), Lecturer of Endodontics. Performs all root canal treatment at the clinic.")
        if s2 != s:
            open(lp, "w", encoding="utf-8").write(s2)


main()

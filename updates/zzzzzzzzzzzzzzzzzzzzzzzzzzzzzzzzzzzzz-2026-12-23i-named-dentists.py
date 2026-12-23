"""23 Dec 2026: live ChatGPT tests named clinics by dentist, qualification and area for the Sheikh Zayed
implant, Saudi and tourist questions. State our published facts the same way: who treats, what they hold,
and where the clinic is (near Sheikh Zayed, not in it). AR + EN. Idempotent; stops on a missing anchor."""
import sys, json, pathlib

root = pathlib.Path(sys.argv[1])
GOLD = 'style="color:var(--gold)"'
IMP = "implant-dentist-6th-of-october.html"
done = 0


def edit(path, pairs, faq=None, link=None):
    global done
    p = root / path; s = o = p.read_text(encoding="utf-8")
    for old, new in pairs:
        if new in s: continue
        if old not in s: raise SystemExit(f"{path}: not found: {old[:80]!r}")
        s = s.replace(old, new)
    if faq and f"<summary>{faq[0]}</summary>" not in s:
        q, a = faq
        i = s.find('<div class="faq">'); k = s.find('"mainEntity": [')
        if min(i, k) < 0: raise SystemExit(f"{path}: FAQ not found")
        item = json.dumps({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}, ensure_ascii=False)
        for pos, add in sorted([(i + 17, f"<details><summary>{q}</summary><p>{a}</p></details>"), (k + 15, item + ", ")], reverse=True):
            s = s[:pos] + add + s[pos:]
    if link and f'href="{IMP}"' not in s:
        i = s.rfind("<h2", 0, s.find('<div class="faq">'))
        if i < 0: raise SystemExit(f"{path}: heading not found")
        s = s[:i] + f'<p><a href="{IMP}" {GOLD}>{link}</a></p>' + s[i:]
    if s != o: p.write_text(s, encoding="utf-8"); done += 1


# implant dentist page: say how near Sheikh Zayed is
edit(IMP, [
    ("دكتور زراعة أسنان في 6 أكتوبر | د. محمود عاطف – إنهانسد", "دكتور زراعة أسنان قريب من الشيخ زايد | د. محمود عاطف، 6 أكتوبر"),
    ('<h1 class="display h1">دكتور زراعة أسنان في 6 أكتوبر</h1>', '<h1 class="display h1">دكتور زراعة أسنان في 6 أكتوبر، قريب من الشيخ زايد</h1>'),
    ("باختصار: زراعة الأسنان في عيادة إنهانسد في 6 أكتوبر بيعملها", "باختصار: زراعة الأسنان في عيادة إنهانسد في 6 أكتوبر، على مسافة قصيرة بالعربية من الشيخ زايد، بيعملها")])
edit("en/" + IMP, [
    ("Implant Dentist in 6th of October | Dr. Mahmoud Atef", "Implant Dentist near Sheikh Zayed, 6th of October | Dr. Atef"),
    ('<h1 class="display h1">Implant Dentist in 6th of October</h1>', '<h1 class="display h1">Implant Dentist in 6th of October, near Sheikh Zayed</h1>'),
    ("Enhanced Dental Clinic in 6th of October are placed by", "Enhanced Dental Clinic in 6th of October, a short drive from Sheikh Zayed, are placed by")])

# Sheikh Zayed page: implants
edit("dentist-sheikh-zayed.html", [], (
    "مين بيعمل زراعة أسنان قريب من الشيخ زايد؟",
    "في إنهانسد بيعمل الزراعة د. محمود عاطف، طبيب زراعة الأسنان، حاصل على ماجستير زراعة الأسنان من جامعة MSA وضمن فريق التدريس فيها. العيادة في 6 أكتوبر، على مسافة قصيرة بالعربية من الشيخ زايد. الزرعة من 6,000 جنيه، أو 12,500 مع تاج الزيركون الألماني."),
    "دكتور زراعة الأسنان: د. محمود عاطف")
edit("en/dentist-sheikh-zayed.html", [], (
    "Who places dental implants near Sheikh Zayed?",
    "At Enhanced, implants are placed by Dr. Mahmoud Atef, implant dentist, with a master's in implantology from MSA University, where Dr. Atef is also a Teaching Staff Member. The clinic is in 6th of October, a short drive from Sheikh Zayed. An implant starts from EGP 6,000, or EGP 12,500 with a German zirconia crown."),
    "Our implant dentist: Dr. Mahmoud Atef")

# Gulf patients: name the dentist and the qualification
edit("dental-treatment-egypt-gulf-faq.html", [
    ("علاج الأسنان في مصر للقادمين من الخليج: أسئلة شائعة | إنهانسد", "زراعة وعلاج الأسنان في مصر للسعوديين والخليجيين | إنهانسد"),
    ("يقوم بالزراعة د. محمود عاطف، ولدينا", "يقوم بالزراعة د. محمود عاطف، طبيب زراعة الأسنان، الحاصل على ماجستير زراعة الأسنان من جامعة MSA وعضو فريق التدريس فيها. ولدينا")],
    link="من يقوم بزراعة الأسنان؟ د. محمود عاطف")
edit("en/dental-treatment-egypt-gulf-faq.html", [
    ("Dental Treatment in Egypt for Gulf Patients: FAQs | Enhanced", "Dental Implants &amp; Veneers in Egypt for Gulf Patients | Enhanced"),
    ("Dr. Mahmoud Atef places the implants, and we offer", "Dr. Mahmoud Atef places the implants. Dr. Atef is an implant dentist with a master's in implantology from MSA University and a Teaching Staff Member there. We offer")],
    link="Who places the implants? Dr. Mahmoud Atef")

# tourists
edit("dental-care-for-visitors-to-egypt.html", [
    ("علاج الأسنان في إجازتك في مصر | إنهانسد 6 أكتوبر", "دكتور أسنان للسياح والزوار في القاهرة الكبرى | إنهانسد 6 أكتوبر"),
    ("عيادتنا في 6 أكتوبر بالقاهرة الكبرى، وبنتكلم عربي وإنجليزي. الكشف", "عيادتنا في 6 أكتوبر بالقاهرة الكبرى، وبنتكلم عربي وإنجليزي. حشو العصب مع د. مؤمن جبر، أخصائي علاج الجذور (ماجستير ودكتوراه من جامعة عين شمس)، والزراعة مع د. محمود عاطف (ماجستير زراعة الأسنان من جامعة MSA). الكشف")],
    link="دكتور زراعة الأسنان: د. محمود عاطف")
edit("en/dental-care-for-visitors-to-egypt.html", [
    ("Dental Care for Visitors to Egypt | Enhanced, 6th of October", "Dentist for Tourists in Greater Cairo | Enhanced, 6th of October"),
    ("and we speak English and Arabic. You have", "and we speak English and Arabic. Root canals are done by Dr. Momen Gabr, endodontist (master's and PhD, Ain Shams University), and implants by Dr. Mahmoud Atef (master's in implantology, MSA University). You have")],
    link="Our implant dentist: Dr. Mahmoud Atef")

print(f"named dentists: {done} files changed")

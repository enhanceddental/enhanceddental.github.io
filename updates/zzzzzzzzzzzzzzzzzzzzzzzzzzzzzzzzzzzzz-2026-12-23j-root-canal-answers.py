"""23 Dec 2026: the Sheikh Zayed, Gulf and visitor pages did not say who does root canals (a priority service).
Add named answers from facts already published on the site. AR + EN. Idempotent; stops on a missing anchor."""
import sys, json, pathlib

root = pathlib.Path(sys.argv[1])
GOLD = 'style="color:var(--gold)"'
ENDO = "endodontist-6th-of-october.html"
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
    if link and f'href="{ENDO}"' not in s:
        i = s.rfind("<h2", 0, s.find('<div class="faq">'))
        if i < 0: raise SystemExit(f"{path}: heading not found")
        s = s[:i] + f'<p><a href="{ENDO}" {GOLD}>{link}</a></p>' + s[i:]
    if s != o: p.write_text(s, encoding="utf-8"); done += 1


# Sheikh Zayed: root canals and veneers
edit("dentist-sheikh-zayed.html", [], (
    "محتاج فينير وأنا ساكن في الشيخ زايد، أعمل إيه؟",
    "الفينير في إنهانسد مع د. شذى جمال (التركيبات والتجميل)، بسعر 5,000 جنيه للسنة، إيماكس أو كومبوزيت. فينير الإيماكس غالبًا بيحتاج زيارتين لتلاتة. العيادة في 6 أكتوبر، على مسافة قصيرة بالعربية من الشيخ زايد. الخطة النهائية بعد الكشف."))
edit("dentist-sheikh-zayed.html", [], (
    "مين بيعمل حشو العصب قريب من الشيخ زايد؟",
    "في إنهانسد بيعمل حشو العصب د. مؤمن جبر، أخصائي علاج الجذور، حاصل على الماجستير والدكتوراه من جامعة عين شمس ومدرس علاج الجذور. العيادة في 6 أكتوبر، على مسافة قصيرة بالعربية من الشيخ زايد. السعر من 3,000 جنيه، والسعر النهائي مكتوب بعد الأشعة."),
    "دكتور علاج الجذور: د. مؤمن جبر")
edit("en/dentist-sheikh-zayed.html", [], (
    "I live in Sheikh Zayed and want veneers. What does Enhanced offer?",
    "Veneers at Enhanced are done with Dr. Shada Gamal (crowns and cosmetic dentistry) and cost EGP 5,000 per tooth, in E.max or composite. E.max veneers usually take two to three visits. The clinic is in 6th of October, a short drive from Sheikh Zayed. The final plan is made after an examination."))
edit("en/dentist-sheikh-zayed.html", [], (
    "Who does root canals near Sheikh Zayed?",
    "At Enhanced, root canals are done by Dr. Momen Gabr, endodontist, who holds an MSc and a PhD from Ain Shams University and is a lecturer of endodontics. The clinic is in 6th of October, a short drive from Sheikh Zayed. Treatment starts from EGP 3,000, and you get the final price in writing after the X-ray."),
    "Our endodontist: Dr. Momen Gabr")

# Gulf patients: root canals
edit("dental-treatment-egypt-gulf-faq.html", [], (
    "أنا مقيم في السعودية وأحتاج إلى علاج عصب في مصر. ماذا تقدم إنهانسد؟",
    "يقوم بعلاج العصب د. مؤمن جبر، أخصائي علاج الجذور، الحاصل على الماجستير والدكتوراه من جامعة عين شمس ومدرس علاج الجذور. تبدأ التكلفة من 3,000 جنيه، والتاج بعد العلاج له سعر منفصل. قد يكفي موعد واحد أو أكثر حسب القنوات ووجود التهاب. أرسل الأشعة ومواعيد سفرك على واتساب قبل الحجز. إذا كان الألم شديدًا فلا تنتظر السفر، وراجع طبيب أسنان قريبًا منك."),
    "من يقوم بعلاج العصب؟ د. مؤمن جبر")
edit("en/dental-treatment-egypt-gulf-faq.html", [], (
    "I live in Saudi Arabia and need a root canal in Egypt. What does Enhanced offer?",
    "Root canals are done by Dr. Momen Gabr, endodontist, who holds an MSc and a PhD from Ain Shams University and is a lecturer of endodontics. The cost starts from EGP 3,000, and a crown afterwards is priced separately. It can take one visit or more, depending on the canals and any infection. Send your X-ray and travel dates on WhatsApp before you book. If the pain is severe, do not wait for the trip. See a dentist near you."),
    "Who does root canals? Dr. Momen Gabr")

# visitors and English speakers
edit("dental-care-for-visitors-to-egypt.html", [], link="دكتور علاج الجذور: د. مؤمن جبر")
edit("en/dental-care-for-visitors-to-egypt.html", [], link="Our endodontist: Dr. Momen Gabr")
edit("en/english-speaking-dentist-6th-of-october.html", [], (
    "Who are the dentists for root canals, implants and veneers?",
    "Dr. Momen Gabr, endodontist (MSc and PhD, Ain Shams University), does root canals. Dr. Mahmoud Atef, implant dentist (master's in implantology, MSA University), places implants. Dr. Shada Gamal works on veneers, crowns and cosmetic dentistry. We see patients in English and Arabic."),
    "Our endodontist: Dr. Momen Gabr")

print(f"root canal answers: {done} files changed")

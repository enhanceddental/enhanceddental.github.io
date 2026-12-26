"""26 Dec 2026: ChatGPT names the clinic first for whitening in 6th of October and implant prices in Egypt, but not for
"best ... in Cairo". The implant and whitening pages now answer that question: where the clinic is within Greater Cairo and
the points patients compare, with this clinic's own facts. Facts already on the website only. AR + EN. Idempotent."""
import sys, re, json, pathlib

root = pathlib.Path(sys.argv[1])
DAY = "2026-12-26"
G = 'style="color:var(--gold)"'
PAGES = {
    "en/dental-implants.html": {
        "title": ("Dental Implants in 6th of October | Enhanced Dental", "Dental Implants in 6th of October, Greater Cairo | Enhanced"),
        "before": "<h2>Visiting the clinic</h2>",
        "h2": "Comparing dental implant clinics in Cairo",
        "intro": "We are in 6th of October City, Giza, on the west side of Greater Cairo next to Sheikh Zayed. Wherever you are treated, ask these questions first. These are our answers:",
        "items": [
            ("Who places the implant?", f'Dr. Mahmoud Atef, who has a master\'s in implantology from MSA University and is a Teaching Staff Member there. <a href="implant-dentist-6th-of-october.html" {G}>About the implant dentist</a>.'),
            ("Is the bone checked first?", f'Yes. You have an examination and X-ray, and a 3D scan when the case needs it. <a href="bone-grafting-for-implants.html" {G}>When a 3D scan is needed</a>.'),
            ("Which implant systems?", "DUAL (Egyptian), Neobiotech IS-III (Korean), ROOTT and Straumann (Swiss)."),
            ("Does the price include the crown?", f'We publish both. One tooth with its German zirconia crown is EGP 12,500, 17,500, 19,500 or 31,500, in the same order. A bone graft, if needed, is extra. <a href="dental-implant-cost.html" {G}>Full implant prices</a>.'),
            ("Is the plan in writing?", "Yes. You get the steps, the timeline and the cost before you decide."),
        ],
        "q": "Where can I get dental implants in Cairo?",
        "a": "Enhanced Dental Clinic places implants in 6th of October City, on the west side of Greater Cairo next to Sheikh Zayed. Dr. Mahmoud Atef places them. One tooth with its crown costs EGP 12,500 to 31,500 depending on the implant system. The examination with X-ray is EGP 500, and you get a written plan before you decide.",
        "upd": "Last updated: 26 December 2026",
    },
    "dental-implants.html": {
        "title": ("زراعة الأسنان في 6 أكتوبر | إنهانسد", "زراعة الأسنان في 6 أكتوبر، القاهرة الكبرى | إنهانسد"),
        "before": "<h2>زيارتك للعيادة</h2>",
        "h2": "بتقارن بين عيادات زراعة الأسنان في القاهرة؟",
        "intro": "عيادتنا في مدينة 6 أكتوبر بالجيزة، غرب القاهرة الكبرى وبجوار الشيخ زايد. اسأل الأسئلة دي في أي عيادة قبل ما تقرر، ودي إجاباتنا:",
        "items": [
            ("مين هيعمل الزراعة؟", f'د. محمود عاطف، الحاصل على ماجستير زراعة الأسنان من جامعة MSA وضمن فريق التدريس فيها. <a href="implant-dentist-6th-of-october.html" {G}>اعرف أكتر عن طبيب الزراعة</a>.'),
            ("هل العظم بيتفحص الأول؟", f'أيوه، بكشف وأشعة، وأشعة ثلاثية الأبعاد لو الحالة محتاجة. <a href="bone-grafting-for-implants.html" {G}>إمتى تحتاج أشعة ثلاثية الأبعاد</a>.'),
            ("إيه أنظمة الزراعة؟", "دوال DUAL المصرية، ونيوبايوتك Neobiotech IS-III الكورية، وروت ROOTT وستراومان Straumann السويسريتين."),
            ("السعر شامل التاج؟", f'بنعلن السعرين. السن الواحدة بتاج الزيركون الألماني بـ 12,500 أو 17,500 أو 19,500 أو 31,500 جنيه بنفس الترتيب، وترقيع العظم بحساب منفصل لو احتجته. <a href="dental-implant-cost.html" {G}>كل أسعار الزراعة</a>.'),
            ("الخطة مكتوبة؟", "أيوه، الخطوات والمدة والتكلفة قبل ما تقرر."),
        ],
        "q": "أعمل زراعة أسنان فين في القاهرة؟",
        "a": "عيادة إنهانسد بتعمل زراعة الأسنان في مدينة 6 أكتوبر، غرب القاهرة الكبرى وبجوار الشيخ زايد، مع د. محمود عاطف. السن الواحدة بالتاج من 12,500 إلى 31,500 جنيه حسب نظام الزراعة، والكشف مع الأشعة 500 جنيه، والخطة مكتوبة قبل ما تقرر.",
        "upd": "آخر تحديث: 26 ديسمبر 2026",
    },
    "en/teeth-whitening.html": {
        "before": "<h2>Visiting the clinic</h2>",
        "h2": "Comparing teeth whitening in Cairo",
        "intro": "We are in 6th of October City, Giza, on the west side of Greater Cairo next to Sheikh Zayed. Before you book whitening anywhere, ask these questions. These are our answers:",
        "items": [
            ("Who supervises it?", "A dentist checks your teeth and gums first and monitors every cycle."),
            ("Which method?", "In-clinic professional gel, applied in cycles and activated with a laser, with your gums covered."),
            ("What does the price cover?", f'From EGP 3,000, including the check of your teeth and gums, gum protection and aftercare advice. Scaling, if you need it, is EGP 700 to 1,000. <a href="whitening-cost.html" {G}>Whitening price details</a>.'),
            ("Can you see real results?", f'Yes. Our cases are shown with the patient\'s permission. <a href="gallery.html" {G}>See the gallery</a>.'),
        ],
        "q": "Where can I get my teeth whitened in Cairo?",
        "a": "Enhanced Dental Clinic offers in-clinic laser whitening in 6th of October City, on the west side of Greater Cairo next to Sheikh Zayed. It starts from EGP 3,000, a dentist supervises it, and it usually takes one session. We are open Saturday to Thursday, 2 PM to 10 PM.",
        "upd": "Last updated: 26 December 2026",
    },
    "teeth-whitening.html": {
        "before": "<h2>زيارتك للعيادة</h2>",
        "h2": "بتقارن أماكن تبييض الأسنان في القاهرة؟",
        "intro": "عيادتنا في مدينة 6 أكتوبر بالجيزة، غرب القاهرة الكبرى وبجوار الشيخ زايد. اسأل الأسئلة دي قبل ما تحجز في أي مكان، ودي إجاباتنا:",
        "items": [
            ("مين بيتابع الجلسة؟", "دكتور أسنان بيكشف على السنان واللثة الأول وبيتابع كل مرحلة."),
            ("إيه الطريقة؟", "مادة تبييض طبية في العيادة على مراحل وبتتنشط بالليزر، مع تغطية اللثة."),
            ("السعر شامل إيه؟", f'من 3,000 جنيه، شامل الكشف السريع على السنان واللثة وحماية اللثة وتعليمات العناية. وتنظيف الجير لو محتاجه من 700 لـ 1,000 جنيه. <a href="whitening-cost.html" {G}>تفاصيل سعر التبييض</a>.'),
            ("فيه نتائج حقيقية أشوفها؟", f'أيوه، حالاتنا معروضة بموافقة المرضى. <a href="gallery.html" {G}>شوف المعرض</a>.'),
        ],
        "q": "أعمل تبييض أسنان فين في القاهرة؟",
        "a": "عيادة إنهانسد بتعمل تبييض الأسنان بالليزر في مدينة 6 أكتوبر، غرب القاهرة الكبرى وبجوار الشيخ زايد. بيبدأ من 3,000 جنيه تحت إشراف دكتور، وغالبًا جلسة واحدة. مفتوحين من السبت للخميس من 2 لـ 10 مساءً.",
        "upd": "آخر تحديث: 26 ديسمبر 2026",
    },
}


def once(s, a, b, what):
    if s.count(a) != 1:
        sys.exit(f"greater cairo: {what} found {s.count(a)} times")
    return s.replace(a, b)


changed = 0
for name, p in PAGES.items():
    f = root / name
    s = f.read_text(encoding="utf-8")
    if f"<h2>{p['h2']}</h2>" in s:
        continue
    if "title" in p:
        a, b = p["title"]
        s = once(s, f"<title>{a}</title>", f"<title>{b}</title>", f"{name} title")
        s = once(s, f'og:title" content="{a}"', f'og:title" content="{b}"', f"{name} og:title")
    lis = "".join(f"<li><strong>{q}</strong> {a}</li>" for q, a in p["items"])
    s = once(s, p["before"], f"<h2>{p['h2']}</h2><p>{p['intro']}</p><ul>{lis}</ul>{p['before']}", f"{name} section")
    s, n = re.subn(r'<div class="faq">', f'<div class="faq"><details><summary>{p["q"]}</summary><p>{p["a"]}</p></details>', s, count=1)
    m, k = re.subn(r'("@type": "FAQPage", "mainEntity": \[)',
                   lambda x: x[1] + json.dumps({"@type": "Question", "name": p["q"], "acceptedAnswer": {"@type": "Answer", "text": p["a"]}}, ensure_ascii=False) + ", ", s, count=1)
    if n != 1 or k != 1:
        sys.exit(f"greater cairo: {name} faq anchor missing")
    s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{DAY}"', m)
    s = re.sub(r'<time datetime="[^"]*">(آخر تحديث|Last updated)[^<]*', f'<time datetime="{DAY}">{p["upd"]}', s)
    f.write_text(s, encoding="utf-8"); changed += 1

f = root / "llms.txt"
s = f.read_text(encoding="utf-8")
LINE = "Location within the region: 6th of October City is in Giza Governorate, on the west side of Greater Cairo next to Sheikh Zayed."
if LINE not in s:
    s = once(s, "\nLanguages: Arabic and English.", f"\n{LINE}\n\nLanguages: Arabic and English.", "llms.txt")
    f.write_text(s, encoding="utf-8"); changed += 1
print("greater cairo:", changed, "files")

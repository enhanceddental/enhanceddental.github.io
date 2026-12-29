"""29 Dec 2026, asked by the owner ("Continue boosting enhanced dental clinic organically on search maps and ai").
Search Console, Egypt, 18 to 27 Dec: these pages sit at the bottom of page one or on page two for searches that patients
type ("دكتور اسنان في اكتوبر" 20, "سعر تبييض الاسنان" 18, "طوارئ اسنان" 8, "دكتور تقويم اسنان قريب مني" 9.5,
"دكتور اسنان اطفال اكتوبر" 11). Titles now use those words; new answers cover questions the pages did not answer; the
home page links to two pages Google has not found yet. Facts already on the website only. Idempotent; stops the build
on a missing anchor."""
import sys, re, json, html, pathlib

root = pathlib.Path(sys.argv[1])
DAY, AR, EN = "2026-12-29", "آخر تحديث: 29 ديسمبر 2026", "Last updated: 29 December 2026"

TITLES = {
    "dentist-6th-of-october": ("عيادة أسنان في 6 أكتوبر | Enhanced", "دكتور أسنان في 6 أكتوبر | عيادة Enhanced للأسنان"),
    "whitening-cost": ("سعر تبييض الأسنان في 6 أكتوبر: من 3,000 جنيه | Enhanced", "سعر تبييض الأسنان في مصر 2026: من 3,000 جنيه | Enhanced"),
    "emergency-dental-care": ("طوارئ أسنان في 6 أكتوبر | Enhanced", "طوارئ أسنان في 6 أكتوبر: السبت–الخميس لـ 10 مساءً | Enhanced"),
    "orthodontics": ("دكتور تقويم أسنان في 6 أكتوبر | Enhanced", "دكتور تقويم أسنان في 6 أكتوبر: من 20,000 جنيه | Enhanced"),
    "kids-dentistry": ("دكتور أسنان أطفال في 6 أكتوبر | Enhanced", "دكتور أسنان أطفال في 6 أكتوبر: د. فاطمة هشام | Enhanced"),
}
SWAPS = {
    "dentist-6th-of-october": [
        ('<h1 class="display h1">عيادة أسنان في 6 أكتوبر</h1>', '<h1 class="display h1">دكتور وعيادة أسنان في 6 أكتوبر</h1>'),
        ("من 318 تقييم", "من 319 تقييم"),
    ],
    "emergency-dental-care": [('<h1 class="display h1">طوارئ أسنان</h1>', '<h1 class="display h1">طوارئ أسنان في 6 أكتوبر</h1>')],
    "index": [('و<a href="dental-implant-problems.html">مشاكل الزراعة والوقاية منها</a>.</p>',
               'و<a href="dental-implant-problems.html">مشاكل الزراعة والوقاية منها</a>، و<a href="broken-tooth.html">سنة اتكسرت؟ تعمل إيه</a>.</p>'),
              ('<a href="teeth-whitening.html">تبييض الأسنان</a>.</p></details>',
               '<a href="teeth-whitening.html">تبييض الأسنان</a>، و<a href="whitening-cost.html">سعر التبييض</a>، و<a href="compare-whitening-offers.html">إزاي تقارن عروض التبييض</a>.</p></details>')],
}
FAQ = {
    "emergency-dental-care": [("أروح مستشفى ولا عيادة أسنان في الطوارئ؟",
        "وجع الضرس، والسنة المكسورة، والحشو أو الطربوش اللي وقع، مكانهم عيادة الأسنان. روح طوارئ المستشفى فورًا لو فيه ورم وصل للعين أو الرقبة، أو حرارة عالية، أو صعوبة في التنفس أو البلع، أو خبطة قوية في الوش، أو نزيف شديد مش بيقف. عيادة إنهانسد في 6 أكتوبر بتستقبل الحالات العاجلة من السبت للخميس من 2 لـ 10 مساءً، ومش مفتوحة 24 ساعة. اتصل أو ابعت واتساب على 010 33522085.")],
    "dentist-6th-of-october": [("مين دكاترة الأسنان في عيادة إنهانسد في 6 أكتوبر؟",
        "د. أحمد ناصر لطب الأسنان الترميمي والتبييض، ود. مؤمن جبر لحشو العصب (ماجستير ودكتوراه من جامعة عين شمس)، ود. محمود عاطف لزراعة الأسنان، ود. شذى جمال للتركيبات والفينير، ود. فاطمة هشام لأسنان الأطفال، ود. رامي محمد ود. عاصم شرباش للتقويم. بتعرف اسم الدكتور اللي هيعالجك قبل ما تيجي.")],
    "en/emergency-dental-care": [("I broke a tooth near the Pyramids. Where can I see an English-speaking dentist?",
        "Enhanced Dental Clinic sees patients in English in 6th of October City, about 17 km from the Pyramids of Giza and 16 km from the Grand Egyptian Museum in a straight line. Keep the broken piece, and call or WhatsApp +20 10 33522085. We are open Saturday to Thursday, 2 PM to 10 PM, and a check-up with X-ray is EGP 500. After a hard blow to the face, or for heavy bleeding or trouble breathing, go to a hospital emergency department first.")],
    "en/broken-tooth": [("I'm a tourist in Cairo or Giza and my tooth broke. What should I do?",
        "Rinse gently, keep the broken piece, and avoid chewing on that side. Enhanced Dental Clinic in 6th of October City sees visitors in English, about 17 km from the Pyramids of Giza in a straight line, Saturday to Thursday, 2 PM to 10 PM. WhatsApp +20 10 33522085 with your travel dates, because the repair has to fit your stay: a filling is often one visit and a crown is usually two. A check-up with X-ray is EGP 500, the same price for visitors and Egyptian patients.")],
    "en/dentist-sheikh-zayed": [("Is there an English-speaking dentist near Sheikh Zayed City?",
        "Yes. Enhanced Dental Clinic sees patients in English and Arabic at Westgate Business Hub in 6th of October, a short drive from Sheikh Zayed. Prices are published in English, a check-up with X-ray is EGP 500, and you get your plan and price in writing before treatment starts. Say you would like your visit in English when you book on WhatsApp: +20 10 33522085.")],
}

def die(m): sys.exit("near page one: " + m)
changed = 0
for name in sorted(set(TITLES) | set(SWAPS) | set(FAQ)):
    f = root / f"{name}.html"
    s = o = f.read_text(encoding="utf-8")
    if name in TITLES:
        old, new = TITLES[name]
        if f"<title>{new}</title>" not in s:
            if f"<title>{old}</title>" not in s: die(f"{name}: title")
            s = s.replace(f"<title>{old}</title>", f"<title>{new}</title>").replace(f'"og:title" content="{old}"', f'"og:title" content="{new}"')
    for old, new in SWAPS.get(name, []):
        if new in s: continue
        if old not in s:
            if "318" in old: continue
            die(f"{name}: {old[:50]}")
        s = s.replace(old, new)
    qs = [(q, t) for q, t in FAQ.get(name, []) if f"<summary>{html.escape(q, quote=False)}</summary>" not in s]
    if qs:
        if s.count('<div class="faq">') != 1: die(f"{name}: faq list")
        s = s.replace('<div class="faq">', '<div class="faq">' + "".join(f"<details><summary>{html.escape(q, quote=False)}</summary><p>{html.escape(t, quote=False)}</p></details>" for q, t in qs))
        new = "".join(json.dumps({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}}, ensure_ascii=False) + ", " for q, t in qs)
        s, n = re.subn(r'("@type": "FAQPage", "mainEntity": \[)', lambda m: m[1] + new, s, count=1)
        if n != 1: die(f"{name}: FAQPage data")
    if s != o:
        s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{DAY}"', s)
        s = re.sub(r'<time datetime="[^"]*">(?:آخر تحديث|Last updated)[^<]*', f'<time datetime="{DAY}">{EN if name.startswith("en/") else AR}', s)
        f.write_text(s, encoding="utf-8"); changed += 1
print("near page one:", changed, "files")

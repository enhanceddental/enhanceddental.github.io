"""23 Dec 2026: help 6th of October and Sheikh Zayed searches find each treatment page (AR + EN).
Clear titles and headings, a useful "coming from Sheikh Zayed" line on pages without one,
and the full treatment list on the Sheikh Zayed page. Says "near" Sheikh Zayed: the clinic
is in 6th of October. Idempotent; stops the build on a missing anchor."""
import sys, re, html, pathlib

root = pathlib.Path(sys.argv[1])
done = set()


def load(name): return (root / name).read_text(encoding="utf-8")


def save(name, old, new):
    if new != old:
        (root / name).write_text(new, encoding="utf-8"); done.add(name)


# 1. Page titles (also used in the share title and structured data)
TITLES = {
    "root-canal-treatment.html": "حشو العصب في 6 أكتوبر قرب الشيخ زايد | أخصائي جذور – إنهانسد",
    "dental-crowns.html": "طربوش وتلبيس الأسنان في 6 أكتوبر قرب الشيخ زايد | إنهانسد",
    "orthodontics.html": "دكتور تقويم أسنان في 6 أكتوبر قرب الشيخ زايد | إنهانسد",
    "clear-aligners.html": "التقويم الشفاف في 6 أكتوبر قرب الشيخ زايد | إنهانسد",
    "kids-dentistry.html": "دكتور أسنان أطفال في 6 أكتوبر قرب الشيخ زايد | إنهانسد",
    "hollywood-smile.html": "ابتسامة هوليود في 6 أكتوبر قرب الشيخ زايد | إنهانسد",
    "gum-treatment.html": "علاج اللثة في 6 أكتوبر قرب الشيخ زايد | نزيف والتهاب – إنهانسد",
    "cosmetic-dentistry.html": "تجميل الأسنان في 6 أكتوبر قرب الشيخ زايد | إنهانسد",
    "scaling-and-polishing.html": "تنظيف الأسنان والجير في 6 أكتوبر قرب الشيخ زايد | إنهانسد",
    "emergency-dental-care.html": "طوارئ أسنان في 6 أكتوبر قرب الشيخ زايد | إنهانسد",
    "wisdom-tooth-removal.html": "خلع ضرس العقل في 6 أكتوبر قرب الشيخ زايد | إنهانسد",
    "en/root-canal-treatment.html": "Root Canal in 6th of October, near Sheikh Zayed | Enhanced",
    "en/dental-crowns.html": "Dental Crowns in 6th of October, near Sheikh Zayed | Enhanced",
    "en/orthodontics.html": "Braces & Orthodontist, 6th of October near Zayed | Enhanced",
    "en/clear-aligners.html": "Clear Aligners in 6th of October, near Sheikh Zayed | Enhanced",
    "en/kids-dentistry.html": "Children's Dentist, 6th of October near Zayed | Enhanced",
    "en/hollywood-smile.html": "Hollywood Smile in 6th of October, near Sheikh Zayed | Enhanced",
    "en/gum-treatment.html": "Gum Treatment in 6th of October, near Sheikh Zayed | Enhanced",
    "en/cosmetic-dentistry.html": "Cosmetic Dentist, 6th of October near Sheikh Zayed | Enhanced",
    "en/scaling-and-polishing.html": "Teeth Cleaning in 6th of October, near Sheikh Zayed | Enhanced",
    "en/emergency-dental-care.html": "Emergency Dentist, 6th of October near Zayed | Enhanced",
    "en/wisdom-tooth-removal.html": "Wisdom Tooth Removal, 6th of October near Zayed | Enhanced",
}
for name, title in TITLES.items():
    s = load(name)
    m = re.search(r"<title>(.*?)</title>", s, re.S)
    if not m: raise SystemExit("october-zayed: title missing in " + name)
    old = html.unescape(m.group(1))
    new = s.replace(m.group(0), "<title>" + html.escape(title, quote=False) + "</title>")
    new = re.sub(r'(<meta property="og:title" content=")[^"]*(")',
                 lambda k: k.group(1) + html.escape(title) + k.group(2), new)
    new = new.replace('"name": "' + old + '"', '"name": "' + title + '"')
    # Search description: name Sheikh Zayed once, where it is missing and fits
    d = re.search(r'<meta name="description" content="([^"]*)"', new)
    if d and "زايد" not in d.group(1) and "Zayed" not in d.group(1):
        a, b = (("6th of October", "6th of October near Sheikh Zayed") if name.startswith("en/")
                else ("6 أكتوبر", "6 أكتوبر قرب الشيخ زايد"))
        longer = d.group(1).replace(a, b, 1)
        if len(html.unescape(longer)) <= 160: new = new.replace(d.group(1), longer)
    save(name, s, new)

# 2. Pages that had no word for patients coming from Sheikh Zayed
LINES = {
    "dentures": ("جاي من الشيخ زايد لعمل طقم؟ الطقم بيحتاج أكتر من زيارة، فرتّب مواعيدك معانا على واتساب قبلها.",
                 "Coming from Sheikh Zayed for dentures? They take more than one visit, so plan your times with us on WhatsApp first."),
    "dental-bridges": ("ساكن في الشيخ زايد وبتفكر في كوبري؟ لو عندك أشعة قديمة ابعتها على واتساب أو هاتها معاك.",
                       "Living in Sheikh Zayed and considering a bridge? Send any earlier X-rays on WhatsApp or bring them with you."),
    "wisdom-tooth-removal": ("جاي من الشيخ زايد لخلع ضرس العقل؟ فيه موقف سيارات في ويست جيت.",
                             "Coming from Sheikh Zayed for a wisdom tooth? There is parking at Westgate."),
    "root-canal-retreatment": ("ساكن في الشيخ زايد وحشو العصب القديم رجع يوجعك؟ هات الأشعة القديمة معاك لو موجودة.",
                               "Living in Sheikh Zayed with an old root canal that hurts again? Bring your earlier X-rays if you have them."),
    "dental-implant-cost": ("جاي من الشيخ زايد لزراعة الأسنان؟ بنحاول نقرّب المواعيد من بعضها على قد ما حالتك تسمح.",
                            "Coming from Sheikh Zayed for implants? We try to group your visits where your case allows."),
    "veneers-cost": ("ساكن في الشيخ زايد وعايز فينير؟ فينير الإيماكس غالبًا بيحتاج زيارتين لتلاتة.",
                     "Living in Sheikh Zayed and want veneers? E.max veneers usually take two to three visits."),
    "root-canal-cost": ("جاي من الشيخ زايد لحشو عصب؟ السعر النهائي بتاخده مكتوب بعد الأشعة وقبل ما نبدأ.",
                        "Coming from Sheikh Zayed for a root canal? You get the final price in writing after the X-ray, before we start."),
    "whitening-cost": ("جاي من الشيخ زايد للتبييض؟ مفتوحين من السبت للخميس لحد 10 مساءً، فممكن تيجي بعد الشغل.",
                       "Coming from Sheikh Zayed for whitening? We are open Saturday to Thursday until 10 PM, so you can come after work."),
    "scaling-cost": ("ساكن في الشيخ زايد وعايز تنظيف جير؟ ثبّت ميعادك على واتساب قبلها بيوم علشان متستناش.",
                     "Living in Sheikh Zayed and need a cleaning? Confirm your time on WhatsApp the day before so you don't wait."),
    "dental-prices": ("جاي من الشيخ زايد؟ الأسعار دي هي نفسها لكل المرضى.",
                      "Coming from Sheikh Zayed? These prices are the same for every patient."),
}
LINK = ("العيادة في 6 أكتوبر، على مسافة قصيرة بالعربية: <a href=\"dentist-sheikh-zayed.html\" style=\"color:var(--gold)\">الطريق والمواعيد لمرضى الشيخ زايد</a>.",
        "The clinic is in 6th of October, a short drive away: <a href=\"dentist-sheikh-zayed.html\" style=\"color:var(--gold)\">directions and hours for Sheikh Zayed patients</a>.")
ANCHOR = '<p class="muted" style="margin-top:28px"><time'
for page, texts in LINES.items():
    for k, pre in enumerate(("", "en/")):
        name = pre + page + ".html"
        s = load(name)
        line = "<p>" + html.escape(texts[k], quote=False) + " " + LINK[k] + "</p>"
        if line in s: continue
        if ANCHOR not in s: raise SystemExit("october-zayed: anchor missing in " + name)
        save(name, s, s.replace(ANCHOR, line + ANCHOR, 1))

# 3. The rest of the treatments on the Sheikh Zayed page
MORE = {
    "dentist-sheikh-zayed.html": ("<h2>قادم من الشيخ زايد؟", "<h2>باقي العلاجات في العيادة</h2><ul>"
        '<li><a href="orthodontics.html">تقويم الأسنان الثابت</a> – من 20,000 إلى 35,000 جنيه حسب الحالة، والتقسيط بدون فوائد.</li>'
        '<li><a href="dental-crowns.html">تلبيس الأسنان (الطربوش)</a> – لحماية السن الضعيفة أو المكسورة أو بعد حشو العصب.</li>'
        '<li><a href="teeth-whitening.html">تبييض الأسنان</a> – من 3,000 جنيه.</li>'
        '<li><a href="scaling-and-polishing.html">تنظيف الجير والتلميع</a> – من 700 إلى 1,000 جنيه.</li>'
        '<li><a href="gum-treatment.html">علاج اللثة</a> – لنزيف اللثة وتورمها.</li>'
        '<li><a href="wisdom-tooth-removal.html">خلع ضرس العقل</a> – بعد الأشعة.</li>'
        '<li><a href="dental-bridges.html">كوبري الأسنان</a> و<a href="dentures.html">طقم الأسنان</a> – لتعويض الأسنان المفقودة.</li>'
        '<li><a href="dental-prices.html">قائمة الأسعار كاملة</a></li></ul>'),
    "en/dentist-sheikh-zayed.html": ("<h2>Coming from Sheikh Zayed?", "<h2>Other treatments at the clinic</h2><ul>"
        '<li><a href="orthodontics.html">Fixed braces</a> – EGP 20,000 to 35,000 by case, with interest-free instalments.</li>'
        '<li><a href="dental-crowns.html">Dental crowns</a> – To protect a weak or broken tooth, or a tooth after a root canal.</li>'
        '<li><a href="teeth-whitening.html">Teeth whitening</a> – From EGP 3,000.</li>'
        '<li><a href="scaling-and-polishing.html">Scaling and polishing</a> – EGP 700 to 1,000.</li>'
        '<li><a href="gum-treatment.html">Gum treatment</a> – For bleeding or swollen gums.</li>'
        '<li><a href="wisdom-tooth-removal.html">Wisdom tooth removal</a> – After an X-ray.</li>'
        '<li><a href="dental-bridges.html">Bridges</a> and <a href="dentures.html">dentures</a> – To replace missing teeth.</li>'
        '<li><a href="dental-prices.html">Full price list</a></li></ul>'),
}
for name, (before, block) in MORE.items():
    s = load(name)
    if block in s: continue
    if before not in s: raise SystemExit("october-zayed: anchor missing in " + name)
    save(name, s, s.replace(before, block + before, 1))
print("october-zayed:", len(done), "pages changed")

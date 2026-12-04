#!/usr/bin/env python3
"""2026-12-04 SEO batch. Idempotent; runs after every other patch script.

1. Whitening price hidden on request of the owner: the "from 3,000 EGP" price is
   removed from page text, meta descriptions, FAQ answers, the price table,
   llms.txt and the Service schema (structured data must match visible text, so
   it is not kept "hidden" in the schema either). Patients are pointed to WhatsApp.
2. New AR + EN guide: scaling cost (700-1,000 EGP, the published price).
3. Keyword cannibalisation: the homepage keeps "dentist in 6th of October";
   the landing page dentist-6th-of-october now targets "dental clinic in
   6th of October".
   Footer anchors to that page follow the new keyword.
4. Over-long title on is-it-a-dental-emergency shortened.
"""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import artgen_lib as L

root = sys.argv[1] if len(sys.argv) > 1 else "public"
BASE = L.BASE


def rd(p):
    return open(p, encoding="utf-8").read()


def wr(p, s):
    open(p, "w", encoding="utf-8").write(s)


def esc(t):
    return html.escape(t, quote=True)


def set_meta(s, attr, name, val):
    return re.sub(r'(<meta %s="%s" content=")[^"]*(")' % (attr, re.escape(name)),
                  lambda m: m.group(1) + esc(val) + m.group(2), s, count=1)


def set_title(s, t):
    s = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(t), s, count=1, flags=re.S)
    s = set_meta(s, "property", "og:title", t)
    return set_meta(s, "name", "twitter:title", t)


def set_desc(s, d):
    for a, n in (("name", "description"), ("property", "og:description"), ("name", "twitter:description")):
        s = set_meta(s, a, n, d)
    return s


def jsonld_each(s, fn):
    def rep(m):
        try:
            d = json.loads(m.group(1))
        except ValueError:
            return m.group(0)
        if fn(d):
            return '<script type="application/ld+json">%s</script>' % json.dumps(d, ensure_ascii=False)
        return m.group(0)
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', rep, s, flags=re.S)


# ---------------------------------------------------------------- 1. whitening price
WHITEN = [
    # Arabic
    ("التبييض في العيادة بيبدأ من 3,000 جنيه، تحت إشراف", "التبييض في العيادة بيتعمل تحت إشراف"),
    ("التبييض من 3,000 جنيه، وتنظيف الجير", "تنظيف الجير"),
    ("تبييض من 3,000 جنيه، وتنظيف جير", "تنظيف جير"),
    ("التبييض من 3,000 جنيه، والفينير", "الفينير"),
    ("تحت إشراف الطبيب، يبدأ من 3,000 جنيه.", "تحت إشراف الطبيب."),
    ("تبييض الأسنان في العيادة بيبدأ من 3,000 جنيه. والسعر النهائي بيتحدد بعد الكشف",
     "سعر تبييض الأسنان في العيادة بيتحدد بعد الكشف"),
    ("<dd>من 3,000 جنيه للتبييض في العيادة</dd>", "<dd>حسب الحالة بعد كشف سريع، واسألنا على واتساب</dd>"),
    # English
    ("In-clinic whitening starts from EGP 3,000 and is done under", "In-clinic whitening is done under"),
    ("Whitening from EGP 3,000, scaling", "Scaling"),
    ("whitening from EGP 3,000, scaling", "scaling"),
    ("Whitening from EGP 3,000, veneers", "Veneers"),
    ("In-clinic laser teeth whitening from EGP 3,000, supervised", "In-clinic laser teeth whitening, supervised"),
    ("In-clinic whitening starts from EGP 3,000. The final price is confirmed after a quick check",
     "The in-clinic whitening price is confirmed after a quick check"),
    ("<dd>From EGP 3,000 for in-clinic whitening</dd>", "<dd>Depends on your teeth; ask us on WhatsApp</dd>"),
    # llms.txt
    ("- Teeth whitening (in-clinic): from 3,000", "- Teeth whitening (in-clinic): price after a quick check (ask on WhatsApp)"),
]
ROW = re.compile(r'(teeth-whitening\.html"[^>]*>(?:تبييض الأسنان|Teeth whitening)</a>[^<]*</td><td[^>]*>)'
                 r'(?:من 3,000 جنيه|From EGP 3,000)(</td><td[^>]*>)[^<]*')


def strip_whiten_offer(d):
    if d.get("@type") == "Service" and "offers" in d and \
            d["offers"].get("priceSpecification", {}).get("minPrice") == 3000:
        del d["offers"]
        return True
    return False


for dp, _, fs in os.walk(root):
    for f in fs:
        if not (f.endswith(".html") or f == "llms.txt"):
            continue
        p = os.path.join(dp, f)
        s = t = rd(p)
        for a, b in WHITEN:
            t = t.replace(a, b)
        t = ROW.sub(lambda m: m.group(1) + ("اسأل على واتساب" if "تبييض" in m.group(1) else "Ask on WhatsApp")
                    + m.group(2) + ("السعر بعد كشف سريع" if "تبييض" in m.group(1) else "Price after a quick check"), t)
        if f == "teeth-whitening.html":
            t = jsonld_each(t, strip_whiten_offer)
        if t != s:
            wr(p, t)

# ---------------------------------------------------------------- 2. scaling cost guide
L.DATE = "2026-12-04"
L.UI["en"]["updated"] = "Last updated: 4 December 2026"
L.UI["ar"]["updated"] = "آخر تحديث: 4 ديسمبر 2026"
NHS1 = ("https://www.nhs.uk/live-well/healthy-teeth-and-gums/", "NHS – Healthy teeth and gums")
NHS2 = ("https://www.nhs.uk/live-well/healthy-teeth-and-gums/dental-check-ups/", "NHS – Dental check-ups")
TEL = '<a href="tel:+201033522085" style="color:var(--gold)"><span class="ltr">010 33522085</span></a>'

ARTICLES = {
 "scaling-cost": {"parent": "scaling-and-polishing",
  "ar": {"title": "تنظيف الجير بكام؟ السعر وإيه اللي بيحدده",
   "seo_title": "سعر تنظيف الجير في 6 أكتوبر 2026: من 700 لـ 1,000 جنيه | إنهانسد",
   "desc": "تنظيف الجير والتلميع في إنهانسد، 6 أكتوبر، من 700 لـ 1,000 جنيه حسب كمية الجير. الجلسة بتاخد قد إيه، وإمتى تحتاج علاج لثة بدل التنظيف العادي.",
   "parent_name": "تنظيف الجير", "more": "اعرف أكتر عن تنظيف الجير",
   "lead": "باختصار: تنظيف الجير والتلميع في إنهانسد سعره من 700 لـ 1,000 جنيه، والفرق بيعتمد على كمية الجير وحالة اللثة. الجلسة غالبًا من نص ساعة لساعة، وبتعرف السعر قبل ما نبدأ.",
   "img": "tx-scaling",
   "body": """<h2>السعر بيشمل إيه؟</h2><ul><li>كشف سريع على الأسنان واللثة.</li><li>إزالة الجير بجهاز الموجات فوق الصوتية.</li><li>تلميع ينعّم سطح الأسنان ويشيل التصبغات الخفيفة.</li><li>نصايح للتفريش والخيط تناسب حالتك.</li></ul>
<h2>ليه السعر من 700 لـ 1,000؟</h2><ul><li><strong>كمية الجير:</strong> الجير الكتير أو المتراكم من سنين بياخد وقت أطول.</li><li><strong>حالة اللثة:</strong> اللثة الملتهبة اللي بتنزف محتاجة شغل أهدى وأدق.</li><li><strong>التصبغات:</strong> تصبغات الشاي والقهوة والتدخين محتاجة تلميع أكتر.</li></ul>
<h2>إمتى التنظيف العادي مش كفاية؟</h2><p>لو فيه جيوب عميقة حوالين الأسنان، أو حركة في الأسنان، أو نزيف مستمر، ممكن تحتاج تنظيف أعمق تحت اللثة. ده جزء من <a href="gum-treatment.html">علاج اللثة</a> وليه سعر منفصل بنقولك عليه مكتوب بعد الكشف.</p>
<h2>ليه التنظيف كل 6 شهور بيوفّر؟</h2><p>الجير اللي بيتساب بيهيّج اللثة، ومع الوقت ممكن يوصل لالتهاب لثة متقدم يأثر على العظم اللي شايل الأسنان. علاج الحالة دي بيكلف أكتر بكتير من جلسة تنظيف كل 6 شهور.</p>
<h2>التنظيف قبل التبييض</h2><p>لو ناوي تعمل <a href="teeth-whitening.html">تبييض أسنان</a>، التنظيف الأول بيخلي النتيجة أنظف وأكثر توازنًا.</p>
<h2>في سطور</h2><ul><li>السعر: من 700 لـ 1,000 جنيه حسب كمية الجير.</li><li>المدة: من نص ساعة لساعة غالبًا.</li><li>كل قد إيه: كل 6 شهور لأغلب الناس.</li><li>المكان: ويست جيت بيزنس هب، الدور الثاني، عيادة 317، الحي الأول، 6 أكتوبر (قريب من الشيخ زايد).</li><li>المواعيد: من السبت للخميس من 2 لـ 10 مساءً. احجز على واتساب أو كلمنا على """ + TEL + """.</li></ul>""",
   "faqs": [("تنظيف الجير بكام في إنهانسد؟", "من 700 لـ 1,000 جنيه حسب كمية الجير وحالة اللثة، وبتعرف السعر قبل ما نبدأ."),
            ("السعر شامل التلميع؟", "أيوه، الجلسة بتشمل إزالة الجير والتلميع."),
            ("تنظيف الجير بياخد قد إيه؟", "غالبًا من نص ساعة لساعة حسب كمية الجير."),
            ("تنظيف الجير بيوجع؟", "غالبًا لأ. ممكن تحس بحساسية أو اهتزاز من الجهاز، خصوصًا لو الجير كتير أو اللثة ملتهبة. ولو إنت حساس زيادة قولنا ونقدر نخفف الإحساس."),
            ("لو محتاج تنظيف تحت اللثة السعر بيختلف؟", "أيوه. التنظيف العميق تحت اللثة جزء من علاج اللثة وليه سعر منفصل، بنقولك عليه مكتوب بعد الكشف.")],
   "read_next": [("scaling-and-polishing.html", "تنظيف الجير وتلميع الأسنان"), ("how-often-scaling.html", "تنظيف الجير كل قد إيه؟"),
                 ("does-scaling-damage-enamel.html", "هل تنظيف الجير بيضر المينا؟"), ("bleeding-gums.html", "ليه لثتي بتنزل دم؟"),
                 ("dental-prices.html", "قائمة الأسعار")],
   "sources": [NHS1, NHS2]},
  "en": {"title": "How Much Does Teeth Scaling Cost?",
   "seo_title": "Teeth Scaling Cost in 6th of October (2026): EGP 700–1,000",
   "desc": "Scaling and polishing at Enhanced, 6th of October, costs EGP 700–1,000 depending on the amount of tartar. How long it takes and when you need gum treatment.",
   "parent_name": "Scaling & Polishing", "more": "More about scaling and polishing",
   "lead": "In short: scaling and polishing at Enhanced costs EGP 700–1,000, depending on how much tartar there is and the state of your gums. A visit usually takes 30 to 60 minutes, and you know the price before we start.",
   "img": "tx-scaling",
   "body": """<h2>What the price includes</h2><ul><li>A quick check of your teeth and gums.</li><li>Tartar removal with an ultrasonic scaler.</li><li>Polishing to smooth the tooth surface and lift light stains.</li><li>Brushing and flossing tips for your mouth.</li></ul>
<h2>Why EGP 700 to 1,000?</h2><ul><li><strong>Amount of tartar:</strong> heavy or years-old build-up takes longer.</li><li><strong>Gum condition:</strong> inflamed, bleeding gums need gentler, more careful work.</li><li><strong>Stains:</strong> tea, coffee and smoking stains need more polishing.</li></ul>
<h2>When a regular cleaning is not enough</h2><p>Deep pockets around the teeth, loose teeth or constant bleeding can mean you need a deeper clean below the gum line. That is part of <a href="gum-treatment.html">gum treatment</a> and is priced separately, in writing, after the examination.</p>
<h2>Why a cleaning every 6 months saves money</h2><p>Tartar left in place irritates the gums and over time can lead to advanced gum disease that affects the bone holding your teeth. Treating that costs far more than a cleaning every six months.</p>
<h2>Scaling before whitening</h2><p>If you are planning <a href="teeth-whitening.html">teeth whitening</a>, cleaning first gives a cleaner, more even result.</p>
<h2>At a glance</h2><ul><li>Price: EGP 700–1,000 depending on the amount of tartar.</li><li>Time: usually 30 to 60 minutes.</li><li>How often: every 6 months for most people.</li><li>Where: Westgate Business Hub, 2nd floor, clinic 317, 1st District, 6th of October (near Sheikh Zayed).</li><li>Hours: Saturday to Thursday, 2 PM to 10 PM. Book on WhatsApp or call """ + TEL + """.</li></ul>""",
   "faqs": [("How much is scaling at Enhanced?", "EGP 700–1,000 depending on the amount of tartar and the state of your gums; you know the price before we start."),
            ("Does the price include polishing?", "Yes, the visit includes tartar removal and polishing."),
            ("How long does scaling take?", "Usually 30 to 60 minutes, depending on the amount of tartar."),
            ("Does scaling hurt?", "Usually not. You may feel some sensitivity or vibration from the scaler, especially with heavy tartar or inflamed gums. If you are very sensitive, tell us and we can make it more comfortable."),
            ("Does a deep clean below the gums cost more?", "Yes. A deep clean below the gum line is part of gum treatment and is priced separately, in writing, after the examination.")],
   "read_next": [("scaling-and-polishing.html", "Scaling & Polishing"), ("how-often-scaling.html", "How often should you have scaling?"),
                 ("does-scaling-damage-enamel.html", "Does scaling damage enamel?"), ("bleeding-gums.html", "Why do my gums bleed?"),
                 ("dental-prices.html", "Price list")],
   "sources": [NHS1, NHS2]},
 },
}
LINKS = [("scaling-and-polishing", "scaling-cost"), ("how-often-scaling", "scaling-cost"),
         ("does-scaling-damage-enamel", "scaling-cost"), ("dental-prices", "scaling-cost")]

if not os.path.exists(os.path.join(root, "scaling-cost.html")):
    L.run(root, ARTICLES, LINKS)
    for pre, lang, name in (("", "ar", "تنظيف الجير وتلميع الأسنان"), ("en/", "en", "Scaling and polishing")):
        p = os.path.join(root, pre, "scaling-cost.html")
        svc = {"@context": "https://schema.org", "@type": "Service", "name": name, "serviceType": "Dental scaling and polishing",
               "url": BASE + pre + "scaling-cost.html", "inLanguage": lang, "provider": {"@id": BASE + "#clinic"},
               "areaServed": [{"@type": "City", "name": "6th of October City"}, {"@type": "City", "name": "Sheikh Zayed City"}],
               "offers": {"@type": "Offer", "priceCurrency": "EGP", "url": BASE + pre + "scaling-cost.html",
                          "priceSpecification": {"@type": "PriceSpecification", "minPrice": 700, "maxPrice": 1000, "priceCurrency": "EGP"}}}
        wr(p, rd(p).replace("</head>", '<script type="application/ld+json">%s</script>\n</head>' % json.dumps(svc, ensure_ascii=False), 1))

# ---------------------------------------------------------------- 3. cannibalisation + 4. long title
PAGES = {
 "dentist-6th-of-october.html": dict(
    title="عيادة أسنان في 6 أكتوبر | أخصائي لكل علاج – إنهانسد",
    desc="عيادة أسنان في 6 أكتوبر قريبة من الشيخ زايد: أخصائي لكل علاج، وخطة وسعر مكتوبين قبل البدء، وتقييم 5.0 على جوجل. من السبت للخميس 2–10 مساءً.",
    h1=("دكتور أسنان في 6 أكتوبر", "عيادة أسنان في 6 أكتوبر")),
 "en/dentist-6th-of-october.html": dict(
    title="Dental Clinic in 6th of October | Specialists – Enhanced",
    desc="Dental clinic in 6th of October near Sheikh Zayed: a specialist for every treatment and a written plan and price before you start. Open Sat–Thu 2–10 PM.",
    h1=("Dentist in 6th of October", "Dental Clinic in 6th of October")),
 "is-it-a-dental-emergency.html": dict(title="هل هذه حالة طوارئ أسنان؟ ماذا تفعل في كل حالة | إنهانسد"),
}
for page, c in PAGES.items():
    p = os.path.join(root, page)
    if not os.path.exists(p):
        continue
    s = rd(p)
    s = set_title(s, c["title"])
    if "desc" in c:
        s = set_desc(s, c["desc"])
    if "h1" in c:
        o, n = c["h1"]
        s = s.replace('<h1 class="display h1">%s</h1>' % o, '<h1 class="display h1">%s</h1>' % n, 1)
        s = s.replace('<span aria-current="page">%s</span>' % o, '<span aria-current="page">%s</span>' % n, 1)

        def bc(d, o=o, n=n):
            if d.get("@type") != "BreadcrumbList":
                return False
            for it in d.get("itemListElement", []):
                if it.get("name") == o:
                    it["name"] = n
                    return True
            return False
        s = jsonld_each(s, bc)
    wr(p, s)

# Site-wide (footer) anchors to the landing page follow its new keyword, so the
# exact-match "dentist in 6th of October" anchor no longer points away from the homepage.
ANCHORS = [('<a href="dentist-6th-of-october.html">دكتور أسنان في 6 أكتوبر',
            '<a href="dentist-6th-of-october.html">عيادة أسنان في 6 أكتوبر'),
           ('<a href="dentist-6th-of-october.html">Dentist in 6th of October',
            '<a href="dentist-6th-of-october.html">Dental clinic in 6th of October')]
for dp, _, fs in os.walk(root):
    for f in fs:
        if f.endswith(".html"):
            p = os.path.join(dp, f)
            s = t = rd(p)
            for a, b in ANCHORS:
                t = t.replace(a, b)
            if t != s:
                wr(p, t)

print("2026-12-04 SEO batch applied")

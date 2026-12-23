"""23 Dec 2026: whitening is the clinic's most searched treatment on Google Maps, but the site had no page for the
dentist who does it. Adds a page for Dr. Ahmed Nasser (AR + EN), links it from the footer and the whitening pages,
quotes real whitening reviews, and answers the price questions people search for. Uses only the approved title,
published prices and reviews. Idempotent; stops the build on a missing anchor."""
import sys, re, json, pathlib, html, urllib.parse

root = pathlib.Path(sys.argv[1])
SITE = "https://enhanceddentalclinic.com/"
OLD, NEW = "implant-dentist-6th-of-october", "dr-ahmed-nasser"
GOLD = 'style="color:var(--gold)"'
SRC = [("https://www.nhs.uk/conditions/teeth-whitening/", "NHS – Teeth whitening")]
changed = set()


def must(ok, msg):
    if not ok: raise SystemExit("whitening: " + msg)


def write(path, s):
    p = root / path
    if not p.exists() or p.read_text(encoding="utf-8") != s:
        p.write_text(s, encoding="utf-8"); changed.add(path)


def read(path): return (root / path).read_text(encoding="utf-8")
def esc(t): return html.escape(t, quote=False).replace("'", "&#x27;")


def quote(text, src):
    return ('<blockquote style="margin:0 0 22px;padding:0;padding-inline-start:18px;border-inline-start:2px solid var(--gold)">'
            f'<p>“{esc(text)}”</p><p class="muted" style="margin:6px 0 0;font-size:.85rem">{src}</p></blockquote>')


AR_MORE = f'<p>التجربة بتختلف من حالة للتانية. <a href="patient-reviews.html" {GOLD}>آراء مرضى تانيين</a></p>'
EN_MORE = f'<p>Every case is different. <a href="patient-reviews.html" {GOLD}>More patient reviews</a></p>'

PAGES = {
 "": dict(
  title="د. أحمد ناصر | دكتور أسنان وتبييض في 6 أكتوبر – إنهانسد",
  desc="د. أحمد ناصر، مؤسس عيادة إنهانسد وطبيب أسنان ترميمي في 6 أكتوبر قريب من الشيخ زايد: تبييض الأسنان بالليزر من 3,000 جنيه، والحشو التجميلي وتنظيف الجير.",
  h1="د. أحمد ناصر، دكتور أسنان في 6 أكتوبر", crumb="د. أحمد ناصر", home="الرئيسية", parent="الأطباء",
  lead="باختصار: د. أحمد ناصر هو مؤسس عيادة إنهانسد في 6 أكتوبر وطبيب أسنان ترميمي (بكالوريوس طب وجراحة الفم والأسنان). بيعمل تبييض الأسنان بالليزر في العيادة، والحشو التجميلي، وتنظيف الجير، وعلاج اللثة.",
  who="كل دكاترة العيادة وتخصصاتهم",
  body=f'''<h2>تبييض الأسنان مع د. أحمد ناصر</h2><p><a href="teeth-whitening.html" {GOLD}>تبييض الأسنان بالليزر</a> في العيادة بيبدأ من 3,000 جنيه، وغالبًا جلسة واحدة أقل من ساعة. السعر النهائي بيتأكد بعد كشف سريع على السنان واللثة.</p>
<ol><li>كشف على السنان واللثة، ولو فيه جير بيتنضف الأول علشان اللون يطلع متساوي.</li><li>حماية اللثة بطبقة عازلة.</li><li>مادة التبييض على مراحل وتنشيطها بالليزر مع متابعة.</li><li>مقارنة اللون قبل وبعد، وتعليمات تحافظ بيها على النتيجة.</li></ol>
<p>لو التبييض مش هيفيد لون سنانك، زي بعض البقع الداخلية أو سنة لونها غمق بعد حشو عصب، بنقولك ده قبل ما تبدأ ونشرحلك البدائل.</p>
<h2>علاجات تانية مع د. أحمد</h2><ul><li><a href="cosmetic-fillings.html">الحشو التجميلي</a> بلون السنة.</li><li><a href="scaling-and-polishing.html">تنظيف الجير والتلميع</a>: من 700 لـ 1,000 جنيه.</li><li><a href="gum-treatment.html">علاج اللثة</a>.</li><li><a href="general-dentistry.html">الكشف وطب الأسنان العام</a>: الكشف بالأشعة 500 جنيه.</li></ul>
<h2>مرضى كتبوا إيه عن د. أحمد؟</h2>''' + quote("دكتور أحمد ناصر فعلاً متميز، وشغله دقيق ومتقن دون أي ألم؛ العيادة راقية ومريحة للعين والنفس، وتعامل الدكتور في قمة الذوق والاحترافية.. تجربة فعلاً أكتر من رائعة!", "تقييم على جوجل · مارس 2025")
   + quote("دكتور احمد ناصر من احسن دكاترة الاسنان في اكتوبر حرفيا و شغلة بروفيشنال جدا والعيادة نضيفة والاستقبال اكتر من رائع", "تقييم على جوجل · نوفمبر 2026") + AR_MORE,
  faq_h="أسئلة شائعة", faq=[
   ("مين بيعمل تبييض الأسنان في عيادة إنهانسد؟", "د. أحمد ناصر، مؤسس العيادة وطبيب أسنان ترميمي، ومعاه فريق العيادة."),
   ("تبييض الأسنان مع د. أحمد ناصر بكام؟", "التبييض بالليزر في العيادة بيبدأ من 3,000 جنيه. والسعر النهائي بيتأكد بعد كشف سريع، ولو محتاج تنظيف جير الأول بيكون من 700 لـ 1,000 جنيه."),
   ("عيادة د. أحمد ناصر فين؟", "في ويست جيت بيزنس هب، الدور الثاني، عيادة 317، الحي الأول، 6 أكتوبر، قريبة من الشيخ زايد. مفتوحة من السبت للخميس من 2 لـ 10 مساءً."),
   ("أحجز إزاي مع د. أحمد ناصر؟", "ابعت على واتساب أو اتصل على 010 33522085 واطلب ميعاد مع د. أحمد."),
  ],
  note="الصفحة دي معلومات عامة ومش بديل عن الكشف. ولو مش متأكد، كلّمنا.",
  next_h="اقرأ أيضًا", nxt=[("teeth-whitening.html", "تبييض الأسنان في 6 أكتوبر"), ("whitening-cost.html", "سعر تبييض الأسنان"), ("teeth-whitening-what-to-expect.html", "إيه اللي بيحصل في جلسة التبييض؟"), ("sensitivity-after-teeth-whitening.html", "الحساسية بعد التبييض"), ("gallery.html", "حالات قبل وبعد")],
  date="آخر تحديث: 23 ديسمبر 2026", src_h="مصادر للقراءة", src_p="مصادر مستقلة (بالإنجليزي) لمعلومات عامة عن العلاج، ومش بديل عن الكشف.",
  wa="أهلاً، عايز أحجز ميعاد مع د. أحمد ناصر – تبييض الأسنان", alt="قبل وبعد تبييض الأسنان مع د. أحمد ناصر في عيادة إنهانسد، 6 أكتوبر", lang="ar",
  person={"name": "د. أحمد ناصر", "alternateName": "Dr. Ahmed Nasser", "jobTitle": "طبيب أسنان ترميمي، بكالوريوس طب وجراحة الفم والأسنان"}),
 "en/": dict(
  title="Dr. Ahmed Nasser | Dentist & Whitening, 6th of October",
  desc="Dr. Ahmed Nasser, founder of Enhanced Dental Clinic and restorative dentist in 6th of October, near Sheikh Zayed. Laser teeth whitening from EGP 3,000.",
  h1="Dr. Ahmed Nasser, Dentist in 6th of October", crumb="Dr. Ahmed Nasser", home="Home", parent="Doctors",
  lead="In short: Dr. Ahmed Nasser is the founder of Enhanced Dental Clinic in 6th of October and a restorative dentist (BDS). Treatments include in-clinic laser teeth whitening, cosmetic fillings, scaling and gum treatment.",
  who="All our dentists and what they treat",
  body=f'''<h2>Teeth whitening with Dr. Ahmed Nasser</h2><p>In-clinic <a href="teeth-whitening.html" {GOLD}>laser teeth whitening</a> starts from EGP 3,000 and is usually one session of under an hour. The final price is confirmed after a quick check of your teeth and gums.</p>
<ol><li>A check of your teeth and gums, with scaling first if there is tartar, so the colour comes out even.</li><li>A protective barrier over your gums.</li><li>Whitening gel applied in cycles and activated with a laser, monitored throughout.</li><li>A shade comparison before and after, and aftercare to keep the result.</li></ol>
<p>If whitening won't help your shade, as with some internal stains or a tooth that darkened after a root canal, we tell you before you start and explain the alternatives.</p>
<h2>Other treatments with Dr. Ahmed</h2><ul><li><a href="cosmetic-fillings.html">Cosmetic fillings</a> matched to your tooth colour.</li><li><a href="scaling-and-polishing.html">Scaling and polishing</a>: EGP 700 to 1,000.</li><li><a href="gum-treatment.html">Gum treatment</a>.</li><li><a href="general-dentistry.html">Check-ups and general dentistry</a>: examination with X-ray, EGP 500.</li></ul>
<h2>What patients wrote about Dr. Ahmed</h2>'''.replace("won't", "won&#x27;t") + quote("Dr. Ahmed Nasser did an excellent job with my fillings and crown. He was very professional, gentle, and attentive to every detail, making the whole experience comfortable and stress-free.", "Google review · December 2026")
   + quote("Excellent performance from Dr. Ahmed Nasser. Well maintained infection control. Not the last time for sure!", "Google review · October 2025") + EN_MORE,
  faq_h="Common questions", faq=[
   ("Who does teeth whitening at Enhanced Dental Clinic?", "Dr. Ahmed Nasser, the clinic's founder and a restorative dentist, with the clinic team."),
   ("How much is teeth whitening with Dr. Ahmed Nasser?", "In-clinic laser whitening starts from EGP 3,000. The final price is confirmed after a quick check. If you need scaling first, it costs EGP 700 to 1,000."),
   ("Where is Dr. Ahmed Nasser's clinic?", "Westgate Business Hub, 2nd floor, Clinic 317, 1st District, 6th of October, near Sheikh Zayed. Open Saturday to Thursday, 2 PM to 10 PM."),
   ("How do I book with Dr. Ahmed Nasser?", "Message us on WhatsApp or call +20 10 33522085 and ask for an appointment with Dr. Ahmed."),
  ],
  note="This page is general information and not a substitute for an examination. If unsure, contact us.",
  next_h="Read next", nxt=[("teeth-whitening.html", "Teeth whitening in 6th of October"), ("whitening-cost.html", "Teeth whitening cost"), ("teeth-whitening-what-to-expect.html", "What to expect at a whitening visit"), ("sensitivity-after-teeth-whitening.html", "Sensitivity after whitening"), ("gallery.html", "Before and after cases")],
  date="Last updated: 23 December 2026", src_h="Sources and further reading", src_p="Independent sources with general information about this treatment. Not a substitute for an examination.",
  wa="Hello, I'd like to book with Dr. Ahmed Nasser – Teeth whitening", alt="Before and after teeth whitening with Dr. Ahmed Nasser at Enhanced Dental Clinic, 6th of October", lang="en",
  person={"name": "Dr. Ahmed Nasser", "alternateName": "د. أحمد ناصر", "jobTitle": "Restorative dentist, BDS"}),
}


def sub1(pat, rep, s, what):
    s, n = re.subn(pat, lambda m: rep, s, count=1, flags=re.S)
    must(n == 1, f"{what} not found"); return s


def ldjson(d): return f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>'


# 1. Dr. Ahmed's page, built from the implant dentist page
for pre, c in PAGES.items():
    s = read(f"{pre}{OLD}.html"); url = f"{SITE}{pre}{NEW}.html"
    a = lambda t: html.escape(t, quote=True)
    s, n = re.subn(r'<script type="application/ld\+json">.*?</script>\n?', "", s, flags=re.S)
    must(n >= 4, "structured data not found")
    head, foot = s[:s.rfind('<footer class="site-footer"')], s[s.rfind('<footer class="site-footer"'):]
    s = head.replace(OLD, NEW)
    s = sub1(r"<title>.*?</title>", f"<title>{esc(c['title'])}</title>", s, "title")
    for attr, key in (('name="description"', "desc"), ('property="og:title"', "title"), ('property="og:description"', "desc")):
        s = sub1(rf'<meta {attr} content="[^"]*">', f'<meta {attr} content="{a(c[key])}">', s, attr)
    clinic = {"@id": SITE + "#clinic"}
    person = {"@type": "Person", "@id": SITE + "#dr-ahmed-nasser", **c["person"], "url": url, "worksFor": clinic,
              "knowsAbout": ["Teeth whitening", "Restorative dentistry", "Cosmetic fillings", "Scaling and polishing"]}
    crumbs = [(c["home"], SITE + pre), (c["parent"], f"{SITE}{pre}doctors.html"), (c["crumb"], url)]
    ctx = {"@context": "https://schema.org"}
    blocks = "\n".join(map(ldjson, [
        {**ctx, "@type": "ProfilePage", "url": url, "name": c["h1"], "inLanguage": c["lang"], "dateCreated": "2026-12-23",
         "dateModified": "2026-12-23", "isPartOf": {"@id": SITE + "#website"}, "mainEntity": person},
        {**ctx, "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": x, "acceptedAnswer": {"@type": "Answer", "text": y}} for x, y in c["faq"]]},
        {**ctx, "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": x, "item": u} for i, (x, u) in enumerate(crumbs, 1)]}]))
    s = s.replace("</head>", blocks + "</head>", 1)
    s = sub1(r'<a href="dental-implants\.html">[^<]*</a> <span>/</span> <span aria-current="page">[^<]*</span>',
             f'<a href="doctors.html">{c["parent"]}</a> <span>/</span> <span aria-current="page">{c["crumb"]}</span>', s, "breadcrumb")
    s = sub1(r'<h1 class="display h1">.*?</h1><p class="lead">.*?</p>', f'<h1 class="display h1">{c["h1"]}</h1><p class="lead">{esc(c["lead"])}</p>', s, "heading")
    faq = "".join(f"<details><summary>{esc(x)}</summary><p>{esc(y)}</p></details>" for x, y in c["faq"])
    nxt = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in c["nxt"])
    src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for u, t in SRC)
    s = sub1(r'<div class="prose rv">.*?</div>\s*<aside',
             f'<div class="prose rv">{c["body"]}<p><a href="doctors.html" {GOLD}>{c["who"]}</a></p>'
             f'<h2>{c["faq_h"]}</h2><div class="faq">{faq}</div><p class="note">{c["note"]}</p><h2>{c["next_h"]}</h2><ul>{nxt}</ul>'
             f'<p class="muted" style="margin-top:28px"><time datetime="2026-12-23">{c["date"]}</time></p>'
             f'<h2>{c["src_h"]}</h2><p class="muted">{c["src_p"]}</p><ul>{src}</ul></div>\n<aside', s, "article")
    up = "../" if pre else ""
    s = sub1(r'<picture>.*?</picture>(?=</div><div class="box">)',
             f'<picture><source type="image/webp" srcset="{up}assets/img/case-2-480.webp 480w, {up}assets/img/case-2.webp 1080w" sizes="(max-width: 700px) 50vw, 33vw">'
             f'<img src="{up}assets/img/case-2.jpg" alt="{a(c["alt"])}" loading="lazy" decoding="async" width="1080" height="1349"></picture>', s, "picture")
    s = sub1(r'(?<=<a class="btn btn-gold" href=")https://wa\.me/201033522085\?text=[^"]*(?=" target="_blank" rel="noopener">(?:(?!</aside>).)*</aside>)',
             "https://wa.me/201033522085?text=" + urllib.parse.quote(c["wa"]), s, "WhatsApp link")
    main = s[s.find("<main"):]
    must(not re.search(r"dental-implants\.html|Atef|عاطف", main), "old content left on Dr. Ahmed's page")
    write(f"{pre}{NEW}.html", s + foot)

# 2. Footer link next to teeth whitening, site-wide
linked = 0
for pre, wh, label in (("", "تبييض الأسنان", "د. أحمد ناصر"), ("en/", "Teeth Whitening", "Dr. Ahmed Nasser")):
    old = f'<li><a href="teeth-whitening.html">{wh}</a></li>'; add = f'<li><a href="{NEW}.html">{label}</a></li>'
    for p in sorted((root / pre).glob("*.html")):
        s = p.read_text(encoding="utf-8"); i = s.rfind('<footer class="site-footer"')
        if i < 0: continue
        if old + add not in s[i:]: s = s[:i] + s[i:].replace(old, old + add, 1)
        linked += add in s[i:]; write(pre + p.name, s)
must(linked >= 100, f"footer matched only {linked} pages")


# 3. "Who treats you" links, reviews, price answers and dates on the whitening pages
def once(s, old, new, what):
    if new in s: return s
    must(s.count(old) == 1, f"{what}: expected 1 match, got {s.count(old)}: {old[:60]!r}")
    return s.replace(old, new)


def add_faq(s, items, what):
    for x, y in items:
        if f"<summary>{x}</summary>" in s: continue
        i = s.find('<div class="faq">'); k = s.find('"@type": "FAQPage", "mainEntity": [')
        must(i > 0 and k > 0, f"{what}: FAQ not found")
        j = s.find("</details>", i) + 10; e = s.find("}}", k) + 2
        item = ", " + json.dumps({"@type": "Question", "name": x, "acceptedAnswer": {"@type": "Answer", "text": y}}, ensure_ascii=False)
        for pos, t in sorted([(j, f"<details><summary>{x}</summary><p>{y}</p></details>"), (e, item)], reverse=True):
            s = s[:pos] + t + s[pos:]
    return s


AR_Q = (quote("بجد تجربة حلوة جداً مع الدكتور في Enhanced Dental Clinic ❤️ عملت teeth whitening والنتيجة عجبتني جداً، فرق واضح في لون الأسنان والابتسامة بقت أحلى. الدكتور كان ذوق جداً وشاطر وشرحلي كل خطوة وكان مهتم إني أكون مرتاحة طول الجلسة.", "تقييم على جوجل · ديسمبر 2026")
        + quote("الدكتور محترم وشاطر جدا وايده خفيفة محستش بأي الم ونتيجة التبييض والتنضيف تحفة والعيادة جميلة ونضيفة ومريحة", "تقييم على جوجل · مايو 2025") + AR_MORE)
EN_Q = (quote("Great experience, had a whitening session. Friendly staff. The doctor is really professional and competent. I highly recommend!", "Google review · November 2026")
        + quote("An absolute amazing experience. I came here for scaling and whitening. The clinic is very clean and sterilization is on the highest standards, I'm impressed!", "Google review · April 2025") + EN_MORE)
AR_H, EN_H = "<h2>مرضى عملوا تبييض عندنا كتبوا إيه؟</h2>", "<h2>What whitening patients wrote</h2>"
AR_TYPES = ('<h2>أنواع تبييض الأسنان وأسعارها</h2><ul><li><strong>تبييض بالليزر في العيادة:</strong> من 3,000 جنيه في إنهانسد. مادة بتركيز أعلى، والفرق بيبان في نفس الجلسة.</li>'
            '<li><strong>تبييض منزلي بإشراف الطبيب:</strong> قوالب على مقاس سنانك ومادة أخف، والنتيجة بتظهر على مدى أيام أو أسابيع. اسأل عنه وعن سعره في الكشف.</li>'
            '<li><strong>معجون وشرائط الصيدلية:</strong> المعجون بيشيل البقع السطحية بس، ومش بديل عن الكشف لو عندك تسوس أو حساسية.</li></ul>')
EN_TYPES = ('<h2>Types of teeth whitening and what they cost</h2><ul><li><strong>In-clinic laser whitening:</strong> from EGP 3,000 at Enhanced. A stronger gel, and you see the difference in the same visit.</li>'
            '<li><strong>Dentist-supervised home whitening:</strong> trays made for your teeth and a milder gel, with results over days or weeks. Ask about it and its price at your check-up.</li>'
            '<li><strong>Pharmacy toothpaste and strips:</strong> toothpaste only lifts surface stains, and neither replaces a check-up if you have decay or sensitivity.</li></ul>')
AR_FAQ = [("سعر جلسة تبييض الأسنان بالليزر كام؟", "جلسة تبييض الأسنان بالليزر في إنهانسد، 6 أكتوبر، بتبدأ من 3,000 جنيه، وغالبًا بتكفي جلسة واحدة. السعر النهائي بيتأكد بعد كشف سريع."),
          ("ليه سعر تبييض الأسنان في مصر بيختلف من عيادة للتانية؟", "بيختلف حسب طريقة التبييض والمادة المستخدمة وعدد الجلسات، وهل تنظيف الجير محسوب ولا لأ. قبل ما تقارن، اسأل السعر شامل إيه بالظبط.")]
EN_FAQ = [("How much is one laser teeth whitening session?", "A laser whitening session at Enhanced, 6th of October, starts from EGP 3,000, and one session is usually enough. The final price is confirmed after a quick check."),
          ("Why do teeth whitening prices in Egypt vary between clinics?", "They depend on the whitening method, the gel used, the number of sessions and whether scaling is included. Before you compare, ask exactly what the price covers.")]

for pre, ar in (("", True), ("en/", False)):
    who = f'<a href="doctors.html" {GOLD}>' + ("الطبيب المعالج: د. أحمد ناصر" if ar else "Who treats you: Dr. Ahmed Nasser")
    who_cost = f'<a href="doctors.html" {GOLD}>مين بيعالجك: د. أحمد ناصر' if ar else who
    faq_old = {"teeth-whitening.html": "<h2>أسئلة شائعة</h2>" if ar else "<h2>Questions patients ask</h2>"}
    for page in ("teeth-whitening.html", "whitening-cost.html", "teeth-whitening-what-to-expect.html", "sensitivity-after-teeth-whitening.html"):
        s = o = read(pre + page); what = pre + page
        w = who_cost if page == "whitening-cost.html" else who
        s = once(s, w, w.replace("doctors.html", NEW + ".html"), what)
        if page == "teeth-whitening.html" and (AR_H if ar else EN_H) not in s:
            q = faq_old[page]; s = once(s, q, (AR_H + AR_Q if ar else EN_H + EN_Q) + q, what)
        if page == "whitening-cost.html":
            t = AR_TYPES if ar else EN_TYPES
            if t not in s:
                h = "<h2>إيه اللي ممكن يغيّر التكلفة؟</h2>" if ar else "<h2>What can change the total</h2>"
                s = once(s, h, t + h, what)
            s = add_faq(s, AR_FAQ if ar else EN_FAQ, what)
            if not ar: s = once(s, '<h1 class="display h1">Teeth Whitening Cost</h1>', '<h1 class="display h1">Teeth Whitening Cost in 6th of October</h1>', what)
        if s != o:
            s = re.sub(r'"dateModified": "2026-12-\d\d"', '"dateModified": "2026-12-23"', s)
            s = re.sub(r'<time datetime="2026-12-\d\d">([^<]*?)\d+ (ديسمبر|December) 2026', r'<time datetime="2026-12-23">\g<1>23 \2 2026', s)
        write(pre + page, s)

# 4. Whitening page titles name the dentist; Sheikh Zayed stays in the description
for path, old, new in (("teeth-whitening.html", "تبييض الأسنان في 6 أكتوبر والشيخ زايد | إنهانسد", "تبييض الأسنان بالليزر في 6 أكتوبر | د. أحمد ناصر – إنهانسد"),
                       ("en/teeth-whitening.html", "Teeth Whitening in 6th of October &amp; Sheikh Zayed | Enhanced", "Teeth Whitening in 6th of October | Dr. Ahmed Nasser")):
    s = read(path); s = s.replace(old, new).replace(old.replace("&amp;", "&"), new)
    must(f"<title>{new}</title>" in s, f"{path}: title not updated"); write(path, s)

# 5. Local link text on the 6th of October page, and Dr. Ahmed's row on the doctors page
for path, old, new in (("dentist-6th-of-october.html", '<li><a href="teeth-whitening.html">تبييض الأسنان</a> –', '<li><a href="teeth-whitening.html">تبييض الأسنان في 6 أكتوبر</a> –'),
                       ("en/dentist-6th-of-october.html", '<li><a href="teeth-whitening.html">Teeth Whitening</a> –', '<li><a href="teeth-whitening.html">Teeth whitening in 6th of October</a> –'),
                       ("doctors.html", "<h3>د. أحمد ناصر<small", f'<h3><a href="{NEW}.html">د. أحمد ناصر</a><small'),
                       ("en/doctors.html", "<h3>Dr. Ahmed Nasser<small", f'<h3><a href="{NEW}.html">Dr. Ahmed Nasser</a><small')):
    write(path, once(read(path), old, new, path))

# 6. Sitemap and llms.txt
s = read("sitemap.xml")
if NEW not in s:
    rows = re.findall(rf"<url><loc>[^<]*{OLD}\.html</loc>.*?</url>", s, re.S)
    must(len(rows) == 2, "sitemap: implant dentist rows not found")
    s = s.replace(rows[1], rows[1] + "\n" + "\n".join(r.replace(OLD, NEW) for r in rows)); write("sitemap.xml", s)
s = read("llms.txt")
if NEW not in s:
    line = next((l for l in s.splitlines() if l.startswith("- [Teeth Whitening](")), None)
    must(line, "llms.txt: whitening line not found")
    write("llms.txt", s.replace(line, f"{line} Treating dentist: Dr. Ahmed Nasser, founder and restorative dentist ({SITE}en/{NEW}.html, Arabic: {SITE}{NEW}.html).", 1))

print(f"whitening and Dr. Ahmed: footer on {linked} pages, {len(changed)} files changed")

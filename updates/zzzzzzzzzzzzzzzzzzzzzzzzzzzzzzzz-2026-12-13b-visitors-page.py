#!/usr/bin/env python3
"""13 Dec 2026: page for visitors to Egypt (EN) and for holiday visitors /
Egyptians abroad (AR), built from the English-speaking dentist page as template.
Also: quiet links from related pages, sitemap + llms.txt entries, EN title for
the prices page and veneer cost page now say Egypt. Idempotent."""
import html, json, os, re, sys, urllib.parse

root = sys.argv[1] if len(sys.argv) > 1 else "public"
BASE = "https://enhanceddentalclinic.com/"
SLUG = "dental-care-for-visitors-to-egypt.html"
TPL = "english-speaking-dentist-6th-of-october.html"
DATE, DATE_EN, DATE_AR = "2026-12-13", "13 December 2026", "13 ديسمبر 2026"
PHONE = '<a href="tel:+201033522085" style="color:var(--gold)"><span class="ltr">010 33522085</span></a>'

EN = dict(
    title="Dental Care for Visitors to Egypt | Enhanced, 6th of October",
    desc="Visiting Egypt and need a dentist? Enhanced in 6th of October, Giza sees visitors in English, same prices as locals. What fits a short stay, emergencies.",
    h1="Dental Care for Visitors to Egypt",
    crumb="Visitors to Egypt",
    alt="Dental care for visitors to Egypt at Enhanced Dental Clinic, 6th of October",
    wa="Hello, I'm visiting Egypt and would like to book a dental appointment",
    lead="In short: if you are visiting Egypt and need a dentist, Enhanced Dental Clinic in 6th of October City, Giza, on the west side of Greater Cairo next to Sheikh Zayed, sees patients in Arabic and English. Many treatments are done in one visit; some need several visits or a few months. Send us your travel dates on WhatsApp when you book, so the dentist can tell you what fits your stay.",
    body=f"""<h2>What fits a short stay</h2>
<p>The number of visits each treatment usually takes, from our treatment pages. Your dentist confirms the number of visits for your case in a written plan after the examination.</p>
<table><thead><tr><th>Treatment</th><th>Usual number of visits</th></tr></thead><tbody>
<tr><td><a href="general-dentistry.html">Check-up with X-ray</a></td><td>One visit</td></tr>
<tr><td><a href="scaling-and-polishing.html">Scaling and polishing</a></td><td>One visit, usually 15 to 30 minutes</td></tr>
<tr><td><a href="teeth-whitening.html">In-clinic teeth whitening</a></td><td>One visit; you see the difference the same day</td></tr>
<tr><td><a href="cosmetic-fillings.html">Tooth-coloured filling</a></td><td>Usually one visit</td></tr>
<tr><td><a href="extractions-wisdom-teeth.html">Extraction, wisdom tooth</a></td><td>Usually one visit, after an X-ray; a few days of soreness afterwards</td></tr>
<tr><td><a href="root-canal-treatment.html">Root canal</a></td><td>Many teeth in one visit; complex canals need two or more</td></tr>
<tr><td><a href="veneers.html">Composite veneers</a></td><td>Often one visit</td></tr>
<tr><td><a href="veneers.html">E.max veneers</a>, <a href="dental-crowns.html">crowns</a>, <a href="dental-bridges.html">bridges</a></td><td>Usually more than one visit</td></tr>
<tr><td><a href="dental-implants.html">Dental implants</a></td><td>The implant is placed, then healing usually takes a few months before the final crown</td></tr>
<tr><td><a href="orthodontics.html">Braces</a>, <a href="clear-aligners.html">clear aligners</a></td><td>Months to a year or longer, with regular visits</td></tr>
</tbody></table>
<h2>Before you travel</h2>
<ul>
<li><strong>Message us on WhatsApp</strong> at {PHONE} in English or Arabic, with your travel dates and what you need.</li>
<li><strong>Bring</strong> any previous X-rays or dental records, and a list of any medicines you take.</li>
<li><strong>Book early in your stay</strong> if your treatment needs more than one visit.</li>
</ul>
<h2>Toothache or a broken tooth during your trip</h2>
<p>Our emergency line is open 24/7 by phone or WhatsApp on {PHONE}. During opening hours (Saturday to Thursday, 2 PM to 10 PM) we see you at the nearest available slot; outside those hours a dentist arranges to open the clinic for you. <a href="emergency-dental-care.html">Emergency dental care</a>.</p>
<p>Go to a hospital emergency department straight away if swelling is spreading to the eye, neck or under the jaw, you have a high fever, you have difficulty breathing, swallowing or opening your mouth, or you have had a blow to the face.</p>
<h2>Prices</h2>
<p>Visitors pay the same prices as Egyptian patients. Prices are listed in Egyptian pounds on our <a href="dental-prices.html">dental prices page</a>, and you can pay by card or in cash in Egyptian pounds, US dollars or euros. You get a written price for your case after the examination, before anything starts.</p>
<h2>Finding us</h2>
<ul>
<li><strong>Address:</strong> Westgate Business Hub, 2nd floor, clinic 317, 1st District, 6th of October City, Giza. Open <a href="contact.html">Google Maps directions</a> from where you are staying for the real drive time.</li>
<li><strong>Hours:</strong> Saturday to Thursday, 2 PM to 10 PM. Closed Friday.</li>
<li><strong>Who treats you:</strong> a specialist for your treatment. See <a href="doctors.html">our dentists</a> and <a href="english-speaking-dentist-6th-of-october.html">English-speaking visits</a>.</li>
<li><strong>Reviews:</strong> 5.0 on Google from 306 reviews.</li>
</ul>""",
    faq=[
        ("Can I see a dentist in Egypt while I'm visiting?", "Yes. Enhanced Dental Clinic in 6th of October City, Giza, sees patients in Arabic and English. Book on WhatsApp on 010 33522085 and tell us your travel dates."),
        ("Can I finish dental treatment during a short trip?", "Often, yes. A check-up, scaling, in-clinic whitening, most fillings and extractions, many root canals and composite veneers usually take one visit. E.max veneers, crowns and bridges usually need more than one visit, and implants need a few months of healing before the final crown."),
        ("Where is the clinic?", "Westgate Business Hub, 2nd floor, clinic 317, 1st District, 6th of October City, Giza, on the west side of Greater Cairo next to Sheikh Zayed. Use Google Maps directions from your hotel for the drive time."),
        ("What if I have a dental emergency at night?", "Call or WhatsApp our 24/7 emergency line on 010 33522085. Outside opening hours a dentist arranges to open the clinic for you. For spreading swelling, high fever or trouble breathing or swallowing, go to a hospital emergency department."),
        ("Do visitors pay more than Egyptian patients?", "No. Visitors pay the same prices as Egyptian patients. All prices are published in English on our dental prices page, and you get a written price for your case after the examination."),
        ("Can I pay in dollars or euros?", "Yes. You can pay by card, or in cash in Egyptian pounds, US dollars or euros. Prices are listed in Egyptian pounds."),
    ],
    read=[("english-speaking-dentist-6th-of-october.html", "English-speaking dentist in 6th of October"), ("dental-prices.html", "Dental prices"), ("emergency-dental-care.html", "Emergency dental care"), ("dentist-sheikh-zayed.html", "Dentist near Sheikh Zayed")],
    updated=f"Last updated: {DATE_EN}",
)

AR = dict(
    title="علاج الأسنان في إجازتك في مصر | إنهانسد 6 أكتوبر",
    desc="جاي مصر زيارة أو إجازة ومحتاج دكتور أسنان؟ إنهانسد في 6 أكتوبر جنب الشيخ زايد: إيه اللي يخلص في زيارة واحدة، الطوارئ، والأسعار بالجنيه.",
    h1="علاج الأسنان في إجازتك في مصر",
    crumb="علاج الأسنان في الإجازة",
    alt="علاج الأسنان للزوار في عيادة إنهانسد، 6 أكتوبر",
    wa="أهلاً، أنا جاي مصر زيارة وعايز أحجز ميعاد أسنان",
    lead="باختصار: لو جاي مصر زيارة أو إجازة، من الخليج أو من أي بلد، عيادة إنهانسد في 6 أكتوبر جنب الشيخ زايد بتستقبلك بالعربي والإنجليزي. علاجات كتير بتخلص في زيارة واحدة، وعلاجات تانية محتاجة أكتر من زيارة أو كام شهر. ابعتلنا مواعيد إجازتك على واتساب وانت بتحجز، علشان الدكتور يقولك إيه اللي يلحق في المدة دي.",
    body=f"""<h2>إيه اللي يلحق في إجازة قصيرة</h2>
<p>عدد الزيارات المعتاد لكل علاج، من صفحات العلاج عندنا. الدكتور بيأكد عدد الزيارات لحالتك في خطة مكتوبة بعد الكشف.</p>
<table><thead><tr><th>العلاج</th><th>عدد الزيارات المعتاد</th></tr></thead><tbody>
<tr><td><a href="general-dentistry.html">كشف بالأشعة</a></td><td>زيارة واحدة</td></tr>
<tr><td><a href="scaling-and-polishing.html">تنضيف الجير والتلميع</a></td><td>زيارة واحدة، غالبًا من 15 لـ 30 دقيقة</td></tr>
<tr><td><a href="teeth-whitening.html">تبييض الأسنان في العيادة</a></td><td>زيارة واحدة، والفرق بيبان في نفس اليوم</td></tr>
<tr><td><a href="cosmetic-fillings.html">حشو تجميلي</a></td><td>غالبًا زيارة واحدة</td></tr>
<tr><td><a href="extractions-wisdom-teeth.html">خلع، ضرس العقل</a></td><td>غالبًا زيارة واحدة بعد الأشعة، وألم خفيف كام يوم بعدها</td></tr>
<tr><td><a href="root-canal-treatment.html">حشو العصب</a></td><td>زيارة واحدة غالبًا، والقنوات الصعبة محتاجة زيارتين أو أكتر</td></tr>
<tr><td><a href="veneers.html">فينير كومبوزيت</a></td><td>غالبًا زيارة واحدة</td></tr>
<tr><td><a href="veneers.html">فينير إي ماكس</a>، <a href="dental-crowns.html">طرابيش</a>، <a href="dental-bridges.html">كباري</a></td><td>غالبًا أكتر من زيارة</td></tr>
<tr><td><a href="dental-implants.html">زراعة الأسنان</a></td><td>بتتزرع الزرعة، وبعدها الالتئام بياخد كام شهر قبل التركيبة النهائية</td></tr>
<tr><td><a href="orthodontics.html">التقويم</a>، <a href="clear-aligners.html">التقويم الشفاف</a></td><td>من كام شهر لسنة أو أكتر، مع زيارات متابعة</td></tr>
</tbody></table>
<h2>قبل ما تيجي</h2>
<ul>
<li><strong>ابعتلنا واتساب</strong> على {PHONE} بالعربي أو الإنجليزي، بمواعيد إجازتك واللي محتاجه.</li>
<li><strong>هات معاك</strong> أي أشعة أو ملف أسنان قديم، وأسماء الأدوية اللي بتاخدها.</li>
<li><strong>احجز في أول إجازتك</strong> لو العلاج محتاج أكتر من زيارة.</li>
</ul>
<h2>لو سنانك وجعتك أو سنة اتكسرت وانت في الإجازة</h2>
<p>خط الطوارئ شغال 24 ساعة بالتليفون أو الواتساب على {PHONE}. في مواعيد العيادة (السبت للخميس من 2 الضهر لـ 10 بالليل) بنشوفك في أقرب ميعاد، وبعد المواعيد الدكتور بيرتب يفتح العيادة علشانك. <a href="emergency-dental-care.html">طوارئ الأسنان</a>.</p>
<p>روح طوارئ المستشفى فورًا لو الورم بيمتد للعين أو الرقبة أو تحت الفك، أو عندك حرارة عالية، أو صعوبة في التنفس أو البلع أو فتح البق، أو اتخبطت في وشك.</p>
<h2>الأسعار</h2>
<p>الزوار بيدفعوا نفس أسعار المرضى المصريين. الأسعار مكتوبة بالجنيه المصري على <a href="dental-prices.html">صفحة أسعار الأسنان</a>، وتقدر تدفع بالكارت أو كاش بالجنيه أو الدولار أو اليورو. بتاخد سعر مكتوب لحالتك بعد الكشف، قبل أي علاج.</p>
<h2>إزاي توصلنا</h2>
<ul>
<li><strong>العنوان:</strong> ويست جيت بيزنس هب، الدور التاني، عيادة 317، الحي الأول، 6 أكتوبر، الجيزة. افتح <a href="contact.html">الاتجاهات على جوجل ماب</a> من مكان إقامتك علشان تعرف وقت المشوار الحقيقي.</li>
<li><strong>المواعيد:</strong> السبت للخميس من 2 الضهر لـ 10 بالليل، والجمعة إجازة.</li>
<li><strong>مين بيعالجك:</strong> أخصائي في العلاج اللي محتاجه. شوف <a href="doctors.html">دكاترة العيادة</a>.</li>
<li><strong>التقييم:</strong> 5.0 على جوجل من 306 تقييم.</li>
</ul>""",
    faq=[
        ("ينفع أكشف أسنان وأنا في مصر زيارة؟", "أيوه. عيادة إنهانسد في 6 أكتوبر، الجيزة، بتستقبل المرضى بالعربي والإنجليزي. احجز على واتساب 010 33522085 وقولنا مواعيد إجازتك."),
        ("ينفع أخلص علاج الأسنان في إجازة قصيرة؟", "غالبًا أيوه. الكشف وتنضيف الجير والتبييض في العيادة وأغلب الحشو والخلع، وحشو العصب في حالات كتير، والفينير الكومبوزيت، بيخلصوا غالبًا في زيارة واحدة. فينير الإي ماكس والطرابيش والكباري محتاجين غالبًا أكتر من زيارة، والزراعة محتاجة كام شهر التئام قبل التركيبة النهائية."),
        ("العيادة فين؟", "ويست جيت بيزنس هب، الدور التاني، عيادة 317، الحي الأول، 6 أكتوبر، الجيزة، جنب الشيخ زايد. افتح الاتجاهات على جوجل ماب من مكان إقامتك."),
        ("لو حصلت طوارئ بالليل أعمل إيه؟", "كلم أو ابعت واتساب لخط الطوارئ 24 ساعة على 010 33522085. بعد مواعيد العيادة الدكتور بيرتب يفتح العيادة. لو الورم بيمتد أو عندك حرارة عالية أو صعوبة في التنفس أو البلع، روح طوارئ المستشفى."),
        ("الزوار بيدفعوا أكتر من المصريين؟", "لأ. الزوار بيدفعوا نفس أسعار المرضى المصريين. كل الأسعار منشورة على صفحة أسعار الأسنان، وبتاخد سعر مكتوب لحالتك بعد الكشف."),
        ("ينفع أدفع بالدولار أو اليورو؟", "أيوه. تقدر تدفع بالكارت، أو كاش بالجنيه المصري أو الدولار أو اليورو، والأسعار مكتوبة بالجنيه."),
    ],
    read=[("english-speaking-dentist-6th-of-october.html", "دكتور أسنان بيتكلم إنجليزي في 6 أكتوبر"), ("dental-prices.html", "أسعار الأسنان"), ("emergency-dental-care.html", "طوارئ الأسنان"), ("dentist-sheikh-zayed.html", "دكتور أسنان لسكان الشيخ زايد")],
    updated=f"آخر تحديث: {DATE_AR}",
)


def esc(t):
    return html.escape(t, quote=True)


def build(lang, d):
    en = lang == "en"
    pre = "en/" if en else ""
    src = os.path.join(root, pre + TPL)
    dst = os.path.join(root, pre + SLUG)
    s = open(src, encoding="utf-8").read()
    other = ("../" + SLUG) if en else ("en/" + SLUG)
    url = BASE + pre + SLUG
    old_title = re.search(r"<title>(.*?)</title>", s).group(1)
    old_desc = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
    s = s.replace("<title>%s</title>" % old_title, "<title>%s</title>" % esc(d["title"]))
    s = s.replace('content="%s"' % old_title, 'content="%s"' % esc(d["title"]))
    s = s.replace('content="%s"' % old_desc, 'content="%s"' % esc(d["desc"]))
    s = s.replace(TPL, SLUG)  # canonical, hreflang, og:url, language links
    # JSON-LD: replace the three blocks
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    art = json.loads(blocks[0])
    art.update(headline=d["h1"], description=d["desc"], datePublished=DATE, dateModified=DATE, mainEntityOfPage=url)
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]}
    bc = json.loads(blocks[2])
    bc["itemListElement"][2].update(name=d["h1"], item=url)
    for old, new in zip(blocks, (art, faq, bc)):
        s = s.replace(old, json.dumps(new, ensure_ascii=False), 1)
    # hero
    s = re.sub(r'(<span aria-current="page">)[^<]*(</span>)', lambda m: m.group(1) + esc(d["crumb"]) + m.group(2), s, count=1)
    s = re.sub(r'<h1 class="display h1">.*?</h1>', '<h1 class="display h1">%s</h1>' % esc(d["h1"]), s, count=1, flags=re.S)
    s = re.sub(r'(<section class="page-hero">.*?<p class="lead">).*?(</p>)', lambda m: m.group(1) + esc(d["lead"]) + m.group(2), s, count=1, flags=re.S)
    # prose
    faq_html = '<h2>%s</h2><div class="faq">' % ("Common questions" if en else "أسئلة شائعة") + "".join(
        "<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in d["faq"]) + "</div>"
    note = ('<p class="note">This article is general information and not a substitute for an examination. If unsure, contact us.</p>' if en
            else '<p class="note">الصفحة دي معلومات عامة ومش بديل عن الكشف. لو مش متأكد، كلّمنا.</p>')
    read = '<h2>%s</h2><ul>' % ("Read next" if en else "اقرأ كمان") + "".join('<li><a href="%s">%s</a></li>' % (h, esc(t)) for h, t in d["read"]) + "</ul>"
    upd = '<p class="muted" style="margin-top:28px"><time datetime="%s">%s</time></p>' % (DATE, d["updated"])
    prose = '<div class="prose rv">' + d["body"] + faq_html + note + read + upd + "</div>"
    s = re.sub(r'<div class="prose rv">.*?</div>\s*(<aside class="aside rv">)', lambda m: prose + "\n" + m.group(1), s, count=1, flags=re.S)
    # aside image alt + first WhatsApp button text
    s = re.sub(r'(<aside class="aside rv">.*?<img [^>]*alt=")[^"]*', lambda m: m.group(1) + esc(d["alt"]), s, count=1, flags=re.S)
    s = re.sub(r'(<aside class="aside rv">.*?https://wa\.me/201033522085\?text=)[^"]*', lambda m: m.group(1) + urllib.parse.quote(d["wa"]), s, count=1, flags=re.S)
    open(dst, "w", encoding="utf-8").write(s)


for lang, d in (("en", EN), ("ar", AR)):
    build(lang, d)

# sitemap
smp = os.path.join(root, "sitemap.xml")
sm = open(smp, encoding="utf-8").read()
if SLUG not in sm:
    alt = '<xhtml:link rel="alternate" hreflang="ar" href="%s%s"/><xhtml:link rel="alternate" hreflang="en" href="%sen/%s"/>' % (BASE, SLUG, BASE, SLUG)
    entries = "".join("<url><loc>%s</loc><lastmod>%s</lastmod>%s</url>\n" % (u, DATE, alt) for u in (BASE + SLUG, BASE + "en/" + SLUG))
    sm = sm.replace("</urlset>", entries + "</urlset>")
    open(smp, "w", encoding="utf-8").write(sm)

# llms.txt: line after the English-speaking dentist entry
lp = os.path.join(root, "llms.txt")
if os.path.exists(lp):
    t = open(lp, encoding="utf-8").read()
    if SLUG not in t:
        line = "- [%s](%sen/%s): %s" % (EN["h1"], BASE, SLUG, EN["desc"])
        t = re.sub(r"(- \[English-Speaking Dentist in 6th of October\]\([^)]*\)[^\n]*\n)", lambda m: m.group(1) + line + "\n", t, count=1)
        if SLUG not in t:
            t = t.rstrip("\n") + "\n" + line + "\n"
        open(lp, "w", encoding="utf-8").write(t)

# quiet links from related pages (once each)
links = {
    "en/english-speaking-dentist-6th-of-october.html": ('<li><a href="dentist-sheikh-zayed.html">Dentist near Sheikh Zayed</a></li>', '<li><a href="%s">Visiting Egypt? Dental care for visitors</a></li>' % SLUG),
    "english-speaking-dentist-6th-of-october.html": ('<li><a href="doctors.html">دكاترة العيادة</a></li>', '<li><a href="%s">جاي مصر زيارة؟ علاج الأسنان في إجازتك</a></li>' % SLUG),
    "en/emergency-dental-care.html": None,
}
for p, pair in links.items():
    fp = os.path.join(root, p)
    if not pair or not os.path.exists(fp):
        continue
    s = open(fp, encoding="utf-8").read()
    if SLUG in s:
        continue
    flat = re.sub(r">\s+<", "><", s)
    if pair[0] in s:
        s = s.replace(pair[0], pair[0] + pair[1], 1)
    elif pair[0] in flat:
        s = flat.replace(pair[0], pair[0] + pair[1], 1)
    else:
        print("link anchor not found in", p)
        continue
    open(fp, "w", encoding="utf-8").write(s)

# prices pages: one quiet line under the intro paragraph area (EN + AR)
for p, txt in (("en/dental-prices.html", '<p class="muted"><a href="%s">Visiting Egypt? What fits a short stay</a></p>' % SLUG),
               ("dental-prices.html", '<p class="muted"><a href="%s">جاي مصر زيارة؟ إيه اللي يلحق في إجازتك</a></p>' % SLUG)):
    fp = os.path.join(root, p)
    s = open(fp, encoding="utf-8").read()
    if SLUG in s:
        continue
    m = re.search(r'(<div class="prose rv">)', s)
    if m:
        s = s[:m.end()] + txt + s[m.end():]
        open(fp, "w", encoding="utf-8").write(s)
    else:
        print("prose not found in", p)

# EN titles that international searchers use ("... in Egypt")
for p, old, new in (
    ("en/dental-prices.html", "Dental Prices in 6th of October (2026) | Enhanced Dental Clinic", "Dental Prices in Egypt 2026: 6th of October Clinic | Enhanced"),
    ("en/veneers-cost.html", "Veneer Cost in 6th of October: EGP 5,000 per Tooth | Enhanced", "Veneer Cost in Egypt, 6th of October: EGP 5,000 per Tooth"),
):
    fp = os.path.join(root, p)
    s = open(fp, encoding="utf-8").read()
    if old in s:
        s = s.replace("<title>%s</title>" % old, "<title>%s</title>" % new).replace('content="%s"' % old, 'content="%s"' % new)
        open(fp, "w", encoding="utf-8").write(s)

# 13 Dec (his answers): same prices for visitors; card, USD and EUR accepted
FAQ_PRICES = {
    "en/dental-prices.html": [("Do visitors from abroad pay different prices?", "No. Visitors pay the same prices as Egyptian patients."),
                              ("Can I pay in dollars or euros?", "Yes. You can pay by card, or in cash in Egyptian pounds, US dollars or euros. Prices are listed in Egyptian pounds.")],
    "dental-prices.html": [("الزوار من بره مصر بيدفعوا أسعار مختلفة؟", "لأ. الزوار بيدفعوا نفس أسعار المرضى المصريين."),
                           ("ينفع أدفع بالدولار أو اليورو؟", "أيوه. تقدر تدفع بالكارت، أو كاش بالجنيه المصري أو الدولار أو اليورو، والأسعار مكتوبة بالجنيه.")],
}
for p, qa in FAQ_PRICES.items():
    fp = os.path.join(root, p)
    s = open(fp, encoding="utf-8").read()
    if qa[1][0] in s:
        continue
    add = "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in qa)
    i = s.find('<div class="faq">')
    if i < 0:
        print("faq not found in", p); continue
    i += len('<div class="faq">')
    s = s[:i] + add + s[i:]
    for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try:
            j = json.loads(blk)
        except ValueError:
            continue
        if j.get("@type") == "FAQPage":
            j["mainEntity"] = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa] + j["mainEntity"]
            s = s.replace(blk, json.dumps(j, ensure_ascii=False), 1)
    open(fp, "w", encoding="utf-8").write(s)
for d, _, fs in os.walk(root):
    for f in fs:
        if f.endswith(".html"):
            fp = os.path.join(d, f)
            s = open(fp, encoding="utf-8").read()
            n = re.sub(r'"currenciesAccepted": *"EGP"', '"currenciesAccepted": "EGP, USD, EUR", "paymentAccepted": "Cash, Credit Card, Debit Card"', s)
            if n != s:
                open(fp, "w", encoding="utf-8").write(n)
print("visitors page done")

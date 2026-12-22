#!/usr/bin/env python3
"""22 Dec 2026: FAQ page for patients travelling from the UAE, Saudi Arabia and
Qatar (formal Arabic + English), built from the visitors page as template.
Linked quietly: visitors page, veneer and implant cost pages, small homepage
footer link. Adds sitemap + llms.txt entries. Prices and visit counts repeat the
published treatment and price pages. Idempotent."""
import html, json, os, re, sys, urllib.parse

root = sys.argv[1] if len(sys.argv) > 1 else "public"
BASE = "https://enhanceddentalclinic.com/"
SLUG = "dental-treatment-egypt-gulf-faq.html"
TPL = "dental-care-for-visitors-to-egypt.html"
DATE = "2026-12-22"
TEL = '<a href="tel:+201033522085" style="color:var(--gold)"><span class="ltr" dir="ltr">+20 10 33522085</span></a>'

EN = dict(
    title="Dental Treatment in Egypt for Gulf Patients: FAQs | Enhanced",
    desc="Travelling from the UAE, Saudi Arabia or Qatar for dental treatment in Egypt? Visits, trips, prices and weekend planning for veneers, implants and crowns.",
    h1="Dental Treatment in Egypt for Gulf Patients: Your Questions",
    crumb="Questions from Gulf patients",
    alt="Treatment room at Enhanced Dental Clinic, 6th of October City, Egypt",
    lead="Short answers for patients travelling from the UAE, Saudi Arabia or Qatar: how many visits to plan for, what it costs, and what can only be decided after an examination in the clinic.",
    wa="Hello, I live in the Gulf and have a question about dental treatment in Egypt. My city is: ",
    sections=[
        ("Planning your trip", [
            ("Can I have dental treatment in Egypt if I live in the Gulf?", "Yes. Enhanced Dental Clinic is in 6th of October City, Greater Cairo, and sees patients in Arabic and English. Message us on WhatsApp on +20 10 33522085 with your city, your travel dates and what you need. The treatment plan is confirmed after an examination and X-ray in the clinic."),
            ("How many days do I need in Egypt for veneers?", "Plan for two to three visits for E.max veneers, because they are made in a laboratory between visits. The number of days between them depends on your case, so ask us before you book your flight. Keep a spare day before you travel home in case an adjustment is needed. Composite veneers are often done in one visit."),
            ("How many trips to Egypt do dental implants need?", "Usually at least two. The implant is placed on the first trip. The final crown is usually fitted after 3 to 6 months of healing. In suitable cases a tooth can be fitted sooner, but this is decided only after the examination and X-ray."),
            ("Can you give me a final treatment plan from photos or an X-ray?", "No. Photos and a recent X-ray help us tell you what to expect, but they cannot replace an examination. Your final plan and price are given in writing after we examine you, before any treatment starts."),
            ("Can I have several treatments in one trip?", "Often, if the order is right. Gum problems, decay and root canal treatment come first. Whitening comes before crowns and veneers, because it does not change the colour of ceramic. How much fits into your stay depends on the examination."),
        ]),
        ("Prices and payment", [
            ("How much do veneers cost in Egypt in riyals or dirhams?", "Veneers at our clinic are EGP 5,000 per tooth. At exchange rates around 22 December 2026, that is roughly 350 Saudi riyals, 340 UAE dirhams or 340 Qatari riyals. Rates change, and the price in Egyptian pounds is the one that applies. The total depends on how many teeth are treated."),
            ("How much does a dental implant with a crown cost for patients from abroad?", "For one tooth, the implant and a German zirconia crown together cost EGP 12,500 with an Egyptian implant, EGP 17,500 with a Korean implant or EGP 19,500 with a Swiss implant. A bone graft, if you need one, is extra. You get the full cost in writing after the examination and X-ray."),
            ("Do Gulf patients pay more, and how can I pay?", "No. Every patient pays the same published prices. You can pay by card, or in cash in Egyptian pounds, US dollars or euros."),
        ]),
        ("From the UAE", [
            ("Can I come from Dubai or Abu Dhabi for a weekend?", "For a short treatment, yes. We are open on Saturday and Sunday from 2 PM to 10 PM. A check-up, scaling, in-clinic whitening or a filling usually takes one visit. E.max veneers, crowns and implants need more time than a weekend."),
            ("Is it worth flying from the UAE for one implant?", "Often it is not. One implant usually means two return flights, plus a place to stay each time, so compare the full cost with a quote from a dentist near you. A trip makes more sense when you need several teeth treated, or when you already visit Egypt regularly."),
        ]),
        ("From Saudi Arabia", [
            ("Which days should I choose if I travel from Riyadh, Jeddah or Dammam?", "We are closed on Friday, so a Friday and Saturday weekend gives you one clinic day. We are open from Saturday to Thursday, 2 PM to 10 PM. For veneers or crowns, plan a longer stay that includes working days."),
            ("Can I combine treatment with a family holiday in Cairo?", "Yes. The clinic opens at 2 PM, so your mornings stay free. Book your first visit at the start of the holiday, not the end. This leaves time for the laboratory and for any adjustment before you fly home."),
        ]),
        ("From Qatar", [
            ("I live in Doha and need work on many teeth. Where do I start?", "Start with a list of everything that bothers you and any recent X-ray, and send both on WhatsApp. At your first visit we examine you, take an X-ray and write a plan with the steps, the timeline and the cost. A large plan may need more than one trip, especially if it includes implants."),
        ]),
        ("Safety, trust and going home", [
            ("How can I check a dentist in Egypt before I travel?", "Ask who will treat you and what their qualifications are. Ask for the name of the material or implant system, the number of visits, what the price includes, and who to contact after you go home. Ask us the same questions. Our dentists are listed by name on our doctors page."),
            ("What if I have a problem after I return home?", "Message us on WhatsApp and describe what you feel. Some problems need a dentist to see you in person, so before you leave Egypt, ask for a copy of your X-rays and the names of the materials used. Go to a hospital emergency department straight away for spreading swelling, a high fever, or difficulty breathing or swallowing."),
        ]),
    ],
    more="Useful pages", read=[("dental-prices.html", "Full price list"), ("veneers.html", "Veneers and smile design"), ("dental-implants.html", "Dental implants"), ("doctors.html", "Our dentists"), (TPL, "Dental care for visitors to Egypt")],
    note="General information, not a substitute for an examination. Your dentist confirms what suits your case.",
    updated="Last updated: 22 December 2026",
    box=("Have another question?", "Send it on WhatsApp and tell us your city.", "Ask on WhatsApp", "Prefer to call?"),
    link="Questions from Gulf patients",
)

AR = dict(
    title="علاج الأسنان في مصر للقادمين من الخليج: أسئلة شائعة | إنهانسد",
    desc="هل تخطط للقدوم من السعودية أو الإمارات أو قطر لعلاج أسنانك في مصر؟ عدد الزيارات والرحلات والأسعار والأيام المناسبة للفينير والزراعة والتلبيسات.",
    h1="علاج الأسنان في مصر للقادمين من الخليج: أسئلة شائعة",
    crumb="أسئلة القادمين من الخليج",
    alt="غرفة العلاج في عيادة إنهانسد، مدينة 6 أكتوبر، مصر",
    lead="إجابات مختصرة للقادمين من السعودية والإمارات وقطر: عدد الزيارات التي تحتاج إليها، والتكلفة، وما الذي لا يمكن تحديده إلا بعد الفحص في العيادة.",
    wa="السلام عليكم، أقيم في الخليج ولدي سؤال عن علاج الأسنان في مصر. مدينتي: ",
    sections=[
        ("التخطيط للرحلة", [
            ("هل يمكنني علاج أسناني في مصر وأنا مقيم في الخليج؟", "نعم. تقع عيادة إنهانسد في مدينة 6 أكتوبر ضمن القاهرة الكبرى، ويتواصل فريقها مع المرضى بالعربية والإنجليزية. راسلنا عبر واتساب على الرقم ‎+20 10 33522085 واذكر مدينتك ومواعيد سفرك وما تحتاج إليه. وتُعتمد خطة العلاج بعد الفحص والأشعة في العيادة."),
            ("كم يومًا أحتاج في مصر لتركيب الفينير؟", "يحتاج فينير الإيماكس عادةً إلى زيارتين أو ثلاث، لأنه يُصنع في المختبر بين الزيارات. ويعتمد عدد الأيام بينها على حالتك، لذلك اسألنا قبل حجز رحلتك. واترك يومًا إضافيًا قبل العودة تحسبًا لأي تعديل. أما فينير الكومبوزيت فيُنجز غالبًا في زيارة واحدة."),
            ("كم رحلة إلى مصر تحتاج زراعة الأسنان؟", "رحلتان على الأقل في العادة. تُوضع الزرعة في الرحلة الأولى، وتُركّب التلبيسة النهائية (التاج) عادةً بعد فترة التئام من 3 إلى 6 أشهر. وفي بعض الحالات المناسبة يمكن تركيب السن في وقت أقرب، ولا يتحدد ذلك إلا بعد الفحص والأشعة."),
            ("هل يمكنكم إعطائي خطة علاج نهائية من الصور أو الأشعة؟", "لا. تساعدنا الصور والأشعة الحديثة على توضيح ما يمكن توقعه، لكنها لا تغني عن الفحص. وتحصل على الخطة النهائية والسعر مكتوبين بعد الفحص وقبل بدء أي علاج."),
            ("هل يمكن إجراء أكثر من علاج في رحلة واحدة؟", "غالبًا نعم، إذا كان الترتيب صحيحًا. نبدأ بمشكلات اللثة والتسوس وعلاج العصب. ويأتي التبييض قبل التلبيسات والفينير، لأنه لا يغيّر لون السيراميك. ويعتمد ما يمكن إنجازه خلال إقامتك على نتيجة الفحص."),
        ]),
        ("الأسعار والدفع", [
            ("كم سعر الفينير في مصر بالريال السعودي أو الدرهم الإماراتي؟", "سعر الفينير في عيادتنا 5,000 جنيه مصري للسن الواحدة. وبحسب أسعار الصرف في 22 ديسمبر 2026، يعادل ذلك تقريبًا 350 ريالًا سعوديًا، أو 340 درهمًا إماراتيًا، أو 340 ريالًا قطريًا. تتغير أسعار الصرف، والسعر المعتمد هو السعر بالجنيه المصري. ويعتمد الإجمالي على عدد الأسنان."),
            ("كم تكلفة زراعة السن مع التلبيسة في مصر للقادمين من الخارج؟", "تبلغ تكلفة السن الواحدة، شاملة الزرعة وتلبيسة الزيركون الألماني (التاج)، 12,500 جنيه مع الزرعة المصرية، و17,500 جنيه مع الزرعة الكورية، و19,500 جنيه مع الزرعة السويسرية. وتُضاف تكلفة زراعة العظم إن احتجت إليها. وتحصل على التكلفة الكاملة مكتوبة بعد الفحص والأشعة."),
            ("هل يدفع القادم من الخليج سعرًا أعلى؟ وكيف أدفع؟", "لا. الأسعار المنشورة واحدة لجميع المرضى. ويمكنك الدفع بالبطاقة، أو نقدًا بالجنيه المصري أو الدولار الأمريكي أو اليورو."),
        ]),
        ("من السعودية", [
            ("ما الأيام المناسبة إذا كنت قادمًا من الرياض أو جدة أو الدمام؟", "العيادة مغلقة يوم الجمعة، لذلك تمنحك عطلة الجمعة والسبت يوم علاج واحدًا. ونستقبل المرضى من السبت إلى الخميس، من الثانية ظهرًا إلى العاشرة مساءً. وللفينير أو التلبيسات خطّط لإقامة أطول تشمل أيام العمل."),
            ("هل يمكنني الجمع بين العلاج وإجازة عائلية في القاهرة؟", "نعم. تفتح العيادة في الثانية ظهرًا، فيبقى صباحك متاحًا. احجز زيارتك الأولى في بداية الإجازة لا في نهايتها، ليتوفر وقت كافٍ لعمل المختبر ولأي تعديل قبل عودتك."),
        ]),
        ("من الإمارات", [
            ("هل تكفي عطلة نهاية الأسبوع إذا كنت قادمًا من دبي أو أبوظبي؟", "نعم، للعلاجات القصيرة. نعمل يومي السبت والأحد من الثانية ظهرًا إلى العاشرة مساءً. ويحتاج الفحص أو تنظيف الجير أو التبييض في العيادة أو الحشوة عادةً إلى زيارة واحدة. أما فينير الإيماكس والتلبيسات والزراعة فتحتاج إلى وقت أطول من عطلة نهاية الأسبوع."),
            ("هل يستحق السفر من الإمارات إلى مصر من أجل زرعة واحدة؟", "في كثير من الأحيان لا. فالزرعة الواحدة تعني عادةً رحلتين ذهابًا وإيابًا مع الإقامة في كل مرة، لذلك قارن التكلفة الكاملة بعرض سعر من طبيب قريب منك. ويصبح السفر أنسب إذا كنت تحتاج إلى علاج عدة أسنان، أو إذا كنت تزور مصر بانتظام."),
        ]),
        ("من قطر", [
            ("أقيم في الدوحة وأحتاج إلى علاج عدة أسنان. من أين أبدأ؟", "ابدأ بقائمة بكل ما يزعجك مع أي أشعة حديثة، وأرسلهما عبر واتساب. وفي زيارتك الأولى نفحصك ونجري الأشعة ونكتب لك خطة توضح الخطوات والمدة والتكلفة. وقد تحتاج الخطة الكبيرة إلى أكثر من رحلة، خصوصًا إذا شملت الزراعة."),
        ]),
        ("الثقة والسلامة والعودة", [
            ("كيف أتحقق من طبيب الأسنان في مصر قبل السفر؟", "اسأل من سيعالجك وما مؤهلاته. واسأل عن اسم المادة أو نظام الزراعة، وعدد الزيارات، وما يشمله السعر، ومن تتواصل معه بعد عودتك. واطرح علينا الأسئلة نفسها. وتجد أسماء أطبائنا في صفحة الأطباء."),
            ("ماذا أفعل إذا حدثت مشكلة بعد عودتي إلى بلدي؟", "راسلنا عبر واتساب واشرح ما تشعر به. وتحتاج بعض المشكلات إلى فحص مباشر لدى طبيب أسنان، لذلك اطلب قبل مغادرة مصر نسخة من الأشعة وأسماء المواد المستخدمة. وتوجّه إلى طوارئ المستشفى فورًا عند انتشار التورم، أو ارتفاع الحرارة، أو صعوبة التنفس أو البلع."),
        ]),
    ],
    more="صفحات مفيدة", read=[("dental-prices.html", "قائمة الأسعار"), ("veneers.html", "الفينير وتصميم الابتسامة"), ("dental-implants.html", "زراعة الأسنان"), ("doctors.html", "أطباء العيادة"), (TPL, "علاج الأسنان لزوار مصر")],
    note="هذه معلومات عامة ولا تغني عن الفحص. ويحدد الطبيب ما يناسب حالتك.",
    updated="آخر تحديث: 22 ديسمبر 2026",
    box=("هل لديك سؤال آخر؟", "أرسله عبر واتساب واذكر مدينتك.", "اسأل عبر واتساب", "تفضّل الاتصال؟"),
    link="أسئلة القادمين من الخليج",
)
esc = html.escape


def sub1(pat, rep, s, what):
    s, n = re.subn(pat, lambda m: rep, s, count=1, flags=re.S)
    if n != 1:
        raise SystemExit("gulf faq: template part not found: " + what)
    return s


def build(d, c):
    lang = "en" if d else "ar"
    url, tpl_url = BASE + d + SLUG, BASE + d + TPL
    s = open(os.path.join(root, d, TPL), encoding="utf-8").read()
    old_title = re.search(r"<title>(.*?)</title>", s, re.S).group(1)
    s = s.replace(old_title, esc(c["title"]))
    old_desc = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
    s = s.replace('content="%s"' % old_desc, 'content="%s"' % esc(c["desc"]))
    # own URL, alternates and language switch
    head, body = s.split("</head>", 1)
    head = head.replace(TPL, SLUG)
    body = re.sub(r'(<a class="(?:lang|small)" href="[^"]*)' + re.escape(TPL), r"\g<1>" + SLUG, body)
    # structured data
    graph = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', head, re.S)]
    qs = [q for _, items in c["sections"] for q in items]
    page = {"@context": "https://schema.org", "@type": "FAQPage", "@id": url + "#faq", "url": url, "name": c["h1"],
            "description": c["desc"], "inLanguage": lang, "datePublished": DATE, "dateModified": DATE,
            "publisher": {"@id": BASE + "#clinic"},
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]}
    crumb = [g for g in graph if g.get("@type") == "BreadcrumbList"][0]
    crumb["itemListElement"][-1].update(name=c["crumb"], item=url)
    crumb["itemListElement"][1].update(name="Dental care for visitors to Egypt" if d else "علاج الأسنان لزوار مصر", item=tpl_url)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", head, flags=re.S)
    ld = "".join('<script type="application/ld+json">%s</script>\n' % json.dumps(x, ensure_ascii=False) for x in (page, crumb))
    s = head + ld + "</head>" + body
    # hero
    hero = re.search(r'<section class="page-hero">.*?</section>', s, re.S).group(0)
    new = sub1(r"<h1[^>]*>.*?</h1>", '<h1 class="display h1">%s</h1>' % esc(c["h1"]), hero, "h1")
    new = sub1(r'<p class="lead">.*?</p>', '<p class="lead">%s</p>' % esc(c["lead"]), new, "lead")
    new = sub1(r'<span aria-current="page">.*?</span>', '<span aria-current="page">%s</span>' % esc(c["crumb"]), new, "crumb")
    new = sub1(r'<a href="dentist-6th-of-october\.html">.*?</a>', '<a href="%s">%s</a>' % (TPL, "Visitors to Egypt" if d else "زوار مصر"), new, "parent crumb")
    s = s.replace(hero, new)
    # body
    prose = "".join('<h2>%s</h2><div class="faq">%s</div>' % (esc(h), "".join(
        "<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a).replace("+20 10 33522085", TEL).replace("‎<a", "<a")) for q, a in items))
        for h, items in c["sections"])
    prose += '<p class="note">%s</p><h2>%s</h2><ul>%s</ul>' % (esc(c["note"]), esc(c["more"]), "".join('<li><a href="%s">%s</a></li>' % (h, esc(t)) for h, t in c["read"]))
    prose += '<p class="muted" style="margin-top:28px"><time datetime="%s">%s</time></p>' % (DATE, c["updated"])
    s = sub1(r'<div class="prose rv">.*?</div>\s*(?=<aside)', '<div class="prose rv">' + prose + "</div>\n", s, "prose")
    # side box: same design, own words
    aside = re.search(r"<aside.*?</aside>", s, re.S).group(0)
    b = c["box"]
    na = sub1(r"<h3>.*?</h3><p>.*?</p>", "<h3>%s</h3><p>%s</p>" % (esc(b[0]), esc(b[1])), aside, "box")
    na = sub1(r"wa\.me/201033522085\?text=[^\"]*", "wa.me/201033522085?text=" + urllib.parse.quote(c["wa"]), na, "wa")
    na = sub1(r"</svg>[^<]*</a>", "</svg>%s</a>" % esc(b[2]), na, "wa label")
    na = sub1(r"</a><p>[^<]*<a href=\"tel:.*?</a></p>", "</a><p>%s %s</p>" % (esc(b[3]), TEL), na, "call")
    na = re.sub(r'alt="[^"]*"', 'alt="%s"' % esc(c["alt"]), na, count=1)
    s = s.replace(aside, na)
    # the box above is the only call to action on this page
    s = sub1(r'<section class="section cta">.*?</section>', "", s, "cta")
    # page-only template fixes for Gulf readers (other pages keep the site template)
    s = s.replace('<span class="ltr">010 33522085</span>', '<span class="ltr" dir="ltr">+20 10 33522085</span>')
    if not d:
        s = s.replace("احجز ميعادك", "احجز موعدك").replace(">انتقل للمحتوى<", ">انتقل إلى المحتوى<")
        book = urllib.parse.quote("السلام عليكم، أرغب في حجز موعد")
        s = re.sub(r"wa\.me/201033522085\?text=([^\"]*)", lambda m: m.group(0) if urllib.parse.unquote(m.group(1)) == AR["wa"]
                   else "wa.me/201033522085?text=" + book, s)
        s = re.sub(r'<p class="foot-tag">[^<]*</p>', '<p class="foot-tag">عيادة أسنان تُشعرك بأنك في بيتك.</p>', s)
        foot = re.search(r'<footer class="site-footer">.*?</footer>', s, re.S).group(0)
        s = s.replace(foot, foot.replace("حشو العصب", "علاج العصب").replace("دكتور أسنان لسكان", "طبيب أسنان لسكان"))
        for bad in ("ميعاد", "عايز", "أهلاً، "):
            if bad in s:
                print("gulf faq: Egyptian wording left on Arabic page: " + bad)
    open(os.path.join(root, d, SLUG), "w", encoding="utf-8").write(s)


def edit(rel, old, new, what):
    p = os.path.join(root, rel)
    s = open(p, encoding="utf-8").read()
    if SLUG in s:
        return
    if s.count(old) != 1:
        print("gulf faq: link anchor not found once in", rel, what, s.count(old)); return
    open(p, "w", encoding="utf-8").write(s.replace(old, new))


for d, c in (("", AR), ("en/", EN)):
    build(d, c)
    a = '<a href="%s">%s</a>' % (SLUG, c["link"])
    # visitors page: first item in "Read next"
    p = os.path.join(root, d, TPL)
    s = open(p, encoding="utf-8").read()
    if SLUG not in s:
        m = '<li><a href="english-speaking-dentist-6th-of-october.html">'
        i = s.rfind(m)
        if i > 0:
            open(p, "w", encoding="utf-8").write(s[:i] + "<li>" + a + "</li>" + s[i:])
        else:
            print("gulf faq: visitors anchor missing", d)
    for f in ("veneers-cost.html", "dental-implant-cost.html"):
        s = open(os.path.join(root, d, f), encoding="utf-8").read()
        m = re.search(r'<p><a href="dental-care-for-visitors-to-egypt\.html">[^<]*</a>(?=</p>)', s)
        if m:
            edit(d + f, m.group(0), m.group(0) + " · " + a, "cost")
        else:
            print("gulf faq: cost anchor missing", d + f)
    s = open(os.path.join(root, d, "index.html"), encoding="utf-8").read()
    m = re.search(r'<li><a class="foot-privacy"', s)
    if m:
        edit(d + "index.html", m.group(0), '<li><a href="%s" style="font-size:.82em;opacity:.7">%s</a></li>' % (SLUG, c["link"]) + m.group(0), "footer")

p = os.path.join(root, "sitemap.xml")
s = open(p, encoding="utf-8").read()
if SLUG not in s:
    alt = '<xhtml:link rel="alternate" hreflang="ar" href="%s"/><xhtml:link rel="alternate" hreflang="en" href="%s"/>' % (BASE + SLUG, BASE + "en/" + SLUG)
    add = "".join("<url><loc>%s</loc><lastmod>%s</lastmod>%s</url>\n" % (BASE + d + SLUG, DATE, alt) for d in ("", "en/"))
    open(p, "w", encoding="utf-8").write(s.replace("</urlset>", add + "</urlset>"))
p = os.path.join(root, "llms.txt")
s = open(p, encoding="utf-8").read()
if SLUG not in s:
    m = re.search(r"^- \[Dental Care for Visitors to Egypt\].*$", s, re.M)
    if m:
        s = s.replace(m.group(0), m.group(0) + "\n- [%s](%s): %s\n- [%s](%s): %s" % (EN["h1"], BASE + "en/" + SLUG, EN["desc"], AR["h1"], BASE + SLUG, AR["desc"]))
        open(p, "w", encoding="utf-8").write(s)
print("gulf faq: built")

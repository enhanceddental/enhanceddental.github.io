#!/usr/bin/env python3
"""AEO/GEO pass (2 Dec 2026): makes every service page easier for AI answer
engines (Google AI Mode/Overviews, ChatGPT, Gemini, Perplexity, Copilot) to
quote correctly.

- "At a glance" fact box at the top of each treatment page (where, who treats
  you, price, visits, booking), AR + EN.
- Service JSON-LD on every treatment page, linked to the clinic entity, with
  owner-verified prices (2 Dec 2026) where we have them.
- Root canal price answer updated with the verified starting price.
- New pages: general dentistry and a price list (AR + EN), built from the
  scaling page template; added to sitemap, footer and llms.txt.
- Clinic-level FAQ (with FAQPage schema) on both home pages.
- Clinic schema: Arabic name variants, new-patient and currency facts.

Prices verified by the owner on 2 Dec 2026. Idempotent: every insert is
guarded by a marker comment."""
import html, json, os, re, sys, urllib.parse

root = sys.argv[1] if len(sys.argv) > 1 else "public"
BASE = "https://enhanceddentalclinic.com/"
CLINIC = {"@id": BASE + "#clinic"}
AREAS = [{"@type": "City", "name": "6th of October City"}, {"@type": "City", "name": "Sheikh Zayed City"}]
MARK = "<!--aeo-glance-->"
CSS = ('<style>.aeo-facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px 32px;margin:18px 0 8px;'
       'padding:24px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}'
       '.aeo-facts dt{font:400 11px/1.4 var(--f-body-lat);letter-spacing:.22em;text-transform:uppercase;color:var(--faint)}'
       '[dir=rtl] .aeo-facts dt{font:400 13px/1.4 var(--f-body-ar);letter-spacing:0}'
       '.aeo-facts dd{margin:6px 0 0;color:var(--cream)}@media(max-width:720px){.aeo-facts{grid-template-columns:1fr}}</style>')


def esc(s):
    return html.escape(s, quote=True)


def rd(rel):
    p = os.path.join(root, rel)
    return open(p, encoding="utf-8").read() if os.path.exists(p) else None


def wr(rel, s):
    open(os.path.join(root, rel), "w", encoding="utf-8").write(s)


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"


def pre(lang):
    return "en/" if lang == "en" else ""


# ---------------------------------------------------------------- facts
WHERE = {
    "en": 'Westgate Business Hub, 2nd floor, Clinic 317, 1st District, 6th of October City (near Sheikh Zayed)',
    "ar": "ويست جيت بيزنس هب، الدور التاني، عيادة 317، الحي الأول، 6 أكتوبر (قريب من الشيخ زايد)",
}
BOOK = {
    "en": 'WhatsApp or call <a href="tel:+201033522085" style="color:var(--gold)"><span class="ltr">010 33522085</span></a>, open daily 2–10 PM',
    "ar": 'واتساب أو اتصال على <a href="tel:+201033522085" style="color:var(--gold)"><span class="ltr">010 33522085</span></a>، مفتوحين يوميًا من 2 لـ 10 م',
}
QUOTE = {"en": "Written price after the examination, before anything starts",
         "ar": "سعر مكتوب بعد الكشف، قبل ما نبدأ أي خطوة"}
LABELS = {
    "en": ("At a glance", "Where", "Who treats you", "Price", "Visits", "Book"),
    "ar": ("باختصار", "فين", "مين بيعالجك", "السعر", "عدد الزيارات", "الحجز"),
}

# slug: (service name EN, serviceType, doctor EN, doctor AR, price EN, price AR,
#        visits EN, visits AR, offer dict or None)
S = {
 "teeth-whitening": ("Teeth Whitening", "Teeth whitening",
   "Dr. Ahmed Nasser and the clinic team", "د. أحمد ناصر وفريق العيادة",
   "From EGP 3,000 for in-clinic whitening", "من 3,000 جنيه للتبييض في العيادة",
   "Usually one in-clinic session", "غالبًا جلسة واحدة في العيادة", None),
 "veneers": ("E.max Veneers", "Dental veneers",
   "Dr. Shada Gamal, prosthodontist & aesthetic specialist", "د. شذى جمال، أخصائية التركيبات وتجميل الأسنان",
   'EGP 5,000 per tooth (<a href="veneers-cost.html" style="color:var(--gold)">price details</a>)', 'الفينير بـ 5,000 جنيه للسنة (<a href="veneers-cost.html" style="color:var(--gold)">تفاصيل السعر</a>)',
   "Usually 2–3 visits, because veneers are made in the lab", "غالبًا 2 لـ 3 زيارات، لأن الفينير بيتعمل في المعمل",
   {"price": 5000, "unit": "per tooth"}),
 "dental-implants": ("Dental Implants", "Dental implant",
   "Dr. Mahmoud Atef, oral surgeon & implantologist", "د. محمود عاطف، جراح فم وأخصائي زراعة",
   'Implant from EGP 6,000 (Egyptian), 11,000 (Korean), 13,000 (Swiss), plus EGP 6,500 for the German zirconia crown (<a href="dental-implant-cost.html" style="color:var(--gold)">price details</a>)',
   'الزرعة من 6,000 جنيه (مصري)، 11,000 (كوري)، 13,000 (سويسري)، والطربوش الزيركون الألماني 6,500 جنيه (<a href="dental-implant-cost.html" style="color:var(--gold)">تفاصيل السعر</a>)',
   "Implant placed in one visit; the final crown follows after a few months of healing", "الزرعة في زيارة، والتركيبة النهائية بعد كام شهر من الالتئام",
   {"min": 6000, "max": 13000}),
 "root-canal-treatment": ("Root Canal Treatment", "Root canal treatment",
   "Dr. Momen Gabr, endodontist", "د. مؤمن جبر، أخصائي علاج الجذور",
   "From EGP 3,000, depending on the tooth and number of canals", "من 3,000 جنيه، حسب السنة وعدد القنوات",
   "Often one visit; complex canals need two or more", "غالبًا زيارة واحدة، والقنوات الصعبة بتاخد زيارتين أو أكتر",
   {"min": 3000}),
 "scaling-and-polishing": ("Scaling and Polishing", "Dental scaling and polishing",
   "The clinic team", "فريق العيادة",
   "EGP 700–1,000", "من 700 لـ 1,000 جنيه",
   "One visit; recommended every six months", "زيارة واحدة، وبننصح بيه كل 6 شهور",
   {"min": 700, "max": 1000}),
 "cosmetic-fillings": ("Cosmetic Fillings", "Dental filling",
   "Dr. Ahmed Nasser, restorative dentist", "د. أحمد ناصر، طبيب أسنان ترميمي",
   "From EGP 1,500 per tooth", "من 1,500 جنيه للسنة",
   "Usually one visit", "غالبًا زيارة واحدة",
   {"min": 1500, "unit": "per tooth"}),
 "dental-crowns": ("Dental Crowns and Bridges", "Dental crown",
   "Dr. Shada Gamal, prosthodontist & aesthetic specialist", "د. شذى جمال، أخصائية التركيبات وتجميل الأسنان",
   "On a natural tooth: EGP 5,400 (German material) or EGP 3,400 (Korean material). Crown on an implant: EGP 6,500", "على سنة طبيعية: 5,400 جنيه (خامة ألماني) أو 3,400 جنيه (خامة كوري). طربوش على زرعة: 6,500 جنيه",
   "Usually two visits", "غالبًا زيارتين",
   {"min": 3400, "max": 5400, "unit": "per crown"}),
 "orthodontics": ("Orthodontics (Braces)", "Orthodontic treatment",
   "Dr. Ramy Mohamed and Dr. Assem Sharabash, orthodontists", "د. رامي محمد ود. عاصم شرباش، أخصائيين تقويم",
   "Depends on the case; written plan with the cost after the examination and X-rays", "بيعتمد على الحالة، وبتاخد خطة مكتوبة فيها التكلفة بعد الكشف والأشعة",
   "Regular follow-ups over several months up to about two years, depending on the case", "متابعات دورية من كام شهر لحد حوالي سنتين، حسب الحالة", None),
 "clear-aligners": ("Clear Aligners", "Clear aligner treatment",
   "Dr. Ramy Mohamed and Dr. Assem Sharabash, orthodontists", "د. رامي محمد ود. عاصم شرباش، أخصائيين تقويم",
   "Depends on the case; written plan with the cost after the examination", "بيعتمد على الحالة، وبتاخد خطة مكتوبة فيها التكلفة بعد الكشف",
   "Depends on the case; follow-ups every few weeks", "حسب الحالة، مع متابعة كل كام أسبوع", None),
 "kids-dentistry": ("Pediatric Dentistry", "Pediatric dentistry",
   "Dr. Fatma Hesham, pediatric dentist", "د. فاطمة هشام، طبيبة أسنان أطفال",
   None, None,
   "The first visit focuses on a check-up and helping your child feel comfortable", "أول زيارة بتكون كشف وتعوّد الطفل على العيادة", None),
 "gum-treatment": ("Gum Treatment", "Periodontal treatment",
   "The clinic team", "فريق العيادة",
   None, None,
   "Depends on the gums; deep cleaning can take one or more visits", "حسب حالة اللثة، والتنظيف العميق ممكن ياخد زيارة أو أكتر", None),
 "extractions-wisdom-teeth": ("Tooth Extraction and Wisdom Teeth", "Tooth extraction",
   "Dr. Mahmoud Atef, oral surgeon", "د. محمود عاطف، جراح فم",
   None, None,
   "Usually one visit, after an X-ray", "غالبًا زيارة واحدة بعد الأشعة", None),
 "emergency-dental-care": ("Emergency Dental Care", "Emergency dental care",
   "Dr. Ahmed Nasser and the clinic team", "د. أحمد ناصر وفريق العيادة",
   None, None,
   "Same-day help where possible; 24/7 emergency line by phone or WhatsApp", "بنحاول نشوفك في نفس اليوم، وخط طوارئ 24 ساعة بالتليفون أو واتساب", None),
 "hollywood-smile": ("Hollywood Smile", "Smile design",
   "Dr. Shada Gamal, prosthodontist & aesthetic specialist", "د. شذى جمال، أخصائية التركيبات وتجميل الأسنان",
   'Veneers EGP 5,000 per tooth; total depends on the number of teeth', 'الفينير بـ 5,000 جنيه للسنة، والإجمالي حسب عدد الأسنان',
   "Usually 2–3 visits after planning", "غالبًا 2 لـ 3 زيارات بعد التخطيط",
   {"price": 5000, "unit": "per tooth"}),
 "cosmetic-dentistry": ("Cosmetic Dentistry", "Cosmetic dentistry",
   "Dr. Ahmed Nasser and Dr. Shada Gamal", "د. أحمد ناصر ود. شذى جمال",
   'Whitening from EGP 3,000, veneers EGP 5,000 per tooth (<a href="dental-prices.html" style="color:var(--gold)">all prices</a>)',
   'التبييض من 3,000 جنيه، والفينير بـ 5,000 جنيه للسنة (<a href="dental-prices.html" style="color:var(--gold)">كل الأسعار</a>)',
   "Depends on the treatment you choose", "حسب العلاج اللي تختاره", None),
}


def glance(slug, lang):
    f = S[slug]
    L = LABELS[lang]
    en = lang == "en"
    doc = f[2] if en else f[3]
    price = (f[4] if en else f[5]) or QUOTE[lang]
    visits = f[6] if en else f[7]
    rows = [(L[3], price), (L[4], esc(visits)), (L[1], WHERE[lang]), (L[5], BOOK[lang])]
    dl = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (esc(a), b) for a, b in rows)
    return MARK + '<h2>%s</h2><dl class="aeo-facts">%s</dl>' % (esc(L[0]), dl)


def service_ld(slug, lang):
    f = S[slug]
    url = BASE + pre(lang) + slug + ".html"
    o = {"@context": "https://schema.org", "@type": "Service", "@id": url + "#service",
         "name": f[0], "serviceType": f[1], "url": url, "inLanguage": lang,
         "provider": CLINIC, "areaServed": AREAS,
         "availableChannel": {"@type": "ServiceChannel", "servicePhone": {"@type": "ContactPoint", "telephone": "+201033522085"},
                              "serviceUrl": BASE + pre(lang) + "book.html"}}
    off = f[8]
    if off:
        ps = {"@type": "UnitPriceSpecification" if "unit" in off else "PriceSpecification", "priceCurrency": "EGP"}
        if "price" in off:
            ps["price"] = off["price"]
        if "min" in off:
            ps["minPrice"] = off["min"]
        if "max" in off:
            ps["maxPrice"] = off["max"]
        if "unit" in off:
            ps["unitText"] = off["unit"]
        o["offers"] = {"@type": "Offer", "priceCurrency": "EGP", "priceSpecification": ps,
                       "validFrom": "2026-12-02"}
    return ld(o)


def add_glance_and_schema(slug, lang):
    rel = pre(lang) + slug + ".html"
    s = rd(rel)
    if s is None or MARK in s:
        return
    # after the "Who treats you" lead if present, else at the start of the prose
    m = re.search(r'<div class="prose rv">(<p class="lead" style="margin:0 0 28px">.*?</p>)?', s, re.S)
    if not m:
        print("aeo: no prose in", rel)
        return
    s = s[:m.end()] + glance(slug, lang) + s[m.end():]
    s = s.replace("</head>", CSS + "\n</head>", 1)
    # root canal Service schema comes from 2026-12-02n-root-canal-price.py
    if '"@type": "Service"' not in s and slug != "root-canal-treatment":
        s = s.replace("</head>", service_ld(slug, lang) + "\n</head>", 1)
    wr(rel, s)
    print("aeo glance:", rel)


# ---------------------------------------------------------------- root canal price
RCT = {
 "en": ("How much does root canal treatment cost?",
        "At Enhanced Dental Clinic root canal treatment starts from EGP 3,000. The final price depends on the tooth (front tooth or molar), the number of canals and whether a crown is needed afterwards, and we confirm it after the X-ray before we start."),
 "ar": ("حشو العصب بكام؟",
        "حشو العصب في عيادة إنهانسد بيبدأ من 3,000 جنيه. السعر النهائي بيختلف حسب السنة (أمامية ولا ضرس) وعدد القنوات ولو محتاجة طربوش بعدها، وبنأكده بعد الأشعة قبل ما نبدأ."),
}


def rct_price():
    for lang, (q, a) in RCT.items():
        rel = pre(lang) + "root-canal-treatment.html"
        s = rd(rel)
        if s is None or esc(a) in s:
            continue
        qe = re.escape(esc(q))
        s2 = re.sub(r'(<summary>%s</summary><p>)[^<]*(</p>)' % qe, lambda m: m.group(1) + esc(a) + m.group(2), s, count=1)
        s2 = re.sub(r'("name": "%s", "acceptedAnswer": \{"@type": "Answer", "text": ")[^"]*(")' % re.escape(q),
                    lambda m: m.group(1) + a + m.group(2), s2, count=1)
        if s2 != s:
            wr(rel, s2)
            print("aeo rct price:", rel)
    # cost guide: verified price up front
    for lang, txt in (("en", "<p><strong>At Enhanced Dental Clinic, root canal treatment starts from EGP 3,000</strong> (verified December 2026). The exact price depends on the factors below and is confirmed after the X-ray.</p>"),
                      ("ar", "<p><strong>حشو العصب في عيادة إنهانسد بيبدأ من 3,000 جنيه</strong> (أسعار ديسمبر 2026). السعر بالظبط بيعتمد على العوامل اللي تحت وبنأكده بعد الأشعة.</p>")):
        rel = pre(lang) + "root-canal-cost.html"
        s = rd(rel)
        if s is None or "<!--aeo-rct-->" in s:
            continue
        s = s.replace('<div class="prose rv">', '<div class="prose rv"><!--aeo-rct-->' + txt, 1)
        wr(rel, s)


# ---------------------------------------------------------------- clinic schema
def clinic_schema_all():
    import glob
    for p in glob.glob(os.path.join(root, "*.html")) + glob.glob(os.path.join(root, "en", "*.html")):
        s = open(p, encoding="utf-8").read()
        if '"isAcceptingNewPatients"' in s or '"@id": "https://enhanceddentalclinic.com/#clinic", "url"' not in s:
            continue
        s2 = s.replace('"alternateName": "إنهانسد لطب الأسنان", "telephone"',
                       '"alternateName": ["إنهانسد لطب الأسنان", "عيادة إنهانسد لطب الأسنان", "Enhanced Clinic", "Enhanced Dental Clinic 6th of October"], "telephone"', 1)
        s2 = s2.replace('"knowsLanguage": ["ar", "en"]',
                        '"knowsLanguage": ["ar", "en"], "isAcceptingNewPatients": true, "currenciesAccepted": "EGP", "slogan": "A dental clinic that feels just like home."', 1)
        if s2 != s:
            open(p, "w", encoding="utf-8").write(s2)


# ---------------------------------------------------------------- new pages
TPL = "scaling-and-polishing"
WA_PREFIX = {"en": "Hello, I'd like to book an appointment (via website) – ", "ar": "أهلاً، عايز أحجز ميعاد (من الموقع) – "}


def build_page(slug, lang, p):
    rel = pre(lang) + slug + ".html"
    s = rd(pre(lang) + TPL + ".html")
    if s is None or rd(rel) is not None:
        return
    url = BASE + rel
    t = esc(p["title"]); d = esc(p["desc"])
    s = re.sub(r"<title>.*?</title>", "<title>%s</title>" % t, s, count=1, flags=re.S)
    for a in ('property="og:title"', 'name="twitter:title"'):
        s = re.sub(r'(<meta %s content=")[^"]*(")' % re.escape(a), lambda m: m.group(1) + t + m.group(2), s, count=1)
    for a in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
        s = re.sub(r'(<meta %s content=")[^"]*(")' % re.escape(a), lambda m: m.group(1) + d + m.group(2), s, count=1)
    s = s.replace(TPL + ".html", slug + ".html")
    # nav: this page is not "treatments" for the price list
    s = re.sub(r'<nav class="crumbs".*?</nav>',
               '<nav class="crumbs" aria-label="Breadcrumb" style="margin-bottom:28px"><a href="index.html">%s</a> <span>/</span> <a href="treatments.html">%s</a> <span>/</span> <span aria-current="page">%s</span></nav>'
               % (p["crumb_home"], p["crumb_parent"], esc(p["h1"])), s, count=1, flags=re.S)
    s = re.sub(r'<h1 class="display h1">.*?</h1>', '<h1 class="display h1">%s</h1>' % esc(p["h1"]), s, count=1, flags=re.S)
    s = re.sub(r'(<section class="page-hero">.*?)<p class="lead">.*?</p>', lambda m: m.group(1) + '<p class="lead">%s</p>' % esc(p["lead"]), s, count=1, flags=re.S)
    s = re.sub(r'<div class="ghost" aria-hidden="true">.*?</div>', '<div class="ghost" aria-hidden="true">%s</div>' % esc(p["h1"]), s, count=1, flags=re.S)
    faq = "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in p["faqs"])
    prose = ('<div class="prose rv">' + p["body"] + '<h2>%s</h2><div class="faq">%s</div>' % (p["faq_h"], faq) +
             '<p class="muted" style="margin-top:28px"><time datetime="2026-12-02">%s</time></p></div>\n' % p["updated"])
    s = re.sub(r'<div class="prose rv">.*?</div>\s*(?=<aside)', lambda m: prose, s, count=1, flags=re.S)
    s = re.sub(r'(<img src="[^"]*tx-scaling\.jpg" alt=")[^"]*', lambda m: m.group(1) + esc(p["h1"]), s, count=1)
    s = re.sub(r'(wa\.me/201033522085\?text=)[^"]*', lambda m: m.group(1) + urllib.parse.quote(WA_PREFIX[lang] + p["h1"], safe=""), s, count=1)
    # JSON-LD: replace all blocks
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", s, flags=re.S)
    home = BASE + pre(lang)
    blocks = [
        {"@context": "https://schema.org", "@type": "MedicalWebPage", "url": url, "name": p["title"], "inLanguage": lang,
         "dateModified": "2026-12-02", "publisher": CLINIC, "isPartOf": {"@id": BASE + "#website"}, "about": p.get("about", CLINIC)},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faqs"]]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": p["crumb_home"], "item": home},
            {"@type": "ListItem", "position": 2, "name": p["crumb_parent"], "item": home + "treatments.html"},
            {"@type": "ListItem", "position": 3, "name": p["h1"], "item": url}]},
    ] + p.get("extra_ld", [])
    s = s.replace("</head>", "".join(ld(b) + "\n" for b in blocks) + "</head>", 1)
    wr(rel, s)
    print("aeo page:", rel)


def table(rows, head):
    th = "".join('<th style="text-align:start;padding:10px 12px;border-bottom:1px solid var(--line);color:var(--gold)">%s</th>' % esc(h) for h in head)
    tr = "".join("<tr>%s</tr>" % "".join('<td style="padding:10px 12px;border-bottom:1px solid var(--line)">%s</td>' % c for c in r) for r in rows)
    return '<div style="overflow-x:auto;margin:0 0 28px"><table style="width:100%%;border-collapse:collapse;font-size:15px"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (th, tr)


PRICE_ROWS = {
 "en": [
  ('<a href="teeth-whitening.html" style="color:var(--gold)">Teeth whitening</a> (in-clinic)', "From EGP 3,000", "Final price after a quick check"),
  ('<a href="scaling-and-polishing.html" style="color:var(--gold)">Scaling and polishing</a>', "EGP 700–1,000", "Depends on the amount of tartar"),
  ('<a href="cosmetic-fillings.html" style="color:var(--gold)">Tooth-coloured filling</a>', "From EGP 1,500 per tooth", "Depends on size and depth"),
  ('<a href="root-canal-treatment.html" style="color:var(--gold)">Root canal treatment</a>', "From EGP 3,000", "Depends on the tooth and number of canals"),
  ('<a href="dental-crowns.html" style="color:var(--gold)">Crown</a> (Korean material) on a natural tooth', "EGP 3,400 per crown", ""),
  ('<a href="dental-crowns.html" style="color:var(--gold)">Crown</a> (German material) on a natural tooth', "EGP 5,400 per crown", ""),
  ('<a href="dental-implant-cost.html" style="color:var(--gold)">Crown on an implant</a> (German zirconia)', "EGP 6,500 per crown", "Added to the implant price"),
  ('<a href="veneers-cost.html" style="color:var(--gold)">Veneers</a>', "EGP 5,000 per tooth", "Total depends on the number of teeth"),
  ('<a href="dental-implant-cost.html" style="color:var(--gold)">Dental implant</a> (Egyptian)', "EGP 6,000", "Implant only; crown priced separately"),
  ('<a href="dental-implant-cost.html" style="color:var(--gold)">Dental implant</a> (Korean)', "EGP 11,000", "Implant only; crown priced separately"),
  ('<a href="dental-implant-cost.html" style="color:var(--gold)">Dental implant</a> (Swiss)', "EGP 13,000", "Implant only; crown priced separately"),
  ('<a href="orthodontics.html" style="color:var(--gold)">Braces</a> and <a href="clear-aligners.html" style="color:var(--gold)">clear aligners</a>', "Depends on the case", "Written plan with the cost after examination and X-rays"),
 ],
 "ar": [
  ('<a href="teeth-whitening.html" style="color:var(--gold)">تبييض الأسنان</a> (في العيادة)', "من 3,000 جنيه", "السعر النهائي بعد كشف سريع"),
  ('<a href="scaling-and-polishing.html" style="color:var(--gold)">تنظيف الجير والتلميع</a>', "من 700 لـ 1,000 جنيه", "حسب كمية الجير"),
  ('<a href="cosmetic-fillings.html" style="color:var(--gold)">حشو تجميلي بلون السنة</a>', "من 1,500 جنيه للسنة", "حسب حجم وعمق التسوس"),
  ('<a href="root-canal-treatment.html" style="color:var(--gold)">حشو العصب</a>', "من 3,000 جنيه", "حسب السنة وعدد القنوات"),
  ('<a href="dental-crowns.html" style="color:var(--gold)">طربوش</a> (خامة كوري) على سنة طبيعية', "3,400 جنيه للطربوش", ""),
  ('<a href="dental-crowns.html" style="color:var(--gold)">طربوش</a> (خامة ألماني) على سنة طبيعية', "5,400 جنيه للطربوش", ""),
  ('<a href="dental-implant-cost.html" style="color:var(--gold)">طربوش على زرعة</a> (زيركون ألماني)', "6,500 جنيه للطربوش", "بيتضاف لسعر الزرعة"),
  ('<a href="veneers-cost.html" style="color:var(--gold)">الفينير</a>', "5,000 جنيه للسنة", "الإجمالي حسب عدد الأسنان"),
  ('<a href="dental-implant-cost.html" style="color:var(--gold)">زراعة الأسنان</a> (مصري)', "6,000 جنيه", "الزرعة فقط، والتركيبة بسعر منفصل"),
  ('<a href="dental-implant-cost.html" style="color:var(--gold)">زراعة الأسنان</a> (كوري)', "11,000 جنيه", "الزرعة فقط، والتركيبة بسعر منفصل"),
  ('<a href="dental-implant-cost.html" style="color:var(--gold)">زراعة الأسنان</a> (سويسري)', "13,000 جنيه", "الزرعة فقط، والتركيبة بسعر منفصل"),
  ('<a href="orthodontics.html" style="color:var(--gold)">التقويم</a> و<a href="clear-aligners.html" style="color:var(--gold)">التقويم الشفاف</a>', "حسب الحالة", "خطة مكتوبة بالتكلفة بعد الكشف والأشعة"),
 ],
}

PAGES = {
 "dental-prices": {
  "en": {
   "title": "Dental Prices in 6th of October (2026) | Enhanced Dental Clinic",
   "desc": "Dental prices in 6th of October: whitening from EGP 3,000, scaling 700–1,000, root canal from 3,000, veneers 5,000 per tooth, implants from 6,000.",
   "h1": "Dental Prices at Enhanced Dental Clinic",
   "lead": "Our current prices in one place, so you know what to expect before you visit. Every treatment starts with an examination and a written price.",
   "crumb_home": "Home", "crumb_parent": "Treatments", "faq_h": "Questions about prices",
   "updated": "Prices updated: 2 December 2026",
   "body": "<h2>Price list (December 2026)</h2>" + table(PRICE_ROWS["en"], ("Treatment", "Price", "Notes")) +
     "<p>Prices are in Egyptian pounds and may change. The price for your case depends on what the examination and X-ray show, and you get it in writing before any treatment starts. Nothing is added without your agreement.</p>"
     "<h2>Why prices differ between patients</h2><ul><li>The tooth: a molar with three or four canals takes longer than a front tooth.</li><li>The material: for crowns and implants, the brand and material change the price.</li><li>Extra steps: for example scaling before whitening, or a bone graft before an implant, only if the X-ray shows it is needed.</li></ul>"
     "<p>Questions about your case? Message us on WhatsApp with a photo or X-ray if you have one, and we will tell you what to expect. Clinic: Westgate Business Hub, 2nd floor, Clinic 317, 1st District, 6th of October City, open daily 2–10 PM.</p>",
   "faqs": [
    ("Is the examination price included?", "Ask us on WhatsApp when you book; we tell you the examination fee upfront, and the treatment price is given in writing after the examination."),
    ("Do the prices include the crown on an implant?", "No. The implant prices are for the implant itself. The German zirconia crown on top is EGP 6,500, and your written plan shows both."),
    ("Can I pay in instalments?", "Ask us when you book. Payment options depend on the treatment plan."),
    ("Are these prices final?", "They are our current prices (December 2026). Your exact price depends on your case and is confirmed in writing after the examination."),
   ],
  },
  "ar": {
   "title": "أسعار علاج الأسنان في 6 أكتوبر (2026) | عيادة إنهانسد",
   "desc": "أسعار عيادة إنهانسد لطب الأسنان في 6 أكتوبر: تبييض من 3,000 جنيه، تنظيف جير 700–1,000، حشو عصب من 3,000، فينير 5,000 للسنة، زراعة من 6,000 جنيه.",
   "h1": "أسعار علاج الأسنان في عيادة إنهانسد",
   "lead": "أسعارنا الحالية في مكان واحد، علشان تعرف تتوقع إيه قبل ما تيجي. كل علاج بيبدأ بكشف وسعر مكتوب.",
   "crumb_home": "الرئيسية", "crumb_parent": "العلاجات", "faq_h": "أسئلة عن الأسعار",
   "updated": "آخر تحديث للأسعار: 2 ديسمبر 2026",
   "body": "<h2>قائمة الأسعار (ديسمبر 2026)</h2>" + table(PRICE_ROWS["ar"], ("العلاج", "السعر", "ملاحظات")) +
     "<p>الأسعار بالجنيه المصري وممكن تتغير. سعر حالتك بيعتمد على الكشف والأشعة، وبتاخده مكتوب قبل أي علاج. مفيش أي حاجة بتتضاف من غير موافقتك.</p>"
     "<h2>ليه السعر بيختلف من مريض للتاني؟</h2><ul><li>السنة نفسها: الضرس اللي فيه 3 أو 4 قنوات بياخد وقت أكتر من السنة الأمامية.</li><li>الخامة: في الطرابيش والزراعة، نوع الخامة والشركة بيغيروا السعر.</li><li>خطوات إضافية: زي تنظيف الجير قبل التبييض، أو تطعيم العظم قبل الزراعة، ودا بس لو الأشعة بينت إنه محتاج.</li></ul>"
     "<p>عندك سؤال عن حالتك؟ ابعتلنا على واتساب صورة أو أشعة لو معاك، وهنقولك تتوقع إيه. العيادة: ويست جيت بيزنس هب، الدور التاني، عيادة 317، الحي الأول، 6 أكتوبر، مفتوحين يوميًا من 2 لـ 10 م.</p>",
   "faqs": [
    ("سعر الكشف داخل في الأسعار دي؟", "اسألنا على واتساب وإنت بتحجز، وهنقولك سعر الكشف من الأول، وسعر العلاج بتاخده مكتوب بعد الكشف."),
    ("أسعار الزراعة شاملة التركيبة؟", "لا. أسعار الزراعة للزرعة نفسها، والطربوش الزيركون الألماني اللي فوقها بـ 6,500 جنيه، والخطة المكتوبة بتوضح الاتنين."),
    ("ينفع أدفع بالتقسيط؟", "اسألنا وإنت بتحجز، طرق الدفع بتعتمد على خطة العلاج."),
    ("الأسعار دي نهائية؟", "دي أسعارنا الحالية (ديسمبر 2026). سعرك بالظبط بيعتمد على حالتك وبيتأكد مكتوب بعد الكشف."),
   ],
  },
 },
 "general-dentistry": {
  "en": {
   "title": "General Dentist in 6th of October | Enhanced Dental Clinic",
   "desc": "General dentistry at Enhanced Dental Clinic, 6th of October: check-ups, X-rays, scaling, fillings, toothache and gum care for the whole family. Open daily 2–10 PM.",
   "h1": "General Dentistry",
   "lead": "Check-ups, cleaning, fillings and treatment for toothache and gum problems: the everyday care that keeps your teeth healthy and catches problems early.",
   "crumb_home": "Home", "crumb_parent": "Treatments", "faq_h": "Questions patients ask",
   "updated": "Last updated: 2 December 2026",
   "about": {"@type": "MedicalSpecialty", "name": "General dentistry"},
   "body": '<p class="lead" style="margin:0 0 28px"><a href="doctors.html" style="color:var(--gold)">Who treats you: Dr. Ahmed Nasser, restorative dentist, and the clinic team</a></p>'
     "<h2>What general dentistry covers</h2><ul>"
     '<li>Check-ups and X-rays to find decay, gum disease and other problems early.</li>'
     '<li><a href="scaling-and-polishing.html">Scaling and polishing</a> to remove tartar and stains.</li>'
     '<li><a href="cosmetic-fillings.html">Tooth-coloured fillings</a> for cavities and small chips.</li>'
     '<li><a href="root-canal-treatment.html">Root canal treatment</a> when the nerve is inflamed, to save the tooth.</li>'
     '<li><a href="gum-treatment.html">Gum treatment</a> for bleeding or swollen gums.</li>'
     '<li><a href="extractions-wisdom-teeth.html">Extractions</a> when a tooth cannot be saved.</li>'
     '<li><a href="emergency-dental-care.html">Emergency care</a> for severe pain, swelling or a broken tooth.</li></ul>'
     "<h2>Your first visit</h2><ol><li>We listen to what is bothering you and check your medical history.</li><li>Examination of teeth and gums, with X-rays where needed.</li><li>A clear explanation of what we found and a written plan with the steps and the cost before anything starts.</li></ol>"
     "<h2>How often should you see a dentist?</h2><p>For most adults, a check-up and cleaning every six months is a sensible routine. Your dentist may suggest more often if you have gum disease, many fillings or a high risk of decay. Children should start visiting from their first teeth; see <a href=\"kids-dentistry.html\">children's dentistry</a>.</p>"
     '<h2>Prices</h2><p>Scaling costs EGP 700–1,000, tooth-coloured fillings start from EGP 1,500 per tooth and root canal treatment starts from EGP 3,000. See the full <a href="dental-prices.html">price list</a>.</p>'
     "<h2>Visiting the clinic</h2><ul><li>Westgate Business Hub, 2nd floor, Clinic 317, 1st District, 6th of October City, close to Sheikh Zayed.</li><li>Open daily from 2 PM to 10 PM, with a 24/7 emergency line.</li><li>Book on WhatsApp or call 010 33522085.</li></ul>",
   "faqs": [
    ("Do I need an appointment for a check-up?", "Yes, please book on WhatsApp or by phone so we can give you a time without waiting. For severe pain or swelling, call us and we will try to see you the same day."),
    ("Do you treat the whole family?", "Yes. We see adults and children, with Dr. Fatma Hesham for children's dentistry and specialists for root canals, implants, orthodontics and cosmetic work."),
    ("How much does a filling cost?", "Tooth-coloured fillings start from EGP 1,500 per tooth. The exact price depends on the size and depth of the cavity and is confirmed after the examination."),
    ("Are X-rays safe?", "Dental X-rays use a very low dose of radiation. We only take them when they are needed to diagnose or plan treatment."),
   ],
  },
  "ar": {
   "title": "دكتور أسنان عام في 6 أكتوبر | كشف وحشو وتنظيف – إنهانسد",
   "desc": "طب الأسنان العام في عيادة إنهانسد، 6 أكتوبر: كشف وأشعة، تنظيف جير، حشو، علاج وجع الأسنان واللثة لكل العيلة. مفتوحين يوميًا من 2 لـ 10 م.",
   "h1": "طب الأسنان العام",
   "lead": "الكشف والتنظيف والحشو وعلاج وجع الأسنان واللثة: الرعاية اليومية اللي بتحافظ على سنانك وبتكتشف أي مشكلة بدري.",
   "crumb_home": "الرئيسية", "crumb_parent": "العلاجات", "faq_h": "أسئلة شائعة",
   "updated": "آخر تحديث: 2 ديسمبر 2026",
   "about": {"@type": "MedicalSpecialty", "name": "General dentistry"},
   "body": '<p class="lead" style="margin:0 0 28px"><a href="doctors.html" style="color:var(--gold)">مين بيعالجك: د. أحمد ناصر، طبيب أسنان ترميمي، وفريق العيادة</a></p>'
     "<h2>طب الأسنان العام بيشمل إيه؟</h2><ul>"
     '<li>كشف دوري وأشعة لاكتشاف التسوس ومشاكل اللثة بدري.</li>'
     '<li><a href="scaling-and-polishing.html">تنظيف الجير والتلميع</a> لإزالة الجير والتصبغات.</li>'
     '<li><a href="cosmetic-fillings.html">حشو بلون السنة</a> للتسوس والكسور الصغيرة.</li>'
     '<li><a href="root-canal-treatment.html">حشو العصب</a> لما العصب يكون ملتهب، علشان نحافظ على السنة.</li>'
     '<li><a href="gum-treatment.html">علاج اللثة</a> للنزيف أو التورم.</li>'
     '<li><a href="extractions-wisdom-teeth.html">الخلع</a> لما السنة مايبقاش ينفع تتصلح.</li>'
     '<li><a href="emergency-dental-care.html">طوارئ الأسنان</a> للوجع الشديد أو التورم أو السنة المكسورة.</li></ul>'
     "<h2>أول زيارة</h2><ol><li>بنسمع منك إيه اللي تاعبك وبنراجع تاريخك الطبي.</li><li>كشف على الأسنان واللثة، وأشعة لو محتاج.</li><li>شرح واضح للي لقيناه وخطة مكتوبة بالخطوات والتكلفة قبل أي حاجة.</li></ol>"
     "<h2>كل قد إيه أروح لدكتور الأسنان؟</h2><p>لمعظم الكبار، كشف وتنظيف كل 6 شهور روتين مناسب. الدكتور ممكن ينصحك بزيارات أكتر لو عندك مشاكل لثة أو حشوات كتير. الأطفال يبدأوا من أول ما سنانهم تطلع؛ شوف <a href=\"kids-dentistry.html\">أسنان الأطفال</a>.</p>"
     '<h2>الأسعار</h2><p>تنظيف الجير من 700 لـ 1,000 جنيه، والحشو التجميلي من 1,500 جنيه للسنة، وحشو العصب من 3,000 جنيه. شوف <a href="dental-prices.html">قائمة الأسعار</a> كاملة.</p>'
     "<h2>زيارة العيادة</h2><ul><li>ويست جيت بيزنس هب، الدور التاني، عيادة 317، الحي الأول، 6 أكتوبر، قريب من الشيخ زايد.</li><li>مفتوحين يوميًا من 2 لـ 10 م، مع خط طوارئ 24 ساعة.</li><li>احجز على واتساب أو كلمنا على 010 33522085.</li></ul>",
   "faqs": [
    ("محتاج أحجز علشان أعمل كشف؟", "أيوه، احجز على واتساب أو بالتليفون علشان نديك ميعاد من غير انتظار. لو عندك وجع شديد أو ورم، كلمنا وهنحاول نشوفك في نفس اليوم."),
    ("بتعالجوا كل العيلة؟", "أيوه. بنشوف الكبار والأطفال، مع د. فاطمة هشام لأسنان الأطفال وأخصائيين للعصب والزراعة والتقويم والتجميل."),
    ("الحشو بكام؟", "الحشو بلون السنة بيبدأ من 1,500 جنيه للسنة. السعر بالظبط حسب حجم وعمق التسوس وبيتأكد بعد الكشف."),
    ("الأشعة آمنة؟", "أشعة الأسنان جرعتها قليلة جدًا، وبناخدها بس لما تكون مطلوبة للتشخيص أو التخطيط."),
   ],
  },
 },
}


def new_pages():
    for slug, langs in PAGES.items():
        for lang, p in langs.items():
            build_page(slug, lang, p)
    # sitemap
    sm = rd("sitemap.xml")
    if sm is not None:
        add = ""
        for slug in PAGES:
            for lang in ("ar", "en"):
                u = BASE + pre(lang) + slug + ".html"
                if "<loc>%s</loc>" % u not in sm:
                    add += "<url><loc>%s</loc><lastmod>2026-12-02</lastmod></url>\n" % u
        if add:
            wr("sitemap.xml", sm.replace("</urlset>", add + "</urlset>"))
    # footer link to prices + general dentistry, sitewide
    import glob
    for p in glob.glob(os.path.join(root, "*.html")) + glob.glob(os.path.join(root, "en", "*.html")):
        s = open(p, encoding="utf-8").read()
        if "<!--aeo-foot-->" in s:
            continue
        s2 = s.replace('<li><a href="treatments.html">العلاجات</a></li>',
                       '<li><a href="treatments.html">العلاجات</a></li><!--aeo-foot--><li><a href="dental-prices.html">الأسعار</a></li><li><a href="general-dentistry.html">طب الأسنان العام</a></li>', 1)
        s2 = s2.replace('<li><a href="treatments.html">Treatments</a></li>',
                        '<li><a href="treatments.html">Treatments</a></li><!--aeo-foot--><li><a href="dental-prices.html">Prices</a></li><li><a href="general-dentistry.html">General dentistry</a></li>', 1)
        if s2 != s:
            open(p, "w", encoding="utf-8").write(s2)
    # treatments hub: link both pages under the lead
    for lang, txt in (("en", '<p class="lead" style="margin-top:14px"><!--aeo-hub--><a href="dental-prices.html" style="color:var(--gold)">See our price list</a> · <a href="general-dentistry.html" style="color:var(--gold)">General dentistry</a></p>'),
                      ("ar", '<p class="lead" style="margin-top:14px"><!--aeo-hub--><a href="dental-prices.html" style="color:var(--gold)">شوف قائمة الأسعار</a> · <a href="general-dentistry.html" style="color:var(--gold)">طب الأسنان العام</a></p>')):
        rel = pre(lang) + "treatments.html"
        s = rd(rel)
        if s is None or "<!--aeo-hub-->" in s:
            continue
        s2 = re.sub(r'(<section class="page-hero">.*?<p class="lead">.*?</p>)', lambda m: m.group(1) + txt, s, count=1, flags=re.S)
        if s2 != s:
            wr(rel, s2)


# ---------------------------------------------------------------- home FAQ
HOME_FAQ = {
 "en": ("Questions people ask <i class=\"lat-accent\">before their first visit.</i>", [
  ("Where is Enhanced Dental Clinic?", 'At Westgate Business Hub, 2nd floor, Clinic 317, 1st District, 6th of October City, Giza, close to Sheikh Zayed. <a href="contact.html">Directions and map</a>.'),
  ("What are your opening hours?", "Open every day from 2 PM to 10 PM. For dental emergencies there is a 24/7 line by phone or WhatsApp on 010 33522085."),
  ("How much do treatments cost?", 'Whitening from EGP 3,000, scaling EGP 700–1,000, fillings from EGP 1,500, root canal from EGP 3,000, crowns EGP 3,400–5,400 (6,500 on an implant), veneers EGP 5,000 per tooth and implants from EGP 6,000. See the <a href="dental-prices.html">price list</a>; your exact price is given in writing after the examination.'),
  ("Who are the dentists?", 'A team of specialists: Dr. Ahmed Nasser (restorative dentistry, founder), Dr. Momen Gabr (root canals), Dr. Mahmoud Atef (oral surgery and implants), Dr. Shada Gamal (prosthodontics and cosmetic), Dr. Fatma Hesham (children), and Dr. Ramy Mohamed and Dr. Assem Sharabash (orthodontics). <a href="doctors.html">Meet the team</a>.'),
  ("Which treatments do you offer?", 'General dentistry, teeth whitening, E.max veneers and Hollywood smile, dental implants, root canal treatment, scaling and polishing, fillings, crowns and bridges, braces and clear aligners, children\'s dentistry, gum treatment, extractions and emergency care. <a href="treatments.html">All treatments</a>.'),
  ("How do I book?", 'Message us on WhatsApp or call 010 33522085, and we will confirm a time with you. You can also use the <a href="book.html">booking page</a>.'),
 ]),
 "ar": ("أسئلة بتتسأل… <span class=\"gold-text\">قبل أول زيارة</span>", [
  ("عيادة إنهانسد فين؟", 'في ويست جيت بيزنس هب، الدور التاني، عيادة 317، الحي الأول، 6 أكتوبر، الجيزة، قريب من الشيخ زايد. <a href="contact.html">الخريطة والوصول</a>.'),
  ("مواعيد العيادة إيه؟", "مفتوحين كل يوم من 2 الضهر لـ 10 بالليل. ولطوارئ الأسنان فيه خط 24 ساعة بالتليفون أو واتساب على 010 33522085."),
  ("الأسعار عاملة إزاي؟", 'التبييض من 3,000 جنيه، تنظيف الجير من 700 لـ 1,000، الحشو من 1,500، حشو العصب من 3,000، الطربوش من 3,400 لـ 5,400 (و6,500 على الزرعة)، الفينير 5,000 للسنة، والزراعة من 6,000 جنيه. شوف <a href="dental-prices.html">قائمة الأسعار</a>، وسعر حالتك بتاخده مكتوب بعد الكشف.'),
  ("مين الدكاترة؟", 'فريق أخصائيين: د. أحمد ناصر (طب الأسنان الترميمي، المؤسس)، د. مؤمن جبر (علاج الجذور)، د. محمود عاطف (جراحة الفم والزراعة)، د. شذى جمال (التركيبات والتجميل)، د. فاطمة هشام (الأطفال)، ود. رامي محمد ود. عاصم شرباش (التقويم). <a href="doctors.html">اتعرف على الفريق</a>.'),
  ("بتقدموا علاجات إيه؟", 'طب الأسنان العام، تبييض، فينير إيماكس وابتسامة هوليود، زراعة، حشو عصب، تنظيف جير، حشو تجميلي، طرابيش وكباري، تقويم معدني وشفاف، أسنان أطفال، علاج اللثة، خلع، وطوارئ. <a href="treatments.html">كل العلاجات</a>.'),
  ("أحجز إزاي؟", 'ابعتلنا على واتساب أو كلمنا على 010 33522085، وهنأكد معاك الميعاد. أو استخدم <a href="book.html">صفحة الحجز</a>.'),
 ]),
}


def home_faq():
    for lang, (h2, faqs) in HOME_FAQ.items():
        rel = pre(lang) + "index.html"
        s = rd(rel)
        if s is None or "<!--aeo-home-faq-->" in s:
            continue
        items = "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), a) for q, a in faqs)
        sec = ('<!--aeo-home-faq--><section class="section"><div class="wrap"><div class="sec-head"><div><h2 class="display h2">%s</h2></div></div>'
               '<div class="faq" style="max-width:880px">%s</div></div></section>\n' % (h2, items))
        i = s.find('<section class="section cta">')
        if i < 0:
            continue
        s = s[:i] + sec + s[i:]
        strip = lambda x: re.sub(r"<[^>]+>", "", x)
        s = s.replace("</head>", ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faqs]}) + "\n</head>", 1)
        wr(rel, s)
        print("aeo home faq:", rel)


# ---------------------------------------------------------------- llms.txt
LLMS_ADD = """
## Verified prices (December 2026, EGP, subject to change)

Exact price for each case is confirmed in writing after the examination. Full list: https://enhanceddentalclinic.com/en/dental-prices.html

- Teeth whitening (in-clinic): from 3,000
- Scaling and polishing: 700–1,000
- Tooth-coloured filling: from 1,500 per tooth
- Root canal treatment: from 3,000
- Crown on a natural tooth: 3,400 (Korean material) or 5,400 (German material)
- Crown on an implant (German zirconia): 6,500
- Veneers: 5,000 per tooth
- Dental implant (implant only): 6,000 Egyptian, 11,000 Korean, 13,000 Swiss
- Braces and clear aligners: depends on the case

## More pages

- [General Dentistry](https://enhanceddentalclinic.com/en/general-dentistry.html): Check-ups, X-rays, scaling, fillings, toothache and gum care for the whole family.
- [Dental Prices](https://enhanceddentalclinic.com/en/dental-prices.html): Current price list for all treatments.
- [Dentist in 6th of October](https://enhanceddentalclinic.com/en/dentist-6th-of-october.html): Location, directions, hours and services.
- [Dentist near Sheikh Zayed](https://enhanceddentalclinic.com/en/dentist-sheikh-zayed.html): How to reach the clinic from Sheikh Zayed.
- [Our Dentists](https://enhanceddentalclinic.com/en/doctors.html)
- [Contact and directions](https://enhanceddentalclinic.com/en/contact.html)
- [Before and after cases](https://enhanceddentalclinic.com/en/gallery.html)
- Arabic price list: https://enhanceddentalclinic.com/dental-prices.html
"""


def llms():
    s = rd("llms.txt")
    if s is None or "## Verified prices" in s:
        return
    wr("llms.txt", s.rstrip("\n") + "\n" + LLMS_ADD)


for slug in S:
    for lang in ("ar", "en"):
        add_glance_and_schema(slug, lang)
# rct_price() is handled by 2026-12-02n-root-canal-price.py (added in parallel); kept for reference only
clinic_schema_all()
new_pages()
home_faq()
llms()

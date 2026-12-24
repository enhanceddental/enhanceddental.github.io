"""23 Dec 2026: a page for patients travelling from the United Kingdom (EN) and for Arabic speakers
living in the UK (AR): Sphinx International Airport, UK visa facts (GOV.UK, 4 Dec 2026), how long to
stay per treatment, published prices with approximate pounds (Customs Authority rate, 23 Dec 2026),
before you travel and before you fly home. Built from the Gulf FAQ page template. Linked from the
price pages' currency sections, sitemap and llms.txt. Uses only facts already on the site or from
the sources named. Idempotent; stops the build on a missing anchor."""
import sys, re, json, pathlib, html, urllib.parse

root = pathlib.Path(sys.argv[1])
SITE = "https://enhanceddentalclinic.com/"
OLD, NEW = "dental-treatment-egypt-gulf-faq", "dental-treatment-egypt-uk-patients"
DAY = "2026-12-23"
GOLD = 'style="color:var(--gold)"'
GOVUK = "https://www.gov.uk/foreign-travel-advice/egypt/entry-requirements"
done = 0

def must(ok, msg):
    if not ok: raise SystemExit("uk patients page: " + msg)

def write(p, s):
    global done
    if not p.exists() or p.read_text(encoding="utf-8") != s:
        p.write_text(s, encoding="utf-8"); done += 1

def esc(t): return html.escape(t, quote=False).replace("'", "&#x27;")

GBP = 69
def gbp(e): return "£{:,}".format(round(e / GBP))
TH = 'style="text-align:start;padding:10px 12px;border-bottom:1px solid var(--line);color:var(--gold)"'
TD = 'style="padding:10px 12px;border-bottom:1px solid var(--line)"'
def table(head, rows):
    h = "".join(f"<th {TH}>{x}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td {TD}>{x}</td>" for x in r) + "</tr>" for r in rows)
    return f'<div style="overflow-x:auto;margin:0 0 16px"><table style="width:100%;border-collapse:collapse;font-size:15px"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

PRICES = [(500, "", "Check-up with X-ray", "كشف مع أشعة"), (3000, "from ", "Teeth whitening (in-clinic)", "تبييض الأسنان في العيادة"),
          (2500, "from ", "Composite veneer, per tooth", "فينير كومبوزيت للسن"), (5000, "", "E.max veneer, per tooth", "فينير إي ماكس للسن"),
          (5400, "", "Crown (German zirconia)", "تاج زيركون ألماني"), (12500, "from ", "Implant + crown, one tooth", "زرعة مع تاج، للسن الواحد")]

EN_BODY = f'''<h2>Getting here</h2><ul><li><b>Nearest airport:</b> Sphinx International Airport (SPX), about 16 km from the clinic in a straight line. Cairo International Airport (CAI) is about 46 km away. Use Google Maps from your hotel or the airport for the real drive time.</li><li><b>Flights from the UK:</b> Wizz Air lists flights from London Luton to Sphinx, and easyJet lists London Luton and Manchester as seasonal routes. Check the airline's current timetable before you book.</li><li><b>Visa:</b> GOV.UK says British passport holders normally need a visa: an e-visa in advance, or a visa on arrival at approved airports for 30 US dollars in cash. Your passport must be valid for at least 6 months after you arrive. <a href="{GOVUK}" rel="noopener" target="_blank" {GOLD}>Check GOV.UK's Egypt entry requirements</a> before you travel.</li></ul>
<h2>How long to stay</h2>{table(["Treatment", "Usual visits"], [["Check-up with X-ray, scaling, in-clinic whitening", "One visit"], ["Composite veneers", "Often one visit"], ["Root canal", "Many teeth in one visit; complex canals need two or more"], ["E.max veneers, crowns, bridges", "More than one visit: ask us how many days to allow before you book flights"], ["Dental implants", "Two trips: the final crown is usually fitted 3 to 6 months after the implant"]])}<p>Your dentist confirms the number of visits for your case in a written plan after the examination.</p>
<h2>Prices in pounds</h2>{table(["Treatment", "EGP", "About"], [[l, f"{p}{e:,}", gbp(e)] for e, p, l, _ in PRICES])}<p class="muted" style="font-size:.9em">Approximate, at EGP 69 to £1 (Egyptian Customs Authority rate, 23 December 2026). You pay the Egyptian-pound price. UK patients pay the same published prices as Egyptian patients, by card or in cash in Egyptian pounds, US dollars or euros. No deposit is needed to book. <a href="dental-prices.html" {GOLD}>Full price list</a></p>
<h2>Before you travel</h2><ol><li>Message us on WhatsApp with your travel dates and what you would like done.</li><li>Send a smiling photo, both sides, a close-up of your teeth, and any recent X-rays.</li><li>Tell us about any medicines you take or health conditions you have.</li><li>Book your first appointment early in your stay if your treatment needs more than one visit.</li></ol><p>We can tell you what your case may need from photos and X-rays. The final plan and price are written after the examination in the clinic, before anything starts.</p>
<h2>Before you fly home</h2><ul><li>Ask for copies of your X-rays.</li><li>Ask for the materials used, and for implants the system and size, in writing, so your dentist at home can follow up.</li><li>Ask how to look after your treatment, and which symptoms mean you should see a dentist straight away.</li></ul>
<h2>Who treats you</h2><ul><li><a href="dr-shada-gamal.html" {GOLD}>Dr. Shada Gamal</a>, prosthodontist: veneers, crowns and smile design.</li><li><a href="implant-dentist-6th-of-october.html" {GOLD}>Dr. Mahmoud Atef</a>, master&#x27;s in implantology (MSA University): dental implants.</li><li><a href="dr-ahmed-nasser.html" {GOLD}>Dr. Ahmed Nasser</a>, founder and restorative dentist: whitening and general dentistry.</li></ul>'''

AR_BODY = f'''<h2>الوصول إلى العيادة</h2><ul><li><b>أقرب مطار:</b> مطار سفنكس الدولي (SPX)، على بعد حوالي 16 كم من العيادة في خط مستقيم. مطار القاهرة الدولي (CAI) على بعد حوالي 46 كم. استخدم خرائط جوجل لمعرفة وقت الطريق الفعلي.</li><li><b>رحلات من بريطانيا:</b> تعلن Wizz Air عن رحلات من لندن لوتون إلى سفنكس، وتعلن easyJet عن لندن لوتون ومانشستر كرحلات موسمية. راجع جدول شركة الطيران قبل الحجز.</li><li><b>التأشيرة:</b> إذا كنت تسافر بجواز سفر بريطاني، راجع <a href="{GOVUK}" rel="noopener" target="_blank" {GOLD}>شروط الدخول على موقع GOV.UK</a> قبل السفر.</li></ul>
<h2>كم يومًا تحتاج؟</h2>{table(["العلاج", "عدد الزيارات المعتاد"], [["كشف مع أشعة، تنظيف جير، تبييض في العيادة", "زيارة واحدة"], ["فينير كومبوزيت", "غالبًا زيارة واحدة"], ["علاج العصب", "أسنان كثيرة في زيارة واحدة، والقنوات المعقدة تحتاج زيارتين أو أكثر"], ["فينير إي ماكس، تيجان، جسور", "أكثر من زيارة: اسألنا عن عدد الأيام قبل حجز الطيران"], ["زراعة الأسنان", "رحلتان: التاج النهائي يُركّب عادةً بعد 3 إلى 6 أشهر من الزرعة"]])}<p>طبيبك يحدد عدد الزيارات لحالتك في خطة مكتوبة بعد الكشف.</p>
<h2>الأسعار بالجنيه الإسترليني</h2>{table(["العلاج", "جنيه مصري", "حوالي"], [[a, f"{'من ' if p else ''}{e:,}", gbp(e)] for e, p, _, a in PRICES])}<p class="muted" style="font-size:.9em">تقريبي، بسعر 69 جنيهًا مصريًا للجنيه الإسترليني (مصلحة الجمارك المصرية، 23 ديسمبر 2026). الدفع بالجنيه المصري. نفس الأسعار المنشورة لكل المرضى، بالبطاقة أو نقدًا بالجنيه أو الدولار أو اليورو، والحجز بدون عربون. <a href="dental-prices.html" {GOLD}>قائمة الأسعار كاملة</a></p>
<h2>قبل السفر</h2><ol><li>راسلنا على واتساب بمواعيد سفرك وما تريد علاجه.</li><li>أرسل صورة لابتسامتك من الأمام والجانبين، وصورة قريبة لأسنانك، وأي أشعة حديثة.</li><li>أخبرنا بالأدوية التي تتناولها أو أي حالة صحية لديك.</li><li>احجز أول موعد في بداية إقامتك إذا كان علاجك يحتاج أكثر من زيارة.</li></ol><p>من الصور والأشعة نخبرك بما قد تحتاجه حالتك، أما الخطة والسعر النهائيان فيُكتبان بعد الكشف في العيادة، قبل أي خطوة.</p>
<h2>قبل العودة إلى بريطانيا</h2><ul><li>اطلب نسخة من الأشعة.</li><li>اطلب المواد المستخدمة مكتوبة، وفي الزراعة اسم النظام ومقاس الزرعة، حتى يتابع طبيبك هناك.</li><li>اسأل عن تعليمات العناية، وعن الأعراض التي تستدعي زيارة طبيب فورًا.</li></ul>
<h2>من يعالجك</h2><ul><li><a href="dr-shada-gamal.html" {GOLD}>د. شذى جمال</a>، أخصائية التركيبات: الفينير والتيجان وتصميم الابتسامة.</li><li><a href="implant-dentist-6th-of-october.html" {GOLD}>د. محمود عاطف</a>، ماجستير زراعة الأسنان من جامعة MSA: زراعة الأسنان.</li><li><a href="dr-ahmed-nasser.html" {GOLD}>د. أحمد ناصر</a>، مؤسس العيادة وطبيب أسنان ترميمي: التبييض وطب الأسنان العام.</li></ul>'''

PAGES = {
 "en/": dict(
  title="Dental Treatment in Egypt for UK Patients | Enhanced",
  desc="Travelling from the UK for dental treatment in Egypt? Sphinx Airport, visa, how long to stay, prices in pounds, and what to ask before you fly home.",
  h1="Dental Treatment in Egypt for UK Patients", crumb="UK patients",
  lead="In short: Enhanced Dental Clinic is in 6th of October City, Giza, about 16 km from Sphinx International Airport. Check-ups and whitening take one visit, E.max veneers and crowns more than one, and implants two trips. UK patients pay the same published prices as Egyptian patients.",
  body=EN_BODY,
  faq=[
   ("Which airport is closest to Enhanced Dental Clinic?", "Sphinx International Airport (SPX), about 16 km away in a straight line. Cairo International Airport is about 46 km away."),
   ("Do UK patients pay more?", "No. Every patient pays the same published prices, in Egyptian pounds. For example, an E.max veneer is EGP 5,000 per tooth, about £72 at the 23 December 2026 rate."),
   ("How long should I stay for veneers?", "Composite veneers often take one visit. E.max veneers take more than one visit, so message us before you book flights and we tell you how many days to allow."),
   ("How many trips do implants need?", "Usually two. The implant is placed on the first trip, and the final crown is usually fitted 3 to 6 months later."),
   ("Do I need a visa?", "GOV.UK says British passport holders normally need a visa, by e-visa in advance or on arrival at approved airports. Check GOV.UK's Egypt entry requirements before you travel."),
  ],
  faq_h="Common questions", note="This page is general information and not a substitute for an examination. Your dentist confirms what suits your case.",
  next_h="Read next", nxt=[("dental-implants-egypt-international-patients.html", "Dental implants for international patients"), ("dental-care-for-visitors-to-egypt.html", "Dental care for visitors to Egypt"), ("veneers-cost.html", "Veneer prices"), ("dental-implant-cost.html", "Implant prices")],
  date="Last updated: 23 December 2026", wa="Hello, I live in the UK and would like to ask about treatment", lang="en"),
 "": dict(
  title="علاج الأسنان في مصر للمقيمين في بريطانيا | إنهانسد",
  desc="مقيم في بريطانيا وتريد علاج أسنانك في مصر؟ أقرب مطار، عدد الزيارات لكل علاج، الأسعار بالجنيه الإسترليني، وما تطلبه قبل العودة.",
  h1="علاج الأسنان في مصر للمقيمين في بريطانيا", crumb="المقيمون في بريطانيا",
  lead="باختصار: عيادة إنهانسد في مدينة 6 أكتوبر بالجيزة، على بعد حوالي 16 كم من مطار سفنكس الدولي. الكشف والتبييض زيارة واحدة، وفينير إي ماكس والتيجان أكثر من زيارة، والزراعة رحلتان. الأسعار المنشورة واحدة لكل المرضى.",
  body=AR_BODY,
  faq=[
   ("ما أقرب مطار لعيادة إنهانسد؟", "مطار سفنكس الدولي (SPX)، على بعد حوالي 16 كم في خط مستقيم. مطار القاهرة الدولي على بعد حوالي 46 كم."),
   ("هل يدفع المقيم في بريطانيا أكثر؟", "لا. الأسعار المنشورة واحدة لكل المرضى بالجنيه المصري. مثلًا فينير إي ماكس 5,000 جنيه للسن، أي حوالي 72 جنيهًا إسترلينيًا بسعر 23 ديسمبر 2026."),
   ("كم يومًا أحتاج للفينير؟", "فينير الكومبوزيت غالبًا زيارة واحدة. فينير إي ماكس أكثر من زيارة، فراسلنا قبل حجز الطيران لنخبرك بعدد الأيام."),
   ("كم رحلة تحتاج زراعة الأسنان؟", "رحلتان في الغالب. تُوضع الزرعة في الأولى، ويُركّب التاج النهائي عادةً بعد 3 إلى 6 أشهر."),
  ],
  faq_h="أسئلة شائعة", note="هذه الصفحة معلومات عامة وليست بديلًا عن الفحص. طبيبك يحدد ما يناسب حالتك.",
  next_h="اقرأ أيضًا", nxt=[("dental-implants-egypt-international-patients.html", "زراعة الأسنان للمرضى من الخارج"), ("dental-care-for-visitors-to-egypt.html", "علاج الأسنان لزوار مصر"), ("veneers-cost.html", "أسعار الفينير"), ("dental-implant-cost.html", "أسعار الزراعة")],
  date="آخر تحديث: 23 ديسمبر 2026", wa="السلام عليكم، أنا مقيم في بريطانيا وأريد الاستفسار عن العلاج", lang="ar"),
}

def sub1(pat, rep, s, what):
    s, n = re.subn(pat, lambda m: rep, s, count=1, flags=re.S)
    must(n == 1, what + " not found")
    return s

for pre, c in PAGES.items():
    src = root / f"{pre}{OLD}.html"
    s = src.read_text(encoding="utf-8")
    url = f"{SITE}{pre}{NEW}.html"
    a = lambda t: html.escape(t, quote=True)
    lds = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)]
    faqld = next((x for x in lds if x.get("@type") == "FAQPage"), None)
    crumbs = next((x for x in lds if x.get("@type") == "BreadcrumbList"), None)
    must(faqld and crumbs, "structured data not found")
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", s, flags=re.S).replace(OLD, NEW)
    s = sub1(r"<title>.*?</title>", f"<title>{esc(c['title'])}</title>", s, "title")
    for attr, val in (('name="description"', c["desc"]), ('property="og:title"', c["title"]), ('property="og:description"', c["desc"])):
        s = sub1(rf'<meta {attr} content="[^"]*">', f'<meta {attr} content="{a(val)}">', s, attr)
    faqld.update({"@id": url + "#faq", "url": url, "name": c["h1"], "description": c["desc"], "datePublished": DAY, "dateModified": DAY,
                  "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in c["faq"]]})
    for k in list(faqld):
        if isinstance(faqld[k], str) and OLD in faqld[k]: faqld[k] = faqld[k].replace(OLD, NEW)
    crumbs["itemListElement"][-1].update(name=c["h1"], item=url)
    blocks = "\n".join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in (faqld, crumbs))
    s = s.replace("</head>", blocks + "</head>", 1)
    s = sub1(r'<span aria-current="page">[^<]*</span>', f'<span aria-current="page">{c["crumb"]}</span>', s, "breadcrumb")
    s = sub1(r'<h1 class="display h1">.*?</h1><p class="lead">.*?</p>', f'<h1 class="display h1">{esc(c["h1"])}</h1><p class="lead">{esc(c["lead"])}</p>', s, "heading")
    m = re.search(r'<div class="prose rv">.*?</div>\s*<aside', s, re.S); must(m, "article not found")
    faq = "".join(f"<details><summary>{esc(x)}</summary><p>{esc(y)}</p></details>" for x, y in c["faq"])
    nxt = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in c["nxt"])
    s = s.replace(m[0], f'<div class="prose rv">{c["body"]}<h2>{c["faq_h"]}</h2><div class="faq">{faq}</div>'
        f'<p class="note">{c["note"]}</p><h2>{c["next_h"]}</h2><ul>{nxt}</ul>'
        f'<p class="muted" style="margin-top:28px"><time datetime="{DAY}">{c["date"]}</time></p></div>\n<aside')
    s = re.sub(r'https://wa\.me/201033522085\?text=[^"]*', "https://wa.me/201033522085?text=" + urllib.parse.quote(c["wa"]), s)
    must("24/7" not in s and "24 hour" not in s.lower(), "24-hour wording found")
    write(root / f"{pre}{NEW}.html", s)

# links in, from the currency sections added by the price-pages script
for f, anchor in (("en/dental-prices.html", 'and <a href="dental-care-for-visitors-to-egypt.html">dental care for visitors to Egypt</a>.</p>'),):
    p = root / f; t = p.read_text(encoding="utf-8")
    if f'href="{NEW}.html"' not in t:
        must(t.count(anchor) == 1, f"{f}: link anchor not found")
        write(p, t.replace(anchor, anchor[:-4] + f' Travelling from the UK? <a href="{NEW}.html">Planning your trip</a>.</p>'))
for f in ("en/veneers-cost.html", "en/dental-implant-cost.html"):
    p = root / f; t = p.read_text(encoding="utf-8")
    if f'href="{NEW}.html"' in t: continue
    i = t.find("<!--fx-2026-12-23-->"); must(i > 0, f"{f}: currency section not found")
    j = t.find('<p class="muted" style="font-size:.9em">', i); j = t.find("</p>", j); must(j > 0, f"{f}: rate note not found")
    write(p, t[:j] + f' Travelling from the UK? <a href="{NEW}.html">Planning your trip</a>.' + t[j:])

p = root / "sitemap.xml"; s = p.read_text(encoding="utf-8")
if NEW not in s:
    rows = re.findall(rf"<url><loc>[^<]*{OLD}\.html</loc>.*?</url>", s, re.S); must(len(rows) == 2, "sitemap rows not found")
    write(p, s.replace(rows[1], rows[1] + "\n" + "\n".join(re.sub(r"<lastmod>[^<]*", f"<lastmod>{DAY}", r.replace(OLD, NEW)) for r in rows)))
p = root / "llms.txt"; s = p.read_text(encoding="utf-8")
if NEW not in s:
    end = f"{SITE}en/{OLD}.html"; must(s.count(end) >= 1, "llms anchor not found")
    i = s.index(end) + len(end)
    write(p, s[:i] + f" Patients travelling from the UK: {SITE}en/{NEW}.html" + s[i:])
print(f"uk patients page: {done} files changed")

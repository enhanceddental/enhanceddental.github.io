"""DRAFT release, planned for 19 Jan 2027, after the two-week pause on site-wide edits (roadmap tasks 12 and 13).
Set DAY to the real publishing date and check the prices with the clinic before merging.
1. Emergency, children, root canal retreatment and bridges, the pages closest to Google's first page: the answer comes first, plus one
   useful section each, plus links from related pages. Titles and headings are not touched.
2. The price list becomes one line per treatment, each linking to the page that holds the detail. No price changes.
Idempotent; stops the build on a missing anchor."""
import sys, re, json, pathlib, html

root = pathlib.Path(sys.argv[1])
DAY = "2027-01-19"
DATE = {"": "19 يناير 2027", "en/": "19 January 2027"}
GOLD = 'style="color:var(--gold)"'
MARK = "<!--near-page-one-->"


def must(ok, msg):
    if not ok: raise SystemExit("near-page-one: " + msg)


def read(path): return (root / path).read_text(encoding="utf-8")


def write(path, s):
    p = root / path
    if p.read_text(encoding="utf-8") != s: p.write_text(s, encoding="utf-8")


def sub1(pat, rep, s, what):
    s, n = re.subn(pat, lambda m: rep, s, count=1, flags=re.S)
    must(n == 1, f"{what} not found"); return s


def before(s, anchor, new, what):
    must(s.count(anchor) == 1, f"{what}: expected 1 match, got {s.count(anchor)}")
    return s.replace(anchor, new + anchor)


def a(page, text): return f'<a href="{page}.html" {GOLD}>{text}</a>'


def table(head, rows):
    return ('<div class="table-wrap"><table class="price-table"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")


def add_faq(s, items, what):
    """Add questions to the visible list and to the FAQPage data together."""
    if not items: return s
    m = re.search(r'<script type="application/ld\+json">((?:(?!</script>).)*"FAQPage".*?)</script>', s, re.S); must(m, f"{what}: FAQ data not found")
    d = json.loads(m[1])
    d["mainEntity"] += [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in items]
    s = s.replace(m[1], json.dumps(d, ensure_ascii=False))
    i = s.index('<div class="faq">'); j = s.index("</div>", i)
    return s[:j] + "".join(f"<details><summary>{html.escape(q, quote=False)}</summary><p>{html.escape(t, quote=False)}</p></details>" for q, t in items) + s[j:]


def redate(s, pre, what):
    s = sub1(r'<time datetime="[^"]*">([^<]*?)\d+ \S+ 20\d\d</time>',
             f'<time datetime="{DAY}">' + re.search(r'<time datetime="[^"]*">([^<]*?)\d+ \S+ 20\d\d</time>', s)[1] + f"{DATE[pre]}</time>", s, what + " date")
    return sub1(r'"dateModified": "[^"]*"', f'"dateModified": "{DAY}"', s, what + " dateModified")


TEL = f'<a href="tel:+201033522085" {GOLD}><span class="ltr">010 33522085</span></a>'

PAGES = {
 "": {
  "emergency-dental-care": dict(
   lead="عندك وجع شديد أو سنة مكسورة أو ورم؟ اتصل أو ابعت واتساب على 010 33522085، ونحجزلك أقرب ميعاد في عيادة إنهانسد في 6 أكتوبر. بنستقبل الطوارئ في مواعيد العيادة فقط: من السبت للخميس من 2 لـ 10 مساءً. بعد 10 مساءً ويوم الجمعة العيادة مقفولة.",
   price="الكشف مع الأشعة 500 جنيه، وسعر العلاج مكتوب قبل ما نبدأ أي خطوة",
   anchor="<h2>بيحصل إيه في الزيارة؟</h2>",
   body="<h2 id=\"cost\">تكلفة علاج طوارئ الأسنان</h2><p>بتدفع الكشف، وبعده بتعرف سبب الألم وسعر علاجه مكتوبًا قبل ما تقرر. دي أسعارنا المنشورة لأكتر العلاجات اللي بتحتاجها الحالات العاجلة:</p>"
        + table(("العلاج", "السعر"), (("الكشف مع الأشعة", "500 جنيه"), (a("cosmetic-fillings", "حشو بلون السن"), "من 1,500 جنيه"), (a("root-canal-cost", "حشو العصب"), "من 3,000 جنيه، حسب السن وعدد القنوات"),
                 (a("dental-crowns", "تاج زيركون على سن طبيعية"), "3,400 جنيه (كوري) أو 5,400 جنيه (ألماني)"), (a("extractions-wisdom-teeth", "الخلع"), "بعد الكشف، حسب السن")))
        + "<p>حالات كتير بتحتاج خطوة واحدة منهم بس. ولو العلاج محتاج أكتر من زيارة، بنبدأ بإيقاف الألم.</p>",
   faq=[("كشف طوارئ الأسنان بكام؟", "الكشف مع الأشعة في عيادة إنهانسد بـ 500 جنيه. بعد الكشف بتعرف سبب المشكلة وسعر العلاج مكتوبًا قبل ما نبدأ.")]),
  "kids-dentistry": dict(
   price="الكشف 500 جنيه، شامل الأشعة لو طفلك محتاجها، وسعر العلاج مكتوب قبل ما نبدأ",
   anchor="<h2 id=\"baby-teeth-treatment\">علاج السنان اللبنية بيتحدد إزاي؟</h2>",
   body="<h2 id=\"by-age\">طفلك محتاج إيه في كل سن؟</h2>"
        + table(("العمر", "المهم في المرحلة دي"), (("من أول سن لحد سنة", "أول زيارة لطبيب الأسنان، ومسحة معجون فلورايد خفيفة مرتين يوميًا."), ("من سنة لـ 3 سنين", "كشف دوري يلاحظ التسوس بدري، ونصايح للأكل والرضاعة بالليل."),
                 ("من 3 لـ 6 سنين", "معجون بحجم حبة البازلاء، وفلورايد موضعي مرتين في السنة على الأقل."), ("حوالي 6 أو 7 سنين", f"أول ضروس دايمة بتطلع ورا سنان اللبن، ومن غير ما سنة تقع. ده وقت مناسب لسد الشقوق و{a('orthodontics', 'أول متابعة للإطباق')}."),
                 ("من 11 لـ 14 سنة", "ضروس دايمة جديدة بتطلع، وممكن تحتاج سد شقوق هي كمان.")))
        + "<p>المواعيد دي عامة. د. فاطمة هشام بتحدد اللي يناسب طفلك بعد الكشف.</p>",
   faq=[("كشف أسنان الأطفال بكام؟", "الكشف في عيادة إنهانسد بـ 500 جنيه، شامل الأشعة لو طفلك محتاجها. ولو فيه علاج، بتعرف سعره مكتوبًا قبل ما نبدأ.")]),
  "root-canal-retreatment": dict(
   lead="سن متحشي عصب ورجع يوجعك أو ورم حواليه؟ في حالات كتير ممكن ننقذه بإعادة حشو العصب: بنفتح السن، ونشيل الحشو القديم، وننضف القنوات ونطهرها ونقفلها من جديد. في عيادة إنهانسد في 6 أكتوبر بيعملها أخصائي علاج الجذور د. مؤمن جبر، بعد كشف وأشعة يوضحوا هل السن ينفع يتنقذ.",
   who='مين بيعالجك: د. مؤمن جبر، أخصائي علاج الجذور (ماجستير ودكتوراه من جامعة عين شمس، ومدرّس علاج الجذور)',
   glance=("باختصار", (("السعر", "الكشف مع الأشعة 500 جنيه، وسعر إعادة الحشو مكتوب بعده"), ("عدد الزيارات", "غالبًا جلستين أو أكتر"), ("مين بيعملها", a("dr-momen-gabr", "د. مؤمن جبر") + "، أخصائي علاج الجذور"),
           ("الحجز", f"واتساب أو اتصال على {TEL}، من السبت للخميس من 2 لـ 10 مساءً"))),
   anchor="<h2>أسئلة شائعة</h2>",
   body="<h2 id=\"compare\">مقارنة سريعة</h2>"
        + table(("", "إعادة حشو العصب", "الخلع والتعويض"), (("تناسبك لو", "الجذر سليم وباقي جزء كفاية من السن", "الجذر مشروخ أو الباقي من السن قليل"), ("سنك الطبيعي", "بيفضل مكانه", "بيتشال"),
                 ("بعدها", "حشو نهائي، وغالبًا " + a("dental-crowns", "طربوش"), a("dental-implants", "زرعة") + " أو " + a("dental-bridges", "كوبري") + "، حسب الحالة"), ("المدة", "غالبًا جلستين أو أكتر", "الزرعة محتاجة شهور علشان تلتحم بالعظم، والكوبري أسرع")))
        + "<h2 id=\"bring\">تجيب معاك إيه في أول زيارة؟</h2><ul><li>أي أشعة قديمة للسن، حتى لو صورة على الموبايل.</li><li>تاريخ حشو العصب الأول تقريبًا، وهل السن اتركبله طربوش.</li><li>أسماء الأدوية اللي بتاخدها، وأي حساسية من دواء.</li></ul>"
          "<p>في الزيارة دي بنعرف سبب المشكلة، وهل السن ينفع يتنقذ، وعدد الجلسات والتكلفة. والقرار ليك بعدها.</p>",
   faq=[("السن المتحشي عصب بيوجعني وأنا باعض، أعمل إيه؟", "احجز كشف حتى لو الألم خفيف. ممكن السبب التهاب عند طرف الجذر، أو طربوش أو حشو عالي، أو شرخ، والأشعة والكشف بيفرقوا بينهم. لو فيه ورم بينتشر أو حرارة عالية أو صعوبة في البلع أو التنفس، روح طوارئ المستشفى فورًا.")]),
  "dental-bridges": dict(
   who='مين بيعالجك: أخصائية التركيبات د. شذى جمال',
   anchor="<h2>الكوبري بيتعمل إزاي؟</h2>",
   body="<h2 id=\"compare\">الفرق بين الكوبري والزرعة في سطور</h2>"
        + table(("", "كوبري الأسنان", "زراعة الأسنان"), (("السنان المجاورة", "لازم تتبرد", "مش بنلمسها"), ("جراحة", "من غير جراحة", "جراحة بسيطة تحت بنج موضعي"), ("المدة", "غالبًا زيارتين أو أكتر", "غالبًا من 3 لـ 6 شهور قبل التاج النهائي"),
                 ("العظم مكان السن", "ممكن يقل مع الوقت", "الزرعة بتساعد في الحفاظ عليه"), ("السعر", "مكتوب بعد الكشف، حسب عدد الوحدات والخامة", f"الزرعة مع التاج من 12,500 جنيه ({a('dental-implant-cost', 'التفاصيل')})")))
        + "<h2 id=\"units\">محتاج كام وحدة؟</h2><ul><li><b>سنة واحدة ناقصة:</b> غالبًا 3 وحدات.</li><li><b>سنتين ناقصين جنب بعض:</b> غالبًا 4 وحدات.</li><li><b>مسافة أطول:</b> ممكن تحتاج سنان حاملة أكتر، أو زرعات بدل الكوبري.</li></ul><p>العدد النهائي بيتحدد بعد الكشف والأشعة.</p>",
   faq=[]),
 },
 "en/": {
  "emergency-dental-care": dict(
   lead="Severe toothache, a broken tooth or swelling? Call or WhatsApp 010 33522085 and we will book you the nearest available slot at Enhanced Dental Clinic in 6th of October. We see emergencies during clinic hours only: Saturday to Thursday, 2 PM to 10 PM. The clinic is closed after 10 PM and on Friday.",
   price="Check-up with X-ray EGP 500, then a written price before any treatment starts",
   anchor="<h2>What happens at the visit</h2>",
   body="<h2 id=\"cost\">What emergency treatment costs</h2><p>You pay for the check-up, then you know the cause and the written price of treatment before you decide. These are our published prices for what urgent cases most often need:</p>"
        + table(("Treatment", "Price"), (("Check-up with X-ray", "EGP 500"), (a("cosmetic-fillings", "Tooth-coloured filling"), "From EGP 1,500"), (a("root-canal-cost", "Root canal treatment"), "From EGP 3,000, depending on the tooth and number of canals"),
                 (a("dental-crowns", "Zirconia crown on a natural tooth"), "EGP 3,400 (Korean) or EGP 5,400 (German)"), (a("extractions-wisdom-teeth", "Extraction"), "After the examination, depending on the tooth")))
        + "<p>Many cases need only one of these. If treatment takes more than one visit, stopping the pain comes first.</p>",
   faq=[("How much is an emergency dental check-up?", "The check-up with X-ray at Enhanced Dental Clinic is EGP 500. After it you know what is wrong and get the treatment price in writing before we start.")]),
  "kids-dentistry": dict(
   price="Check-up EGP 500, including an X-ray if your child needs one, then a written price before any treatment",
   anchor="<h2 id=\"baby-teeth-treatment\">How treatment for baby teeth is decided</h2>",
   body="<h2 id=\"by-age\">What your child needs at each age</h2>"
        + table(("Age", "What matters at this stage"), (("First tooth to 12 months", "The first dental visit, and a thin smear of fluoride toothpaste twice a day."), ("1 to 3 years", "Regular check-ups that catch decay early, with advice on food and night feeds."),
                 ("3 to 6 years", "A pea-sized amount of toothpaste, and fluoride varnish at least twice a year."), ("Around 6 or 7 years", f"The first permanent molars come through behind the baby teeth, without a tooth falling out first. A good time for fissure sealants and {a('orthodontics', 'a first bite check')}."),
                 ("11 to 14 years", "More permanent molars come through, and they may need sealants too.")))
        + "<p>These ages are a general guide. Dr. Fatma Hesham decides what suits your child after the check-up.</p>",
   faq=[("How much is a children's dental check-up?", "A check-up at Enhanced Dental Clinic is EGP 500, including an X-ray if your child needs one. If treatment is needed, you get the price in writing before we start.")]),
  "root-canal-retreatment": dict(
   lead="Has a root-treated tooth started to hurt or swell again? In many cases it can still be saved with retreatment: we reopen the tooth, remove the old filling, clean and disinfect the canals, and seal them again. At Enhanced Dental Clinic in 6th of October this is done by our endodontist, Dr. Momen Gabr, after an examination and X-ray show whether the tooth can be saved.",
   who='Who treats you: Dr. Momen Gabr, endodontist (MSc and PhD, Ain Shams University; lecturer of endodontics)',
   glance=("At a glance", (("Price", "Check-up with X-ray EGP 500, then a written price for the retreatment"), ("Visits", "Often two or more"), ("Who does it", a("dr-momen-gabr", "Dr. Momen Gabr") + ", endodontist"),
           ("Book", f"WhatsApp or call {TEL}, open Sat–Thu 2–10 PM"))),
   anchor="<h2>Common questions</h2>",
   body="<h2 id=\"compare\">A quick comparison</h2>"
        + table(("", "Retreatment", "Extraction and replacement"), (("Suits you if", "The root is sound and enough tooth is left", "The root is cracked or too little tooth is left"), ("Your own tooth", "Stays in place", "Is removed"),
                 ("Afterwards", "A final filling, and often a " + a("dental-crowns", "crown"), "An " + a("dental-implants", "implant") + " or a " + a("dental-bridges", "bridge") + ", depending on the case"), ("Time", "Often two visits or more", "An implant needs months to join with the bone; a bridge is quicker")))
        + "<h2 id=\"bring\">What to bring to the first visit</h2><ul><li>Any old X-rays of the tooth, even a photo on your phone.</li><li>Roughly when the first root canal was done, and whether the tooth has a crown.</li><li>The names of your medicines and any drug allergies.</li></ul>"
          "<p>At this visit we find the cause, whether the tooth can be saved, the number of visits and the cost. The decision is then yours.</p>",
   faq=[("My root-treated tooth hurts when I bite. What should I do?", "Book a check-up even if the pain is mild. The cause may be inflammation at the root tip, a high crown or filling, or a crack, and the examination and X-ray tell them apart. For spreading swelling, a high fever, or trouble swallowing or breathing, go to a hospital emergency department straight away.")]),
  "dental-bridges": dict(
   who='Who treats you: our prosthodontist, Dr. Shada Gamal',
   anchor="<h2>How a bridge is made</h2>",
   body="<h2 id=\"compare\">Bridge and implant side by side</h2>"
        + table(("", "Dental bridge", "Dental implant"), (("Neighbouring teeth", "Have to be filed down", "Are not touched"), ("Surgery", "None", "Minor surgery under local anaesthetic"), ("Time", "Usually two or more visits", "Usually 3 to 6 months before the final crown"),
                 ("Bone under the missing tooth", "Can shrink over time", "The implant helps to preserve it"), ("Price", "In writing after the check-up, by number of units and material", f"Implant with crown from EGP 12,500 ({a('dental-implant-cost', 'details')})")))
        + "<h2 id=\"units\">How many units will I need?</h2><ul><li><b>One missing tooth:</b> usually 3 units.</li><li><b>Two missing teeth side by side:</b> usually 4 units.</li><li><b>A longer gap:</b> may need more supporting teeth, or implants instead of a bridge.</li></ul><p>The final number is confirmed after the check-up and X-ray.</p>",
   faq=[]),
 }}
CSS = {  # the site keeps these styles inside each page that uses them
 "price-table": "<style>.table-wrap{overflow-x:auto;margin:18px 0}.price-table{width:100%;border-collapse:collapse}.price-table th,.price-table td{padding:12px 14px;border-bottom:1px solid rgba(201,169,110,.25);text-align:start}.price-table th{color:var(--gold);font-weight:500}</style>",
 "aeo-facts": "<style>.aeo-facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px 32px;margin:18px 0 8px;padding:24px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}.aeo-facts dt{font:400 11px/1.4 var(--f-body-lat);letter-spacing:.22em;text-transform:uppercase;color:var(--faint)}[dir=rtl] .aeo-facts dt{font:400 13px/1.4 var(--f-body-ar);letter-spacing:0}.aeo-facts dd{margin:6px 0 0;color:var(--cream)}@media(max-width:720px){.aeo-facts{grid-template-columns:1fr}}</style>",
}
PROFILE = {"root-canal-retreatment": "dr-momen-gabr", "dental-bridges": "dr-shada-gamal"}

# Links from related pages: target -> (link text by language, pages)
LINKS = {
 "emergency-dental-care": ({"": "طوارئ أسنان في 6 أكتوبر", "en/": "Emergency dentist in 6th of October"}, ("tooth-nerve-inflammation", "root-canal-retreatment", "does-root-canal-hurt", "kids-dentistry", "replace-old-crown", "tooth-sensitivity")),
 "kids-dentistry": ({"": "دكتور أسنان أطفال في 6 أكتوبر", "en/": "Children&#x27;s dentist in 6th of October"}, ("signs-you-need-a-filling", "broken-tooth", "is-it-a-dental-emergency", "clear-aligners-vs-braces", "toothache-at-night")),
 "root-canal-retreatment": ({"": "إعادة حشو العصب: لما السن المتحشي يرجع يوجع", "en/": "Root canal retreatment: when an old root canal hurts again"}, ("dental-crowns", "is-it-a-dental-emergency", "emergency-dental-care", "veneers-vs-crowns", "signs-you-need-a-filling")),
 "dental-bridges": ({"": "كوبري الأسنان: مين يناسبه وكوبري ولا زرعة؟", "en/": "Dental bridges: who they suit, and bridge or implant?"}, ("root-canal-retreatment", "veneers-vs-crowns", "full-mouth-rehabilitation", "extractions-wisdom-teeth", "wisdom-tooth-removal", "bone-grafting-for-implants")),
}
NEXT = {"": "<h2>اقرأ أيضًا</h2><ul>", "en/": "<h2>Read next</h2><ul>"}

# One line per treatment; the linked page holds the detail
PRICES = {
 "": dict(
  implants=(a("dental-implant-cost", "زراعة الأسنان"), "من 6,000 إلى 25,000 جنيه للزرعة", "حسب النوع. يُضاف 6,500 جنيه لتاج الزيركون الألماني · " + a("dental-implant-cost", "أسعار الأنواع بالتفصيل")),
  crowns=(a("dental-crowns", "تاج زيركون على سن طبيعية"), "3,400 جنيه (كوري)<br>5,400 جنيه (ألماني)", "للتاج الواحد"),
  braces=(a("orthodontics", "التقويم الثابت"), "من 20,000 إلى 35,000 جنيه", "30% مقدم والباقي على مدة العلاج بدون فوائد · " + a("orthodontics", "القسط والمثبّت والمتابعة")),
  bridge=(a("dental-bridges", "كوبري الأسنان") + "، و" + a("dentures", "طقم الأسنان") + "، و" + a("extractions-wisdom-teeth", "الخلع"), "بعد الكشف", "السعر مكتوب حسب حالتك، قبل ما نبدأ")),
 "en/": dict(
  implants=(a("dental-implant-cost", "Dental implant"), "EGP 6,000–25,000 for the implant", "By implant type. Add EGP 6,500 for the German zirconia crown · " + a("dental-implant-cost", "Prices by implant type")),
  crowns=(a("dental-crowns", "Zirconia crown on a natural tooth"), "EGP 3,400 (Korean)<br>EGP 5,400 (German)", "Per crown"),
  braces=(a("orthodontics", "Fixed braces"), "EGP 20,000–35,000", "30% in advance, the rest over the treatment, no interest · " + a("orthodontics", "Instalments, retainer and follow-up")),
  bridge=(a("dental-bridges", "Bridge") + ", " + a("dentures", "denture") + " or " + a("extractions-wisdom-teeth", "extraction"), "After the examination", "Written price for your case before we start")),
}
CELL = '<td style="padding:10px 12px;border-bottom:1px solid var(--line)">'

for pre in ("", "en/"):
    for page, e in PAGES[pre].items():
        path = f"{pre}{page}.html"; s = read(path)
        if MARK in s: continue
        if "lead" in e: s = sub1(r'(?<=</h1>)<p class="lead">.*?</p>', f'<p class="lead">{e["lead"]}</p>', s, path + " lead")
        if "price" in e: s = sub1(r'(?<=<dl class="aeo-facts"><div>)(<dt>[^<]*</dt>)<dd>.*?</dd>', re.search(r'<dl class="aeo-facts"><div>(<dt>[^<]*</dt>)', s)[1] + f'<dd>{e["price"]}</dd>', s, path + " price fact")
        if "who" in e:
            line = f'<p>{a(PROFILE[page], e["who"])}</p>'
            s = sub1(r'(?<=<div class="prose rv">)<p><a href="doctors\.html"[^>]*>[^<]*</a></p>', line, s, path + " who treats you")
            if "glance" in e:
                h, facts = e["glance"]
                s = s.replace(line, line + f'<h2>{h}</h2><dl class="aeo-facts">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts) + "</dl>", 1)
        s = before(s, e["anchor"], MARK + e["body"], path)
        for cls, css in CSS.items():
            if f'class="{cls}"' in s and f".{cls}{{" not in s: s = s.replace("</head>", css + "</head>", 1)
        write(path, redate(add_faq(s, e["faq"], path), pre, path))

    for target, (text, pages) in LINKS.items():
        for page in pages:
            path = f"{pre}{page}.html"; t = read(path); must(t.count(NEXT[pre]) == 1, f"{path}: related list not found")
            i = t.index(NEXT[pre]); related = t[i:t.index("</ul>", i)]
            if f'href="{target}.html"' not in related: write(path, t.replace(NEXT[pre], f'{NEXT[pre]}<li><a href="{target}.html">{text[pre]}</a></li>'))

    path = f"{pre}dental-prices.html"; s = read(path)
    if MARK not in s:
        t = re.search(r"<table.*?</table>", s, re.S)[0]; rows = re.findall(r"<tr>.*?</tr>", t, re.S); must(len(rows) == 18, f"{path}: expected 18 rows, got {len(rows)}")
        line = {k: "<tr>" + "".join(f"{CELL}{c}</td>" for c in v) + "</tr>" for k, v in PRICES[pre].items()}
        must(all(r.count(k) for r, k in ((rows[7], "3,400"), (rows[8], "5,400"), (rows[9], "6,500"), (rows[13], "25,000"), (rows[14], "35,000"), (rows[16], "500"), (rows[17], "clear-aligners"))), f"{path}: price rows moved")
        new = rows[:7] + [line["crowns"], line["implants"], line["braces"], rows[17], line["bridge"]]
        # the "prices updated" date stays as it is: the layout changes, the prices don't
        write(path, s.replace(t, MARK + t[:t.index("<thead>")] + "<thead>" + new[0] + "</thead><tbody>" + "".join(new[1:]) + "</tbody></table>"))

print("near-page-one: 4 pages strengthened and the price list shortened, in both languages")

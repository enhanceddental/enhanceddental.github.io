"""first planned for 19 Jan 2027, brought forward to 25 Dec 2026, together with the near-page-one release (publish that one first).
1. The main Gulf page opens with a plain answer and two tables: trips, visits and price per treatment, then approximate prices in the six Gulf
   currencies. No new country pages, and the country pages are not touched. Set DAY to the publishing date. The currency amounts are the ones on
   the country pages (22 Dec 2026 rates): refresh both together if the rate has moved.
2. Links to useful pages that very few others link to. Idempotent; stops the build on a missing anchor."""
import sys, re, pathlib

root = pathlib.Path(sys.argv[1])
DAY, PAGE, MARK = "2026-12-25", "dental-treatment-egypt-gulf-faq", "<!--gulf-at-a-glance-->"
GOLD = 'style="color:var(--gold)"'
CSS = "<style>.table-wrap{overflow-x:auto;margin:18px 0}.price-table{width:100%;border-collapse:collapse}.price-table th,.price-table td{padding:12px 8px;border-bottom:1px solid rgba(201,169,110,.25);text-align:start}.price-table th{color:var(--gold);font-weight:500}</style>"


def must(ok, msg):
    if not ok: raise SystemExit("gulf-page: " + msg)


def read(path): return (root / path).read_text(encoding="utf-8")


def write(path, s):
    if read(path) != s: (root / path).write_text(s, encoding="utf-8")


def sub1(pat, rep, s, what):
    s, n = re.subn(pat, lambda m: rep, s, count=1, flags=re.S)
    must(n == 1, f"{what} not found"); return s


def a(page, text): return f'<a href="{page}.html" {GOLD}>{text}</a>'


def table(head, rows):
    return ('<div class="table-wrap"><table class="price-table"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")


GULF = {
 "": dict(
  lead="يمكنك علاج أسنانك في مصر خلال زيارة واحدة أو أكثر حسب العلاج. في عيادة إنهانسد في 6 أكتوبر، القاهرة الكبرى، تبدأ الزرعة مع التاج من 12,500 جنيه، وسعر فينير الإيماكس 5,000 جنيه للسن، وهي أسعار المرضى المصريين نفسها. تحتاج الزراعة إلى رحلتين على الأقل عادةً، وتُكتب خطتك النهائية بعد الفحص والأشعة.",
  first="<h2>التخطيط للرحلة</h2>", date="25 ديسمبر 2026",
  body='<h2 id="plan">كم رحلة تحتاج، وكم التكلفة؟</h2>'
   + table(("العلاج", "الرحلات والزيارات", "السعر بالجنيه"), ((a("dental-implants", "زراعة سن مع التاج"), "رحلتان على الأقل، بينهما 3 إلى 6 أشهر عادةً", "12,500 إلى 31,500 حسب النوع"), (a("veneers", "فينير الإيماكس"), "رحلة واحدة، زيارتان أو ثلاث", "5,000 للسن"),
            (a("veneers", "فينير الكومبوزيت"), "غالبًا زيارة واحدة", "من 2,500 للسن"), (a("root-canal-treatment", "علاج العصب"), "زيارة أو أكثر", "من 3,000، والتاج منفصل"), (a("teeth-whitening", "التبييض في العيادة"), "زيارة واحدة عادةً", "من 3,000")))
   + '<p>الفحص مع الأشعة 500 جنيه. وهذا جدول للتخطيط فقط، لأن عدد الأيام والسعر النهائي يعتمدان على حالتك.</p><h2 id="currency">الأسعار التقريبية بعملتك</h2>'
   + table(("العملة", "زرعة مع تاج", "فينير إيماكس للسن", "تاج زيركون"), (("ريال سعودي", "870 إلى 2,190", "350", "235 إلى 375"), ("درهم إماراتي", "850 إلى 2,145", "340", "230 إلى 370"), ("دينار كويتي", "72 إلى 181", "29", "20 إلى 31"), ("ريال قطري", "845 إلى 2,135", "340", "230 إلى 365"), ("دينار بحريني", "88 إلى 221", "35", "24 إلى 38"), ("ريال عماني", "89 إلى 225", "36", "24 إلى 39")))
   + '<p>أرقام تقريبية بحسب أسعار الصرف في 22 ديسمبر 2026. تدفع السعر بالجنيه المصري، فيتغير المقابل بعملتك مع سعر الصرف. ولا تشمل الأرقام السفر والإقامة، فأضفهما قبل أن تقارن بعرض طبيب قريب منك.</p>'),
 "en/": dict(
  lead="You can have dental treatment in Egypt in one visit or several, depending on what you need. At Enhanced Dental Clinic in 6th of October, Greater Cairo, an implant with its crown starts from EGP 12,500 and an E.max veneer is EGP 5,000 per tooth, the same prices Egyptian patients pay. Implants usually need at least two trips, and your final plan is written after an examination and X-ray.",
  first="<h2>Planning your trip</h2>", date="25 December 2026",
  body='<h2 id="plan">How many trips, and what does it cost?</h2>'
   + table(("Treatment", "Trips and visits", "Price in EGP"), ((a("dental-implants", "One implant with its crown"), "Usually at least two trips, 3 to 6 months apart", "12,500 to 31,500, by implant type"), (a("veneers", "E.max veneers"), "One trip, two to three visits", "5,000 per tooth"),
            (a("veneers", "Composite veneers"), "Often one visit", "From 2,500 per tooth"), (a("root-canal-treatment", "Root canal treatment"), "One visit or more", "From 3,000, crown separate"), (a("teeth-whitening", "In-clinic whitening"), "Usually one visit", "From 3,000")))
   + '<p>The check-up with X-ray is EGP 500. Use this table for planning only: the number of days and the final price depend on your case.</p><h2 id="currency">Approximate prices in your currency</h2>'
   + table(("Currency", "Implant with crown", "E.max veneer, per tooth", "Zirconia crown"), (("Saudi riyal", "870 to 2,190", "350", "235 to 375"), ("UAE dirham", "850 to 2,145", "340", "230 to 370"), ("Kuwaiti dinar", "72 to 181", "29", "20 to 31"), ("Qatari riyal", "845 to 2,135", "340", "230 to 365"), ("Bahraini dinar", "88 to 221", "35", "24 to 38"), ("Omani rial", "89 to 225", "36", "24 to 39")))
   + '<p>Approximate, using exchange rates from 22 December 2026. You pay the Egyptian-pound price, so the amount in your currency moves with the rate. Flights and your stay are not included, so add them before you compare with a dentist near you.</p>'),
}

# target -> (text by language, pages that should link to it)
LINKS = {
 "after-wisdom-tooth-removal": (("تعليمات الأيام الأولى بعد خلع ضرس العقل", "After wisdom tooth removal: the first days"), ("dental-care-for-visitors-to-egypt", "is-it-a-dental-emergency", "toothache-at-night")),
 "clear-aligners-vs-braces": (("التقويم الشفاف أم التقويم الثابت؟", "Clear aligners or braces?"), ("kids-dentistry", "general-dentistry", "cosmetic-dentistry")),
 "dr-fatma-hesham": (("د. فاطمة هشام، طبيبة أسنان أطفال", "Dr. Fatma Hesham, pediatric dentist"), ("is-it-a-dental-emergency", "broken-tooth", "signs-you-need-a-filling")),
 "dr-momen-gabr": (("د. مؤمن جبر، أخصائي علاج الجذور", "Dr. Momen Gabr, endodontist"), ("root-canal-treatment", "root-canal-cost", "does-root-canal-hurt", "root-canal-vs-extraction", "tooth-nerve-inflammation")),
 "replace-old-crown": (("متى يحتاج التاج القديم إلى تغيير؟", "When should an old crown be replaced?"), ("dental-crowns", "veneers-vs-crowns", "root-canal-retreatment")),
 "teeth-whitening-what-to-expect": (("ماذا تتوقع في جلسة التبييض؟", "What to expect from professional whitening"), ("dental-care-for-visitors-to-egypt", "scaling-and-polishing", "whitening-cost")),
}
NEXT = {"": "<h2>اقرأ أيضًا</h2><ul>", "en/": "<h2>Read next</h2><ul>"}

for i, pre in enumerate(("", "en/")):
    e, path = GULF[pre], f"{pre}{PAGE}.html"; s = read(path)
    if MARK not in s:
        must(s.count(e["first"]) == 1, f"{path}: first section not found")
        s = sub1(r'(?<=</h1>)<p class="lead">.*?</p>', f'<p class="lead">{e["lead"]}</p>', s, path + " lead").replace(e["first"], MARK + e["body"] + e["first"])
        if ".price-table{" not in s: s = s.replace("</head>", CSS + "</head>", 1)
        old = re.search(r'<time datetime="[^"]*">(\D*)', s)[1]
        s = sub1(r'<time datetime="[^"]*">[^<]*</time>', f'<time datetime="{DAY}">{old}{e["date"]}</time>', s, path + " date")
        write(path, s)
    for target, (text, pages) in LINKS.items():
        for page in pages:
            path = f"{pre}{page}.html"; t = read(path); must(t.count(NEXT[pre]) == 1, f"{path}: related list not found")
            main = t[t.index("<main"):t.index("</main>")]  # the footer links some of these on every page
            if f'href="{target}.html"' not in main: write(path, t.replace(NEXT[pre], f'{NEXT[pre]}<li><a href="{target}.html">{text[i]}</a></li>'))
print("gulf-page: main Gulf page and links updated")

"""24 Dec 2026: answer what people in 6 October ask Google about braces and bridges: how instalments work out, how to choose an
orthodontist, the drawbacks of a bridge and what its price depends on (AR + EN). Also shortens one over-long description.
Published prices and terms only (braces 20,000 to 35,000, 30% in advance, no interest). Idempotent; stops the build on a missing anchor."""
import sys, re, json, pathlib, html

root = pathlib.Path(sys.argv[1])
GOLD = 'style="color:var(--gold)"'
MARK = "<!--braces-bridges-->"
CSS = "<style>.table-wrap{overflow-x:auto;margin:18px 0}.price-table{width:100%;border-collapse:collapse}.price-table th,.price-table td{padding:12px 14px;border-bottom:1px solid rgba(201,169,110,.25);text-align:start}.price-table th{color:var(--gold);font-weight:500}#instalments~.table-wrap :is(th,td){padding:12px 7px}</style>"


def must(ok, msg):
    if not ok: raise SystemExit("braces-bridges: " + msg)


def link(href, label): return f'<a href="{href}" {GOLD}>{label}</a>'


def table(head, rows):
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return ('<div class="table-wrap"><table class="price-table"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head)
            + f"</tr></thead><tbody>{r}</tbody></table></div>")


def plan(unit):
    """30% in advance, the rest split evenly over 12, 18 or 24 months, rounded to the nearest 10."""
    rows = []
    for total in (20000, 27500, 35000):
        rest = total * 0.7
        rows.append([unit(total), unit(round(total * 0.3))] + [unit(round(rest / m, -1)) for m in (12, 18, 24)])
    return rows


def add_faq(s, items, what):
    for q, a in reversed(items):
        summary = f"<summary>{html.escape(q, quote=False)}</summary>"
        if summary in s: continue
        i = s.find('<div class="faq">'); must(i > 0, f"{what}: no FAQ list")
        j = s.find("</details>", i) + len("</details>")
        s = s[:j] + f"<details>{summary}<p>{a}</p></details>" + s[j:]

    def data(m):
        d = json.loads(m[1])
        if not isinstance(d, dict) or d.get("@type") != "FAQPage": return m[0]
        have = {x["name"] for x in d["mainEntity"]}
        for q, a in reversed(items):
            if q not in have:
                text = html.unescape(re.sub(r"<[^>]+>", "", a))
                d["mainEntity"].insert(1, {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": text}})
        return f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>'
    s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', data, s, flags=re.S)
    must(all(json.dumps(q, ensure_ascii=False) in s for q, _ in items), f"{what}: FAQ data not updated")
    return s


NUM = lambda n: f"{int(n):,}"

# page: (insert before this heading, new section, new questions)
PAGES = {
 "orthodontics.html": ("<h2>المخاطر والحدود</h2>",
  '<h2 id="instalments">قسط تقويم الأسنان بيطلع كام في الشهر؟</h2><p>بتدفع 30% مقدم، والباقي بيتقسم على مدة العلاج من غير فوائد. ده مثال تقريبي لو الباقي اتقسم بالتساوي (الأرقام بالجنيه):</p>'
  + table(("السعر", "المقدم", "12 شهر", "18 شهر", "24 شهر"), plan(NUM))
  + '<p>الأرقام دي للتوضيح. مدة علاجك وقسطك بيتكتبوا في خطتك بعد الكشف والأشعة، والكشف بالأشعة بـ 500 جنيه. المثبّت بعد التقويم بـ 5,000 جنيه للفك الواحد ومش داخل في الجدول.</p>',
  [("إزاي أختار دكتور تقويم أسنان في 6 أكتوبر؟", "اسأل خمس أسئلة قبل ما تبدأ: هل اللي هيعالجك أخصائي تقويم؟ هل نفس الدكتور هيتابعك كل زيارة؟ المدة المتوقعة كام؟ السعر المكتوب شامل إيه، والمثبّت بكام؟ ولو في تقسيط، هل عليه فوائد؟ في إنهانسد التقويم مع أخصائيين، د. رامي محمد ود. عاصم شرباش، والخطة والسعر بيتكتبوا قبل ما تبدأ."),
   ("قسط التقويم كام في الشهر؟", "بعد مقدم 30%، الباقي بيتقسم على مدة العلاج من غير فوائد. مثلًا حالة بـ 20,000 جنيه على 18 شهر: مقدم 6,000 وحوالي 780 جنيه في الشهر. القسط الفعلي بيتحدد في خطتك المكتوبة.")]),
 "en/orthodontics.html": ("<h2>Risks and limitations</h2>",
  '<h2 id="instalments">What do braces cost per month?</h2><p>You pay 30% in advance and the rest over the treatment, with no interest. This is a rough example if the rest is split evenly (in EGP):</p>'
  + table(("Price", "Deposit", "12 mo.", "18 mo.", "24 mo."), plan(NUM))
  + '<p>These figures are examples. Your treatment time and instalment are written in your plan after the check-up and X-ray, which cost EGP 500. The retainer after braces is EGP 5,000 per jaw and is not included in the table.</p>',
  [("How do I choose an orthodontist in 6th of October?", "Ask five things before you start: is the person treating you a specialist orthodontist, will the same dentist see you at each visit, how long should it take, what does the written price include and how much is the retainer, and is there interest on instalments? At Enhanced, braces are with two orthodontists, Dr. Ramy Mohamed and Dr. Assem Sharabash, and you get the plan and price in writing before you start."),
   ("How much are braces per month?", "After 30% in advance, the rest is split over your treatment with no interest. For example, a EGP 20,000 case over 18 months is EGP 6,000 in advance and about EGP 780 a month. Your written plan sets the actual instalment.")]),
 "dental-bridges.html": ("<h2>العناية بالكوبري</h2>",
  f'<h2 id="drawbacks">عيوب كوبري الأسنان</h2><ul><li>لازم نبرد من السنتين اللي على الجانبين، والبرد ده مش بيرجع، حتى لو كانوا سلام.</li><li>لو التنظيف تحته مش كويس، ممكن يحصل تسوس تحت الطربوش أو التهاب في اللثة.</li><li>لو سنة حاملة حصل فيها مشكلة، ممكن الكوبري كله يحتاج يتغير.</li><li>مش بيعوض الجذر، فالعضم مكان السنة الناقصة ممكن يقل مع الوقت.</li></ul><p>علشان كده بنشوف الأول لو {link("dental-implants.html", "زراعة الأسنان")} تناسبك، خصوصًا لو السنان اللي جنب الفراغ سليمة.</p>'
  f'<h2 id="price">سعر كوبري الأسنان بيعتمد على إيه؟</h2><ul><li><b>عدد الوحدات:</b> الكوبري اللي بيعوض سنة واحدة غالبًا 3 وحدات: السنة الناقصة وطربوشين على السنتين اللي جنبها.</li><li><b>الخامة:</b> نوع الخامة بيتحدد حسب مكان السنة والعضة.</li><li><b>حالة السنان الحاملة:</b> لو سنة منهم محتاجة حشو أو {link("root-canal-treatment.html", "حشو عصب")} الأول، بيتحسب لوحده.</li></ul><p>السعر بيتكتبلك بعد الكشف وقبل ما نبدأ. وللمقارنة، {link("dental-implant-cost.html", "سعر الزرعة بالطربوش")} منشور على الموقع.</p>',
  [("إيه عيوب كوبري الأسنان؟", "أهم عيب إن السنتين اللي جنب الفراغ لازم يتبردوا، حتى لو سلام. وكمان محتاج تنظيف تحته كل يوم، ولو سنة حاملة حصل فيها مشكلة ممكن الكوبري كله يتغير."),
   ("كوبري يعوض سنة واحدة كام وحدة؟", "غالبًا 3 وحدات: السنة الناقصة وطربوشين على السنتين اللي جنبها. العدد النهائي بيتحدد بعد الكشف والأشعة.")]),
 "en/dental-bridges.html": ("<h2>Looking after a bridge</h2>",
  f'<h2 id="drawbacks">Drawbacks of a dental bridge</h2><ul><li>The teeth on both sides have to be filed down, which can\'t be undone, even if they are healthy.</li><li>If it isn\'t cleaned well underneath, decay can start under a crown or the gum can become inflamed.</li><li>If a supporting tooth has a problem, the whole bridge may need replacing.</li><li>It doesn\'t replace the root, so the bone under the missing tooth can shrink over time.</li></ul><p>That is why we first check whether a {link("dental-implants.html", "dental implant")} suits you, especially when the neighbouring teeth are healthy.</p>'
  f'<h2 id="price">What does the price of a bridge depend on?</h2><ul><li><b>Number of units:</b> a bridge that replaces one tooth is usually 3 units: the missing tooth and a crown on each neighbour.</li><li><b>Material:</b> chosen for the tooth\'s position and your bite.</li><li><b>The supporting teeth:</b> if one needs a filling or {link("root-canal-treatment.html", "root canal treatment")} first, that is priced separately.</li></ul><p>You get the price in writing after the check-up, before we start. To compare, {link("dental-implant-cost.html", "implant prices with the crown")} are on our website.</p>',
  [("What are the disadvantages of a dental bridge?", "The main one is that the teeth on both sides of the gap have to be filed down, even if they are healthy. It also needs cleaning underneath every day, and if a supporting tooth has a problem the whole bridge may need replacing."),
   ("How many units is a bridge for one missing tooth?", "Usually 3 units: the missing tooth and a crown on each neighbour. The final number is confirmed after the check-up and X-ray.")]),
}

for name, (anchor, section, faq) in PAGES.items():
    p = root / name; s = p.read_text(encoding="utf-8"); old = s
    if MARK not in s:
        must(s.count(anchor) == 1, f"{name}: anchor missing")
        s = s.replace(anchor, MARK + section + anchor)
        s = s.replace("</head>", CSS + "</head>", 1)
    s = add_faq(s, faq, name)
    if s != old:
        d, text = ("24 December 2026", "Last updated: ") if name.startswith("en/") else ("24 ديسمبر 2026", "آخر تحديث: ")
        s, n = re.subn(r'<time datetime="[\d-]+">(?:Last updated|آخر تحديث): [^<]*</time>', f'<time datetime="2026-12-24">{text}{d}</time>', s)
        must(n == 1, f"{name}: date line")
        s = re.sub(r'("dateModified": ?")[\d-]+', r"\g<1>2026-12-24", s)
        p.write_text(s, encoding="utf-8")

# Google cuts descriptions at about 160 characters
p = root / "en/veneers-cost.html"; s = p.read_text(encoding="utf-8")
s = s.replace("What affects the cost. Clear prices, updated December 2026.", "What affects the cost, updated December 2026.")
m = re.search(r'<meta name="description" content="([^"]*)"', s); must(m and len(html.unescape(m[1])) <= 160, "en/veneers-cost: description")
p.write_text(s, encoding="utf-8")
print("braces-bridges: ok")

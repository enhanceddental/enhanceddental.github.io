"""Dr. Ahmed, 26 Dec 2026: "I want people to come from Google search and maps".
Existing pages that Google already shows in Egypt just below its first page (Search Console, 1-25 Dec): braces, the price list, the
6th of October page and the Sheikh Zayed page. The answer comes first, a few useful sections and questions are added, and related guides
link to them. No new pages, titles or prices. Also corrects a line promising the clinic opens after hours, which contradicted the hours.
Idempotent; stops the build on a missing anchor."""
import sys, re, json, pathlib, html

root = pathlib.Path(sys.argv[1])
GOLD = 'style="color:var(--gold)"'
MARK = "<!--local-searches-->"
TABLE_CSS = "<style>.table-wrap{overflow-x:auto;margin:18px 0}.price-table{width:100%;border-collapse:collapse}.price-table th,.price-table td{padding:12px 14px;border-bottom:1px solid rgba(201,169,110,.25);text-align:start}.price-table th{color:var(--gold);font-weight:500}</style>"


def must(ok, msg):
    if not ok: raise SystemExit("local-searches: " + msg)


def a(page, text): return f'<a href="{page}.html" {GOLD}>{text}</a>'


def table(head, rows):
    return ('<div class="table-wrap"><table class="price-table"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")


def add_faq(s, items, what):
    """Add questions to the visible list and to the FAQPage data together."""
    m = re.search(r'<script type="application/ld\+json">((?:(?!</script>).)*"FAQPage".*?)</script>', s, re.S); must(m, f"{what}: FAQ data not found")
    d = json.loads(m[1])
    node = next(n for n in d.get("@graph", [d]) if n.get("@type") == "FAQPage")
    node["mainEntity"] += [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in items]
    s = s.replace(m[1], json.dumps(d, ensure_ascii=False))
    must(s.count('<div class="faq">') == 1, f"{what}: question list not found")
    i = s.index('<div class="faq">'); j = s.index("</div>", i)
    return s[:j] + "".join(f"<details><summary>{html.escape(q, quote=False)}</summary><p>{html.escape(t, quote=False)}</p></details>" for q, t in items) + s[j:]


PAGES = {
 "orthodontics": dict(
  lead="دكتور تقويم أسنان في 6 أكتوبر: في عيادة إنهانسد بيتابع التقويم أخصائيان، د. رامي محمد ود. عاصم شرباش، للأطفال والكبار. التقويم الثابت من 20,000 إلى 35,000 جنيه حسب الحالة، بمقدم 30% والباقي على مدة العلاج بدون فوائد.",
  anchor="<h2>مناسب لمين؟</h2>", keep_lead=True,
  body="<h2 id=\"child-signs\">إمتى طفلك محتاج كشف تقويم؟</h2><ul><li>سنانه مزدحمة، أو طالعة بعيد عن مكانها.</li><li>السنان الأمامية بارزة لقدام، أو السنان اللي تحت قافلة قدام اللي فوق.</li><li>سنان اللبن وقعت بدري قوي أو اتأخرت عن وقتها.</li><li>لسه بيمص صباعه بعد ما سنانه الدايمة بدأت تطلع.</li><li>بيلاقي صعوبة وهو بيقطم أو بيمضغ، أو بيعض خده كتير.</li></ul><p>العلامات دي معناها كشف، مش بالضرورة تقويم. وممكن الأخصائي يقولك نستنى ونتابع.</p>"
       "<h2 id=\"fixed-or-clear\">تقويم ثابت ولا شفاف؟</h2>"
       + table(("", "التقويم الثابت", a("clear-aligners", "التقويم الشفاف")), (("الشكل", "حاصرات وسلك ظاهرين", "قوالب شفافة بتبان بصعوبة"), ("الأكل والتفريش", "محتاج عناية أكتر حوالين الجهاز", "بتشيله وقت الأكل والتفريش"),
                ("الالتزام", "ثابت طول الوقت", "لازم تلبسه أغلب اليوم"), ("السعر", "من 20,000 إلى 35,000 جنيه", "مكتوب بعد الكشف والأشعة")))
       + f"<p>مش كل حالة ينفع لها النوعين. {a('clear-aligners-vs-braces', 'الفرق بالتفصيل')}.</p>",
  faq=[]),
 "dental-prices": dict(
  lead="كشف الأسنان مع الأشعة في عيادة إنهانسد في 6 أكتوبر بـ 500 جنيه، وتنظيف الجير من 700 إلى 1,000 جنيه، والحشو من 1,500 جنيه، وحشو العصب من 3,000 جنيه. القائمة كاملة تحت، وسعر حالتك بتاخده مكتوب قبل أي علاج.",
  anchor="<h2>ليه السعر بيختلف من مريض للتاني؟</h2>",
  body="<h2 id=\"examples\">لو محتاج أكتر من خطوة، الحساب بيطلع كام؟</h2><p>أمثلة من نفس الأسعار، من غير الكشف:</p>"
       + table(("الحالة", "التكلفة التقريبية"), (("حشو عصب وتاج زيركون كوري", "من 6,400 جنيه (3,000 + 3,400)"), ("حشو عصب وتاج زيركون ألماني", "من 8,400 جنيه (3,000 + 5,400)"),
                ("زرعة واحدة وتاجها", "من 12,500 جنيه (6,000 + 6,500)"), ("تنظيف جير وتبييض في العيادة", "من 3,700 جنيه (700 + 3,000)"), ("6 فينير كومبوزيت", "من 15,000 جنيه (6 × 2,500)"), ("6 فينير إيماكس", "30,000 جنيه (6 × 5,000)")))
       + "<p>دي أمثلة للحساب بس. لو سنتك محتاجة خطوة زيادة، زي بناء قبل التاج، هتلاقيها مكتوبة بسعرها في خطتك قبل ما توافق.</p>",
  faq=[]),
 "dentist-6th-of-october": dict(
  lead="عيادة إنهانسد لطب الأسنان في ويست جيت بيزنس هب، الحي الأول، 6 أكتوبر (الدور الثاني، عيادة 317). بتعرف اسم الطبيب اللي هيعالجك وسعر علاجك قبل ما تبدأ. الكشف مع الأشعة 500 جنيه، ومفتوحين من السبت للخميس من 2 لـ 10 مساءً.",
  faq=[("كشف الأسنان بكام في 6 أكتوبر؟", "الكشف مع الأشعة في عيادة إنهانسد بـ 500 جنيه، وبعده بتاخد خطة مكتوبة بالخطوات والتكلفة."),
       ("العيادة مفتوحة يوم الجمعة؟", "لأ، الجمعة إجازة. مفتوحين من السبت للخميس من 2 لـ 10 مساءً. ابعت على واتساب 010 33522085 ونحجزلك أقرب ميعاد.")]),
 "dentist-sheikh-zayed": dict(
  lead="إحنا مش في الشيخ زايد نفسها: عيادة إنهانسد في ويست جيت بيزنس هب، الدور الثاني، عيادة 317، الحي الأول، 6 أكتوبر، جنب زايد. ومرضى كتير بييجوا لنا من الشيخ زايد. الكشف مع الأشعة 500 جنيه، ومفتوحين من السبت للخميس من 2 لـ 10 مساءً.",
  fix=("وخارج المواعيد يرتّب الطبيب فتح العيادة لك.", "وبعد المواعيد ويوم الجمعة العيادة مغلقة."),
  faq=[("فيه دكتور أسنان أطفال قريب من الشيخ زايد؟", "أيوه، د. فاطمة هشام، طبيبة أسنان أطفال في إنهانسد. العيادة في 6 أكتوبر، على مسافة قصيرة بالعربية من الشيخ زايد. الكشف 500 جنيه، شامل الأشعة لو طفلك محتاجها."),
       ("فيه دكتور تقويم أسنان قريب من الشيخ زايد؟", "أيوه، التقويم في إنهانسد مع أخصائيين، د. رامي محمد ود. عاصم شرباش. التقويم الثابت من 20,000 إلى 35,000 جنيه حسب الحالة، بمقدم 30% والباقي على مدة العلاج من غير فوائد. العيادة في 6 أكتوبر، على مسافة قصيرة بالعربية من الشيخ زايد.")]),
 "en/orthodontics": dict(
  lead="Looking for an orthodontist in 6th of October? At Enhanced Dental Clinic, braces for children and adults are planned by two orthodontists, Dr. Ramy Mohamed and Dr. Assem Sharabash. Fixed braces cost EGP 20,000 to 35,000 depending on the case, with 30% in advance and the rest over the treatment, interest-free.",
  anchor="<h2>Who it suits</h2>", keep_lead=True,
  body="<h2 id=\"child-signs\">When does a child need an orthodontic check?</h2><ul><li>Teeth are crowded, or coming through out of place.</li><li>The front teeth stick out, or the lower teeth close in front of the upper ones.</li><li>Baby teeth were lost very early, or are late to fall out.</li><li>Your child still sucks a thumb once the adult teeth start to appear.</li><li>Biting or chewing is difficult, or your child often bites their cheek.</li></ul><p>These signs mean a check-up, not necessarily braces. The orthodontist may advise waiting and watching.</p>"
       "<h2 id=\"fixed-or-clear\">Fixed braces or clear aligners?</h2>"
       + table(("", "Fixed braces", a("clear-aligners", "Clear aligners")), (("Look", "Visible brackets and wire", "Clear trays that are hard to notice"), ("Eating and brushing", "Needs extra care around the appliance", "Removed for meals and brushing"),
                ("Commitment", "Fixed in place all the time", "Must be worn for most of the day"), ("Price", "EGP 20,000 to 35,000", "In writing after the check-up and X-ray")))
       + f"<p>Not every case suits both. {a('clear-aligners-vs-braces', 'See the full comparison')}.</p>",
  faq=[]),
 "en/dental-prices": dict(
  lead="At Enhanced Dental Clinic in 6th of October, a check-up with X-ray is EGP 500, scaling and polishing EGP 700 to 1,000, fillings from EGP 1,500 and root canal treatment from EGP 3,000. The full list is below, and you get the price for your case in writing before any treatment.",
  anchor=None,
  body="<h2 id=\"examples\">What if you need more than one step?</h2><p>Examples from the same prices, not including the check-up:</p>"
       + table(("Case", "Approximate cost"), (("Root canal and a Korean zirconia crown", "From EGP 6,400 (3,000 + 3,400)"), ("Root canal and a German zirconia crown", "From EGP 8,400 (3,000 + 5,400)"),
                ("One implant and its crown", "From EGP 12,500 (6,000 + 6,500)"), ("Scaling and in-clinic whitening", "From EGP 3,700 (700 + 3,000)"), ("6 composite veneers", "From EGP 15,000 (6 × 2,500)"), ("6 E.max veneers", "EGP 30,000 (6 × 5,000)")))
       + "<p>These only show how the total adds up. If your tooth needs an extra step, such as a build-up before the crown, it is written in your plan with its price before you agree.</p>",
  faq=[]),
 "en/dentist-6th-of-october": dict(
  lead="Enhanced Dental Clinic is at Westgate Business Hub, 1st District, 6th of October (2nd floor, Clinic 317). You know which dentist will treat you, and the price, before you start. A check-up with X-ray is EGP 500, and we are open Saturday to Thursday, 2 PM to 10 PM.",
  faq=[("How much is a dental check-up in 6th of October?", "A check-up with X-ray at Enhanced Dental Clinic is EGP 500. After it you get a written plan with the steps and the cost."),
       ("Are you open on Friday?", "No, we are closed on Friday. We are open Saturday to Thursday, 2 PM to 10 PM. Send a WhatsApp to 010 33522085 and we'll book you the next available time.")]),
 "en/dentist-sheikh-zayed": dict(
  lead="We&#x27;re not in Sheikh Zayed itself: Enhanced Dental Clinic is at Westgate Business Hub, 2nd floor, Clinic 317, 1st District, 6th of October, next to Zayed. Many of our patients come from Sheikh Zayed. A check-up with X-ray is EGP 500, and we are open Saturday to Thursday, 2 PM to 10 PM.",
  faq=[("Is there a children's dentist near Sheikh Zayed?", "Yes. Dr. Fatma Hesham is the pediatric dentist at Enhanced. The clinic is in 6th of October, a short drive from Sheikh Zayed. A check-up is EGP 500, including an X-ray if your child needs one."),
       ("Is there an orthodontist near Sheikh Zayed?", "Yes. Braces at Enhanced are with two orthodontists, Dr. Ramy Mohamed and Dr. Assem Sharabash. Fixed braces cost EGP 20,000 to 35,000 depending on the case, with 30% in advance and the rest over the treatment, interest-free. The clinic is in 6th of October, a short drive from Sheikh Zayed.")]),
}

# Links from related pages: target -> (link text by language, pages)
LINKS = {
 "orthodontics": ({"": "دكتور تقويم أسنان في 6 أكتوبر", "en/": "Orthodontist in 6th of October"}, ("dentist-near-al-hosary-6th-of-october", "dentist-near-mall-of-arabia-6th-of-october", "how-to-choose-a-dentist-6th-of-october", "general-dentistry", "veneers")),
 "scaling-cost": ({"": "سعر تنظيف الجير في 6 أكتوبر", "en/": "Scaling and polishing price in 6th of October"}, ("bleeding-gums", "gum-treatment", "how-often-scaling", "does-scaling-damage-enamel", "general-dentistry")),
 "cosmetic-fillings": ({"": "حشو الأسنان التجميلي في 6 أكتوبر", "en/": "Tooth-coloured fillings in 6th of October"}, ("broken-tooth", "tooth-sensitivity", "toothache-at-night", "tooth-nerve-inflammation", "signs-you-need-a-filling")),
 "dental-prices": ({"": "أسعار علاج الأسنان: القائمة كاملة", "en/": "Dental prices: the full list"}, ("general-dentistry", "how-to-choose-a-dentist-6th-of-october", "dentist-near-al-hosary-6th-of-october", "dentist-near-mall-of-arabia-6th-of-october", "broken-tooth")),
}
NEXT = {"": "<h2>اقرأ أيضًا</h2><ul>", "en/": "<h2>Read next</h2><ul>"}

for page, e in PAGES.items():
    path = root / f"{page}.html"; s = path.read_text(encoding="utf-8")
    if MARK in s: continue
    m = re.search(r'(?<=</h1>)<p class="lead">(.*?)</p>', s, re.S); must(m, f"{page}: lead not found")
    s = s.replace(m[0], f'<p class="lead">{e["lead"]}</p>{MARK}', 1)
    if "fix" in e:
        must(s.count(e["fix"][0]) == 1, f"{page}: after-hours line not found"); s = s.replace(*e["fix"])
    if "body" in e:
        anchor = e["anchor"]
        if anchor is None:  # the first section after the price list
            t = s.index("</table>"); anchor = re.search(r"<h2>[^<]*</h2>", s[t:]); must(anchor, f"{page}: section after the price list not found"); anchor = anchor[0]
        must(s.count(anchor) == 1, f"{page}: {anchor} not found")
        s = s.replace(anchor, (f"<p>{m[1]}</p>" if e.get("keep_lead") else "") + e["body"] + anchor)
        if ".price-table{" not in s: s = s.replace("</head>", TABLE_CSS + "</head>", 1)
    if e["faq"]: s = add_faq(s, e["faq"], page)
    path.write_text(s, encoding="utf-8")

for pre, nxt in NEXT.items():
    for target, (text, pages) in LINKS.items():
        for page in pages:
            path = root / f"{pre}{page}.html"; t = path.read_text(encoding="utf-8"); must(t.count(nxt) == 1, f"{pre}{page}: related list not found")
            i = t.index(nxt); related = t[i:t.index("</ul>", i)]
            if f'href="{target}.html"' not in related: path.write_text(t.replace(nxt, f'{nxt}<li><a href="{target}.html">{text[pre]}</a></li>'), encoding="utf-8")

print("local-searches: 4 pages strengthened in both languages, related guides linked")

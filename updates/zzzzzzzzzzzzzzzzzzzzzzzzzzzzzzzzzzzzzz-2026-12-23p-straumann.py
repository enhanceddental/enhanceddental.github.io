"""23 Dec 2026: the clinic also places Straumann implants, EGP 25,000 per implant (Dr. Ahmed). Add it everywhere the
implant systems and prices are listed, plus a Straumann section and FAQs. Totals use the published 6,500 crown.
"Best in the world" is answered with evidence (Buser et al. 2012, 511 Straumann SLA implants, 98.8% at 10 years),
not claimed. AR + EN. Idempotent (a page that already names Straumann is skipped); stops on a missing anchor."""
import sys, json, re, pathlib

root = pathlib.Path(sys.argv[1])
GOLD = 'style="color:var(--gold)"'
STUDY = "https://boris.unibe.ch/11237"
NEWS = "https://www.dentistryiq.com/dentistry/implantology/article/16362134/large-clinical-study-of-dental-implants-yields-impressive-10-year-outcomes"
done = 0


def edit(path, pairs, faqs=(), before=None, block=""):
    global done
    p = root / path; s = p.read_text(encoding="utf-8")
    if "Straumann" in s: return
    for old, new in pairs:
        if old not in s: raise SystemExit(f"{path}: not found: {old[:90]!r}")
        s = s.replace(old, new)
    if block:
        if s.count(before) != 1: raise SystemExit(f"{path}: heading {before!r} x{s.count(before)}")
        s = s.replace(before, block + before)
    for q, a in reversed(faqs):
        i = s.find('<div class="faq">'); k = s.find('"mainEntity": [')
        if min(i, k) < 0: raise SystemExit(f"{path}: FAQ not found")
        item = json.dumps({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}, ensure_ascii=False)
        for pos, add in sorted([(i + 17, f"<details><summary>{q}</summary><p>{a}</p></details>"), (k + 15, item + ", ")], reverse=True):
            s = s[:pos] + add + s[pos:]
    if "Straumann" not in s: raise SystemExit(f"{path}: Straumann not added")
    s = re.sub(r'<time datetime="[\d-]+">آخر تحديث: [^<]*</time>', '<time datetime="2026-12-23">آخر تحديث: 23 ديسمبر 2026</time>', s)
    s = re.sub(r'<time datetime="[\d-]+">Last updated: [^<]*</time>', '<time datetime="2026-12-23">Last updated: 23 December 2026</time>', s)
    s = re.sub(r'"dateModified": "[\d-]+"', '"dateModified": "2026-12-23"', s)
    p.write_text(s, encoding="utf-8"); done += 1


# titles of the cost page, wherever they are linked
for p in [*root.glob("*.html"), *root.glob("en/*.html"), root / "llms.txt"]:
    s = o = p.read_text(encoding="utf-8")
    s = s.replace("3 فئات بأسعار واضحة", "4 فئات بأسعار واضحة").replace("3 Options, Clear Prices", "4 Options, Clear Prices")
    if s != o: p.write_text(s, encoding="utf-8")

BEST_AR = ("هل زرعات ستراومان (Straumann) الأفضل في العالم؟",
    "ستراومان من أشهر أنظمة زراعة الأسنان في العالم ومن أكترها توثيقًا بالأبحاث. الشركة سويسرية مقرها بازل، ومنتجاتها موجودة في أكتر من 100 دولة. في دراسة من جامعة برن على 511 زرعة ستراومان، 98.8% منها كانت لسه موجودة بعد 10 سنين. علشان كده كتير بيعتبروها من أفضل الاختيارات. بس مفيش نوع واحد هو الأفضل لكل حالة: العظم والتركيب الصحيح ونضافتك بيفرقوا جدًا، والدكتور بيرشّحلك المناسب بعد الكشف والأشعة.")
BEST_EN = ("Are Straumann implants the best in the world?",
    "Straumann is one of the best-known and most researched dental implant systems in the world. The company is Swiss, based in Basel, and its products are available in more than 100 countries. In a University of Bern study of 511 Straumann implants, 98.8% were still in place after 10 years. That is why many consider it among the best choices. No single brand is best for every case, though: your bone, correct placement and good cleaning matter a great deal, and the dentist recommends what suits you after the examination and X-ray.")
PRICE_AR = ("زرعة ستراومان بكام في مصر؟",
    "في إنهانسد، 6 أكتوبر، زرعة ستراومان السويسرية بـ 25,000 جنيه للزرعة الواحدة. ومع تاج الزيركون الألماني (6,500 جنيه) الإجمالي 31,500 جنيه للسن الواحدة. ترقيع العظم لو محتاجه بيتحسب لوحده، والسعر النهائي بتاخده مكتوب بعد الكشف والأشعة.")
PRICE_EN = ("How much is a Straumann implant in Egypt?",
    "At Enhanced in 6th of October, a Swiss Straumann implant is EGP 25,000. With a German zirconia crown (EGP 6,500) the total is EGP 31,500 for one tooth. A bone graft, if you need one, is priced separately, and you get the final price in writing after the examination and X-ray.")

# --- cost pages
edit("dental-implant-cost.html", [
    ("سعر زراعة الأسنان في مصر بيختلف حسب نوع الزرعة. في إنهانسد، 6 أكتوبر:", "سعر زراعة الأسنان في مصر حسب نوع الزرعة. إنهانسد، 6 أكتوبر:"),
    ("السويسرية 13,000 جنيه، وتاج الزيركون 6,500.", "السويسرية 13,000، وستراومان 25,000 جنيه، وتاج الزيركون 6,500."),
    ("والسويسرية 13,000 جنيه، وتاج زيركون", "والسويسرية ROOTT 13,000، والسويسرية Straumann 25,000 جنيه، وتاج زيركون"),
    ("بـ 3 فئات مختلفة", "بـ 4 فئات مختلفة"),
    ("و13,000 (سويسري)", "و13,000 (سويسري، ROOTT)، و25,000 (سويسري، Straumann)"),
    ("عندنا 3 أنظمة:", "عندنا 4 أنظمة:"),
    ("وROOTT من شركة TRATE AG السويسرية بـ 13,000 جنيه.", "وROOTT من شركة TRATE AG السويسرية بـ 13,000 جنيه، وStraumann (ستراومان) السويسرية بـ 25,000 جنيه."),
    ("13,000 سويسري)", "13,000 سويسري ROOTT، 25,000 سويسري Straumann)"),
    ("<tr><td>الزرعة السويسرية (ROOTT)</td><td><strong>13,000 جنيه</strong></td></tr>",
     "<tr><td>الزرعة السويسرية (ROOTT)</td><td><strong>13,000 جنيه</strong></td></tr>\n<tr><td>الزرعة السويسرية (Straumann ستراومان)</td><td><strong>25,000 جنيه</strong></td></tr>"),
    ("<tr><td>سويسرية</td><td>13,000</td><td>6,500</td><td><strong>19,500 جنيه</strong></td></tr>",
     "<tr><td>سويسرية (ROOTT)</td><td>13,000</td><td>6,500</td><td><strong>19,500 جنيه</strong></td></tr>\n<tr><td>سويسرية (Straumann)</td><td>25,000</td><td>6,500</td><td><strong>31,500 جنيه</strong></td></tr>"),
], [PRICE_AR, BEST_AR], "<h2>إيه اللي ممكن يغيّر التكلفة؟</h2>",
    '<h2 id="straumann">زرعة ستراومان السويسرية (Straumann)</h2>'
    "<p>ستراومان هي الفئة الأعلى عندنا، بـ 25,000 جنيه للزرعة. نظام سويسري معروف عالميًا وعليه أبحاث طويلة المدى: في "
    f'<a href="{STUDY}" target="_blank" rel="noopener" {GOLD}>دراسة من جامعة برن</a> على 511 <a href="{NEWS}" target="_blank" rel="noopener" {GOLD}>زرعة ستراومان</a>، 98.8% منها كانت لسه موجودة بعد 10 سنين. '
    "النتيجة بتختلف من حالة للتانية، ومفيش زرعة مضمونة مدى الحياة.</p>")
edit("en/dental-implant-cost.html", [
    ("Egyptian EGP 6,000, Korean EGP 11,000, Swiss EGP 13,000, zirconia crown EGP 6,500. Final price after your exam.",
     "Egyptian EGP 6,000, Korean 11,000, Swiss ROOTT 13,000, Swiss Straumann 25,000. Zirconia crown EGP 6,500."),
    ("Swiss EGP 13,000, German zirconia", "Swiss ROOTT EGP 13,000, Swiss Straumann EGP 25,000, German zirconia"),
    ("in 3 categories", "in 4 categories"),
    ("11,000 (Korean) or 13,000 (Swiss)", "11,000 (Korean), 13,000 (Swiss, ROOTT) or 25,000 (Swiss, Straumann)"),
    ("We offer three systems:", "We offer four systems:"),
    ("at EGP 11,000; and ROOTT, from the Swiss company TRATE AG, at EGP 13,000.", "at EGP 11,000; ROOTT, from the Swiss company TRATE AG, at EGP 13,000; and Straumann, from Switzerland, at EGP 25,000."),
    ("13,000 Swiss)", "13,000 Swiss ROOTT, 25,000 Swiss Straumann)"),
    ("<tr><td>Swiss implant (ROOTT)</td><td><strong>EGP 13,000</strong></td></tr>",
     "<tr><td>Swiss implant (ROOTT)</td><td><strong>EGP 13,000</strong></td></tr>\n<tr><td>Swiss implant (Straumann)</td><td><strong>EGP 25,000</strong></td></tr>"),
    ("<tr><td>Swiss</td><td>13,000</td><td>6,500</td><td><strong>EGP 19,500</strong></td></tr>",
     "<tr><td>Swiss (ROOTT)</td><td>13,000</td><td>6,500</td><td><strong>EGP 19,500</strong></td></tr>\n<tr><td>Swiss (Straumann)</td><td>25,000</td><td>6,500</td><td><strong>EGP 31,500</strong></td></tr>"),
], [PRICE_EN, BEST_EN], "<h2>What can change the cost?</h2>",
    '<h2 id="straumann">Swiss Straumann implants</h2>'
    "<p>Straumann is our premium option, at EGP 25,000 per implant. It is a Swiss system known worldwide, with long-term research behind it: in a "
    f'<a href="{STUDY}" target="_blank" rel="noopener" {GOLD}>University of Bern study</a> of 511 <a href="{NEWS}" target="_blank" rel="noopener" {GOLD}>Straumann implants</a>, 98.8% were still in place after 10 years. '
    "Results differ from case to case, and no implant is guaranteed for life.</p>")

# --- main implant pages
edit("dental-implants.html", [
    ("بيشتغل بتلات أنظمة: DUAL المصري، Neobiotech IS-III الكوري، وROOTT السويسري.", "بيشتغل بأربع أنظمة: DUAL المصري، Neobiotech IS-III الكوري، ROOTT السويسري، وStraumann (ستراومان) السويسري."),
    ("و19,500 بالزرعة السويسرية ROOTT.", "و19,500 بالزرعة السويسرية ROOTT، و31,500 بالزرعة السويسرية Straumann."),
    ("6,000 أو 11,000 أو 13,000 جنيه", "6,000 أو 11,000 أو 13,000 أو 25,000 جنيه"),
    ('"maxPrice": 13000', '"maxPrice": 25000'),
    ("و13,000 (سويسري، ROOTT)", "و13,000 (سويسري، ROOTT)، و25,000 (سويسري، Straumann)"),
], [BEST_AR])
edit("en/dental-implants.html", [
    ("Three systems are available: DUAL (Egyptian), Neobiotech IS-III (Korean) and ROOTT (Swiss).", "Four systems are available: DUAL (Egyptian), Neobiotech IS-III (Korean), ROOTT (Swiss) and Straumann (Swiss)."),
    ("EGP 17,500 with the Korean Neobiotech IS-III or EGP 19,500 with the Swiss ROOTT.", "EGP 17,500 with the Korean Neobiotech IS-III, EGP 19,500 with the Swiss ROOTT or EGP 31,500 with the Swiss Straumann."),
    ("EGP 6,000, 11,000 or 13,000", "EGP 6,000, 11,000, 13,000 or 25,000"),
    ('"maxPrice": 13000', '"maxPrice": 25000'),
    ("13,000 (Swiss, ROOTT)", "13,000 (Swiss, ROOTT), 25,000 (Swiss, Straumann)"),
], [BEST_EN])

# --- implant dentist, international patients
LI_AR = "<li>ROOTT السويسري: 13,000 جنيه للزرعة، أو 19,500 مع التاج.</li>"
LI_EN = "<li>ROOTT (Swiss): EGP 13,000 for the implant, or 19,500 with the crown.</li>"
ADD_AR = LI_AR + "<li>Straumann (ستراومان) السويسري: 25,000 جنيه للزرعة، أو 31,500 مع التاج.</li>"
ADD_EN = LI_EN + "<li>Straumann (Swiss): EGP 25,000 for the implant, or 31,500 with the crown.</li>"
edit("implant-dentist-6th-of-october.html", [(LI_AR, ADD_AR), ("ثلاثة أنظمة زراعة بأسعار معلنة", "أربعة أنظمة زراعة بأسعار معلنة")])
edit("en/implant-dentist-6th-of-october.html", [(LI_EN, ADD_EN), ("Three implant systems", "Four implant systems")])
edit("dental-implants-egypt-international-patients.html", [(LI_AR, ADD_AR),
    ("أو 19,500 بالسويسري ROOTT، مع تاج", "أو 19,500 بالسويسري ROOTT، أو 31,500 بالسويسري Straumann، مع تاج"),
    ("من 12,500 إلى 19,500 جنيه", "من 12,500 إلى 31,500 جنيه")])
edit("en/dental-implants-egypt-international-patients.html", [(LI_EN, ADD_EN),
    ("EGP 17,500 with the Korean Neobiotech IS-III or EGP 19,500 with the Swiss ROOTT, including", "EGP 17,500 with the Korean Neobiotech IS-III, EGP 19,500 with the Swiss ROOTT or EGP 31,500 with the Swiss Straumann, including"),
    ("EGP 12,500 to 19,500", "EGP 12,500 to 31,500")])

# --- price lists
TD = '<td style="padding:10px 12px;border-bottom:1px solid var(--line)">'
A = '<a href="dental-implant-cost.html" style="color:var(--gold)">'
r = f"<tr>{TD}{A}زراعة الأسنان</a> (سويسرية، ROOTT)</td>{TD}13,000 جنيه</td>{TD}الزرعة فقط، والتركيبة بسعر منفصل</td></tr>"
edit("dental-prices.html", [(r, r + r.replace("ROOTT", "Straumann ستراومان").replace("13,000", "25,000"))])
r = f"<tr>{TD}{A}Dental implant</a> (Swiss, ROOTT)</td>{TD}EGP 13,000</td>{TD}Implant only; crown priced separately</td></tr>"
edit("en/dental-prices.html", [(r, r + r.replace("ROOTT", "Straumann").replace("13,000", "25,000"))])

# --- comparison pages
edit("korean-vs-swiss-implants.html", [
    ("6,000 و11,000 و13,000 جنيه", "6,000 و11,000 و13,000 و25,000 جنيه"),
    ("الخيارات الثلاثة لدينا", "الخيارات الأربعة لدينا"),
    ("13,000 جنيه. الفئة الأعلى سعرًا لدينا، من شركة TRATE AG السويسرية.</li>",
     "13,000 جنيه. من شركة TRATE AG السويسرية.</li><li><strong>زرعة سويسرية (Straumann ستراومان):</strong> 25,000 جنيه. الفئة الأعلى لدينا، من شركة ستراومان السويسرية، ومن أكثر الأنظمة توثيقًا بالأبحاث طويلة المدى.</li>"),
    ("الأسعار حسب نوفمبر 2026", "الأسعار حسب ديسمبر 2026"),
    ("الأنواع التلاتة ممكن تنجح", "كل الأنواع دي ممكن تنجح"),
], [("ليه زرعة ستراومان أغلى؟",
     "الفرق في السعر بيرجع للشركة وتاريخها الطويل في الأبحاث، وتقنية السطح، وانتشار قطعها حوالين العالم. ده مش معناه إن الأنواع التانية مش كويسة: في الحالة المناسبة كلها ممكن تنجح. زرعة ستراومان بـ 25,000 جنيه، والتاج بسعر منفصل.")])
edit("en/korean-vs-swiss-implants.html", [
    ("and our prices in 6th of October: EGP 6,000, 11,000 and 13,000.", "and our prices in 6th of October: EGP 6,000 to 25,000."),
    ("EGP 6,000, 11,000 and 13,000", "EGP 6,000, 11,000, 13,000 and 25,000"),
    ("Our three options", "Our four options"),
    ("EGP 13,000. Our highest-priced option, from the Swiss company TRATE AG.</li>",
     "EGP 13,000. From the Swiss company TRATE AG.</li><li><strong>Swiss implant (Straumann):</strong> EGP 25,000. Our premium option, from the Swiss company Straumann, and one of the systems with the most long-term research.</li>"),
    ("Prices as of November 2026", "Prices as of December 2026"),
    ("All three can work well", "All of them can work well"),
], [("Why does a Straumann implant cost more?",
     "The price reflects the manufacturer and its long research history, the surface technology, and parts that are available around the world. It does not mean the other systems are poor: in the right case, all of them can work well. A Straumann implant is EGP 25,000, and the crown is priced separately.")])

# --- short price mentions elsewhere
edit("dental-treatment-egypt-gulf-faq.html", [
    ("و19,500 جنيه مع الزرعة السويسرية.", "و19,500 جنيه مع الزرعة السويسرية ROOTT، و31,500 جنيه مع الزرعة السويسرية Straumann."),
    ("ثلاثة أنظمة: DUAL المصري وNeobiotech IS-III الكوري وROOTT السويسري.", "أربعة أنظمة: DUAL المصري وNeobiotech IS-III الكوري وROOTT السويسري وStraumann (ستراومان) السويسري."),
    ("12,500 أو 17,500 أو 19,500 جنيه", "12,500 أو 17,500 أو 19,500 أو 31,500 جنيه")])
edit("en/dental-treatment-egypt-gulf-faq.html", [
    ("EGP 17,500 with a Korean implant or EGP 19,500 with a Swiss implant.", "EGP 17,500 with a Korean implant, EGP 19,500 with a Swiss ROOTT implant or EGP 31,500 with a Swiss Straumann implant."),
    ("three systems: DUAL (Egyptian), Neobiotech IS-III (Korean) and ROOTT (Swiss).", "four systems: DUAL (Egyptian), Neobiotech IS-III (Korean), ROOTT (Swiss) and Straumann (Swiss)."),
    ("EGP 12,500, 17,500 or 19,500", "EGP 12,500, 17,500, 19,500 or 31,500")])
for f in ("index.html", "implant-vs-bridge-vs-denture.html"):
    edit(f, [("و13,000 (سويسري)", "و13,000 (سويسري ROOTT)، و25,000 (سويسري Straumann)")])
for f in ("en/index.html", "en/implant-vs-bridge-vs-denture.html"):
    edit(f, [("11,000 (Korean) and 13,000 (Swiss)", "11,000 (Korean), 13,000 (Swiss ROOTT) and 25,000 (Swiss Straumann)")])
edit("en/english-speaking-dentist-6th-of-october.html", [("11,000 (Korean) or 13,000 (Swiss)", "11,000 (Korean), 13,000 (Swiss ROOTT) or 25,000 (Swiss Straumann)")])
edit("how-to-choose-a-dentist-6th-of-october.html", [("أو 13,000 سويسري", "أو 13,000 سويسري ROOTT أو 25,000 سويسري Straumann")])
edit("en/how-to-choose-a-dentist-6th-of-october.html", [("11,000 Korean or 13,000 Swiss", "11,000 Korean, 13,000 Swiss ROOTT or 25,000 Swiss Straumann")])
edit("llms.txt", [("Swiss EGP 13,000; German", "Swiss ROOTT EGP 13,000, Swiss Straumann EGP 25,000; German"),
    ("6,500 (Nov 2026, subject to change)", "6,500 (Dec 2026, subject to change)"),
    ("13,000 Swiss (ROOTT by TRATE AG)", "13,000 Swiss (ROOTT by TRATE AG), 25,000 Swiss (Straumann)"),
    ("EGP 6,000, 11,000 and 13,000", "EGP 6,000, 11,000, 13,000 and 25,000")])

print(f"Straumann: {done} files changed")

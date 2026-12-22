"""23 Dec 2026: implant system names (supplied by the owner: DUAL, Neobiotech IS-III, ROOTT),
a direct price answer on the implants page, a brand FAQ on the implant cost page, and contextual
links to the implant cost, veneers cost, root canal cost and endodontist pages (AR + EN).
Published prices only. Also removes "long-established manufacturers" from the Swiss line, which
does not describe ROOTT (founded 2011). Idempotent; stops the build if an anchor is missing."""
import sys, pathlib, re

root = pathlib.Path(sys.argv[1])
changed = set()


def load(path):
    return (root / path).read_text(encoding="utf-8")


def save(path, s):
    (root / path).write_text(s, encoding="utf-8"); changed.add(path)


def swap(path, old, new, count=1):
    s = load(path)
    if new in s: return
    if s.count(old) != count: raise SystemExit(f"{path}: expected {count} of {old[:60]!r}, found {s.count(old)}")
    save(path, s.replace(old, new))


def faq_after(path, last_q, q, txt):
    s = load(path)
    if "<summary>" + q + "</summary>" in s: return
    i = s.find("<details><summary>" + last_q + "</summary>")
    k = s.find('{"@type": "Question", "name": "' + last_q + '"')
    if i < 0 or k < 0: raise SystemExit(f"{path}: FAQ anchor not found")
    e = s.find("}}", k) + 2
    j = s.find("</details>", i) + len("</details>")
    edits = [(j, "<details><summary>" + q + "</summary><p>" + txt + "</p></details>"),
             (e, ', {"@type": "Question", "name": "' + q + '", "acceptedAnswer": {"@type": "Answer", "text": "' + txt + '"}}')]
    for pos, add in sorted(edits, reverse=True): s = s[:pos] + add + s[pos:]
    save(path, s)


def link(path, href, label):
    s = load(path)
    p = f'<p><a href="{href}" style="color:var(--gold)">{label}</a></p>'
    if p in s: return
    anchor = '<p class="muted" style="margin-top:28px"><time datetime='
    if s.count(anchor) != 1: raise SystemExit(f"{path}: link anchor not found")
    save(path, s.replace(anchor, p + anchor))


def dated(path, visible):
    s = load(path)
    n = re.sub(r'<time datetime="[^"]*">[^<]*</time>', f'<time datetime="2026-12-23">{visible}</time>', s, count=1)
    n = re.sub(r'"dateModified": "[^"]*"', '"dateModified": "2026-12-23"', n)
    if n != s: save(path, n)


# 1. Implants page: at-a-glance names and a direct cost answer (visible + schema)
swap("dental-implants.html", "<dd>الزرعة من 6,000 جنيه (مصري)، و11,000 (كوري)، و13,000 (سويسري)،",
     "<dd>الزرعة من 6,000 جنيه (مصري، DUAL)، و11,000 (كوري، Neobiotech IS-III)، و13,000 (سويسري، ROOTT)،")
swap("en/dental-implants.html", "<dd>Implant from EGP 6,000 (Egyptian), 11,000 (Korean), 13,000 (Swiss),",
     "<dd>Implant from EGP 6,000 (Egyptian, DUAL), 11,000 (Korean, Neobiotech IS-III), 13,000 (Swiss, ROOTT),")
swap("dental-implants.html",
     "سعر الزرعة بيعتمد على نوعها وحالة العظم ولو محتاج إجراء إضافي. بعد الكشف والأشعة بتاخد خطة مكتوبة فيها الخطوات والمدة والتكلفة قبل ما تقرر.",
     "في إنهانسد السن الواحدة، زرعة وتاج زيركون ألماني، بـ 12,500 جنيه بالزرعة المصرية DUAL، و17,500 بالزرعة الكورية Neobiotech IS-III، و19,500 بالزرعة السويسرية ROOTT. الزرعة لوحدها بـ 6,000 أو 11,000 أو 13,000 جنيه، والتاج بـ 6,500. لو محتاج ترقيع عظم أو إجراء إضافي بيتحسب لوحده، والسعر النهائي بتاخده مكتوب بعد الكشف والأشعة.", 2)
swap("en/dental-implants.html",
     "It depends on the implant system, your bone and whether any extra procedure is needed. After the examination and X-ray you get a written plan with the steps, timeline and cost before you decide.",
     "At Enhanced, one tooth with an implant and a German zirconia crown costs EGP 12,500 with the Egyptian DUAL implant, EGP 17,500 with the Korean Neobiotech IS-III or EGP 19,500 with the Swiss ROOTT. The implant alone is EGP 6,000, 11,000 or 13,000, and the crown is EGP 6,500. A bone graft or any other extra procedure is priced separately, and you get the final price in writing after the examination and X-ray.", 2)

# 2. Implant cost page: names in the price table and a brand FAQ
for old, new in [("الزرعة المصرية", "DUAL"), ("الزرعة الكورية", "Neobiotech IS-III"), ("الزرعة السويسرية", "ROOTT")]:
    swap("dental-implant-cost.html", f"<tr><td>{old}</td>", f"<tr><td>{old} ({new})</td>")
for old, new in [("Egyptian implant", "DUAL"), ("Korean implant", "Neobiotech IS-III"), ("Swiss implant", "ROOTT")]:
    swap("en/dental-implant-cost.html", f"<tr><td>{old}</td>", f"<tr><td>{old} ({new})</td>")
faq_after("dental-implant-cost.html", "السعر شامل التاج؟", "إيه ماركات الزراعة اللي بتستخدموها؟",
          "عندنا 3 أنظمة: DUAL صناعة مصرية بـ 6,000 جنيه، وNeobiotech IS-III من شركة كورية بـ 11,000 جنيه، وROOTT من شركة TRATE AG السويسرية بـ 13,000 جنيه. دي أسعار الزرعة لوحدها من غير التاج. الطبيب بيرشّحلك المناسب لحالتك بعد الكشف والأشعة.")
faq_after("en/dental-implant-cost.html", "Does the price include the crown?", "Which dental implant brands do you use?",
          "We offer three systems: DUAL, made in Egypt, at EGP 6,000; Neobiotech IS-III, from a South Korean company, at EGP 11,000; and ROOTT, from the Swiss company TRATE AG, at EGP 13,000. These prices are for the implant without the crown. Your dentist recommends the one that suits your case after the examination and X-ray.")

# 3. Comparison guide: names, and only claims that fit these systems
G = "korean-vs-swiss-implants.html"
swap(G, "<strong>زرعة مصرية:</strong> 6,000 جنيه.", "<strong>زرعة مصرية (DUAL):</strong> 6,000 جنيه.")
swap(G, "<strong>زرعة كورية:</strong> 11,000 جنيه. خيار متوسط وشائع.", "<strong>زرعة كورية (Neobiotech IS-III):</strong> 11,000 جنيه. خيار متوسط السعر من شركة Neobiotech الكورية.")
swap(G, "<strong>زرعة سويسرية:</strong> 13,000 جنيه. خيار فاخر من شركات عريقة في المجال.", "<strong>زرعة سويسرية (ROOTT):</strong> 13,000 جنيه. الفئة الأعلى سعرًا لدينا، من شركة TRATE AG السويسرية.")
swap(G, "تقف وراء الأنظمة الفاخرة غالبًا سنوات أكثر من الدراسات المنشورة.", "تختلف الأنظمة في عدد الدراسات المنشورة عنها ومدتها.")
swap("en/" + G, "<strong>Egyptian implant:</strong>", "<strong>Egyptian implant (DUAL):</strong>")
swap("en/" + G, "<strong>Korean implant:</strong> EGP 11,000. A widely used mid-range option.", "<strong>Korean implant (Neobiotech IS-III):</strong> EGP 11,000. Our mid-priced option, from the South Korean company Neobiotech.")
swap("en/" + G, "<strong>Swiss implant:</strong> EGP 13,000. A premium option from long-established manufacturers.", "<strong>Swiss implant (ROOTT):</strong> EGP 13,000. Our highest-priced option, from the Swiss company TRATE AG.")
swap("en/" + G, "premium systems usually have more years of published clinical studies behind them.", "systems differ in how many clinical studies have been published on them, and over how many years.")

# 4. Price list and llms.txt
for old, new in [("مصرية", "DUAL"), ("كورية", "Neobiotech IS-III"), ("سويسرية", "ROOTT")]:
    swap("dental-prices.html", f">زراعة الأسنان</a> ({old})</td>", f">زراعة الأسنان</a> ({old}، {new})</td>")
for old, new in [("Egyptian", "DUAL"), ("Korean", "Neobiotech IS-III"), ("Swiss", "ROOTT")]:
    swap("en/dental-prices.html", f">Dental implant</a> ({old})</td>", f">Dental implant</a> ({old}, {new})</td>")
swap("llms.txt", "- Dental implant (implant only): 6,000 Egyptian, 11,000 Korean, 13,000 Swiss",
     "- Dental implant (implant only): 6,000 Egyptian (DUAL), 11,000 Korean (Neobiotech IS-III), 13,000 Swiss (ROOTT by TRATE AG)")

# 5. Contextual links from related pages
T = {"dental-implant-cost.html": ("سعر زراعة الأسنان بالأنواع والتاج", "Dental implant prices by type, with the crown"),
     "veneers-cost.html": ("سعر الفينير في 6 أكتوبر", "Veneers cost in 6th of October"),
     "root-canal-cost.html": ("سعر حشو العصب في 6 أكتوبر", "Root canal cost in 6th of October"),
     "endodontist-6th-of-october.html": ("دكتور حشو عصب في 6 أكتوبر", "Endodontist in 6th of October")}
L = {"dental-implant-cost.html": ["dental-implant-care", "do-dental-implants-hurt", "dental-bridges", "dental-care-for-visitors-to-egypt", "dental-treatment-egypt-gulf-faq"],
     "veneers-cost.html": ["veneers-vs-lumineers", "fixed-vs-removable-hollywood-smile", "dental-care-for-visitors-to-egypt", "dental-treatment-egypt-gulf-faq"],
     "root-canal-cost.html": ["tooth-nerve-inflammation", "toothache-at-night", "broken-tooth"],
     "endodontist-6th-of-october.html": ["does-root-canal-hurt", "tooth-nerve-inflammation", "toothache-at-night"]}
for href, pages in L.items():
    for p in pages:
        link(p + ".html", href, T[href][0]); link("en/" + p + ".html", href, T[href][1])

for p in ["dental-implants.html", "dental-implant-cost.html", G]:
    dated(p, "آخر تحديث: 23 ديسمبر 2026"); dated("en/" + p, "Last updated: 23 December 2026")
print(f"implant brands + links: {len(changed)} files changed")

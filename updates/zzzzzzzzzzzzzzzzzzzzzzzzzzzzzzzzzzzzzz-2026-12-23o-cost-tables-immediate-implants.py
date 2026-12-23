"""23 Dec 2026: implants and root canals. Search Console shows price and "root canal or extraction" searches reaching
these pages with no clear totals on them. Add cost tables from published prices, a save-the-tooth vs replace-it
comparison, and same-day (immediate) implant answers. AR + EN. Idempotent; stops on a missing anchor."""
import sys, json, re, pathlib

root = pathlib.Path(sys.argv[1])
GOLD = 'style="color:var(--gold)"'
TD = 'style="padding:10px 12px;border-bottom:1px solid var(--line)"'
TH = 'style="padding:10px 12px;border-bottom:1px solid var(--line);text-align:start"'
done = 0


def table(head, rows):
    h = "".join(f"<th {TH}>{c}</th>" for c in head)
    b = "".join("<tr>" + "".join(f"<td {TD}>{c}</td>" for c in r) + "</tr>" for r in rows)
    return ('<div style="overflow-x:auto;margin-bottom:20px"><table style="width:100%;border-collapse:collapse">'
            f"<thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>")


def edit(path, before=None, block="", faqs=(), subs=(), source=None):
    """block goes before the heading `before`; faqs go first in the FAQ and its JSON-LD."""
    global done
    p = root / path; s = o = p.read_text(encoding="utf-8")
    for old, new in subs:
        if new in s: continue
        if old not in s: raise SystemExit(f"{path}: not found: {old[:80]!r}")
        s = s.replace(old, new)
    if block and block not in s:
        if s.count(before) != 1: raise SystemExit(f"{path}: heading {before!r} x{s.count(before)}")
        s = s.replace(before, block + before)
    for q, a in reversed(faqs):
        if f"<summary>{q}</summary>" in s: continue
        i = s.find('<div class="faq">'); k = s.find('"mainEntity": [')
        if min(i, k) < 0: raise SystemExit(f"{path}: FAQ not found")
        item = json.dumps({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}, ensure_ascii=False)
        for pos, add in sorted([(i + 17, f"<details><summary>{q}</summary><p>{a}</p></details>"), (k + 15, item + ", ")], reverse=True):
            s = s[:pos] + add + s[pos:]
    if source and source[0] not in s:
        m = re.search(r"<h2>(?:مصادر للقراءة|Sources and further reading)</h2>.*?</ul>", s, re.S)
        if not m: raise SystemExit(f"{path}: sources not found")
        e = m.end() - 5
        s = s[:e] + f'<li><a href="{source[0]}" target="_blank" rel="noopener">{source[1]}</a></li>' + s[e:]
    if s == o: return
    s = re.sub(r'<time datetime="[\d-]+">آخر تحديث: [^<]*</time>', '<time datetime="2026-12-23">آخر تحديث: 23 ديسمبر 2026</time>', s)
    s = re.sub(r'<time datetime="[\d-]+">Last updated: [^<]*</time>', '<time datetime="2026-12-23">Last updated: 23 December 2026</time>', s)
    s = re.sub(r'"dateModified": "[\d-]+"', '"dateModified": "2026-12-23"', s)
    p.write_text(s, encoding="utf-8"); done += 1


# --- root canal price pages: totals with and without a crown
edit("root-canal-cost.html", "<h2>إيه اللي بيفرق في السعر؟</h2>",
     "<h2>سعر حشو العصب مع التاج</h2>" + table(["العلاج", "السعر"], [
         ["حشو العصب", "من 3,000 جنيه"],
         ["حشو العصب + تاج (خامة كورية)", "من 6,400 جنيه"],
         ["حشو العصب + تاج (خامة ألمانية)", "من 8,400 جنيه"]])
     + "<p>الضروس الخلفية غالبًا بتحتاج تاج بعد حشو العصب. الأسعار سارية في ديسمبر 2026، والسعر النهائي بتاخده مكتوب بعد الكشف والأشعة. الكشف شامل الأشعة بـ 500 جنيه.</p>"
     f'<p><a href="root-canal-vs-extraction.html" {GOLD}>حشو العصب ولا الخلع والزراعة؟ قارن التكلفة</a> · <a href="does-root-canal-hurt.html" {GOLD}>حشو العصب بيوجع؟</a></p>',
     subs=[("سعر حشو العصب في 6 أكتوبر 2026: يبدأ من 3,000 جنيه | إنهانسد", "سعر حشو العصب في مصر 2026: من 3,000 جنيه | إنهانسد 6 أكتوبر")])
edit("en/root-canal-cost.html", "<h2>What changes the price?</h2>",
     "<h2>Root canal price with and without a crown</h2>" + table(["Treatment", "Price"], [
         ["Root canal", "From EGP 3,000"],
         ["Root canal + crown (Korean material)", "From EGP 6,400"],
         ["Root canal + crown (German material)", "From EGP 8,400"]])
     + "<p>Back teeth usually need a crown after a root canal. Prices are valid in December 2026, and you get the final price in writing after the examination and X-ray. The check-up, including the X-ray, is EGP 500.</p>"
     f'<p><a href="root-canal-vs-extraction.html" {GOLD}>Root canal or extraction and implant? Compare the cost</a> · <a href="does-root-canal-hurt.html" {GOLD}>Does a root canal hurt?</a></p>')

# --- save the tooth or replace it: the cost of each path
edit("root-canal-vs-extraction.html", "<h2>بنساعدك تقرر إزاي</h2>",
     "<h2>التكلفة: تنقذ السن ولا تعوّضه؟</h2>" + table(["الاختيار", "التكلفة لسن واحدة"], [
         ["حشو العصب", "من 3,000 جنيه"],
         ["حشو العصب + تاج", "من 6,400 جنيه"],
         ["زرعة + تاج زيركون بعد الخلع", "من 12,500 جنيه (غير الخلع)"]])
     + "<p>يعني لو السن ينفع يتنقذ، حشو العصب مع التاج بيبدأ بحوالي نص تكلفة الزرعة مع التاج، ومن غير انتظار شهور الالتئام. ولو السن مينفعش يتنقذ، الزرعة حل كويس، والدكتور بيقولك بصراحة بعد الأشعة لو سنك ينفع يتنقذ ولا لأ. الأسعار سارية في ديسمبر 2026.</p>"
     f'<p><a href="root-canal-cost.html" {GOLD}>تفاصيل سعر حشو العصب</a> · <a href="dental-implant-cost.html" {GOLD}>تفاصيل سعر الزراعة</a></p>',
     faqs=[("حشو العصب مع التاج أرخص ولا الزراعة؟",
            "في إنهانسد حشو العصب مع التاج بيبدأ من 6,400 جنيه، والزرعة مع تاج الزيركون بتبدأ من 12,500 جنيه غير الخلع. بس السعر مش العامل الوحيد: لو الجذر مشروخ أو السن مينفعش يترمم، الخلع والتعويض بيبقى أحسن. القرار بعد الكشف والأشعة.")])
edit("en/root-canal-vs-extraction.html", "<h2>How we help you decide</h2>",
     "<h2>What each path costs</h2>" + table(["Option", "Cost for one tooth"], [
         ["Root canal", "From EGP 3,000"],
         ["Root canal + crown", "From EGP 6,400"],
         ["Implant + zirconia crown after extraction", "From EGP 12,500 (extraction not included)"]])
     + "<p>So when a tooth can be saved, a root canal with a crown starts at about half the cost of an implant with a crown, without months of healing. When it can't be saved, an implant is a good replacement, and the dentist tells you honestly which case is yours. Prices are valid in December 2026.</p>"
     f'<p><a href="root-canal-cost.html" {GOLD}>Root canal price details</a> · <a href="dental-implant-cost.html" {GOLD}>Implant price details</a></p>',
     faqs=[("Is a root canal and crown cheaper than an implant?",
            "At Enhanced, a root canal with a crown starts from EGP 6,400, and an implant with a zirconia crown starts from EGP 12,500, not including the extraction. Price is not the only factor: if the root is cracked or the tooth can't be restored, extraction and replacement is the better choice. The decision is made after the examination and X-ray.")])

# --- same-day (immediate) implants
SRC = ("https://pmc.ncbi.nlm.nih.gov/articles/PMC3448306/", "Immediate implants following tooth extraction: a systematic review")
edit("dental-implants.html", "<h2>زراعة ولا كوبري ولا طقم متحرك؟</h2>",
     '<h2 id="immediate">زراعة الأسنان الفورية: زرعة في نفس يوم الخلع</h2>'
     "<p>في حالات مناسبة، ممكن نخلع السن ونحط الزرعة مكانها في نفس الجلسة. ده بيقلل عدد الجراحات والوقت، بس مش مناسب لكل الناس.</p>"
     "<ul><li>بيعتمد على: عظم كفاية يثبّت الزرعة من أول يوم، وجدار عظم سليم حوالين مكان السن.</li>"
     "<li>لو فيه خراج أو التهاب حوالين الجذر، المكان لازم يتنضف كويس الأول، وأحيانًا الأحسن نستنى لحد ما يلتئم.</li>"
     "<li>ممكن نحتاج ترقيع عظم بسيط حوالين الزرعة.</li>"
     "<li>الزرعة الفورية غير التحميل الفوري: الأولى يعني الزرعة يوم الخلع، والتاني يعني تركيب سن على الزرعة من غير انتظار شهور الالتئام.</li></ul>",
     faqs=[("ينفع أزرع في نفس يوم الخلع؟",
            "أحيانًا أيوه. لو العظم كفاية والزرعة ثبتت كويس، ممكن الخلع والزراعة يبقوا في نفس الجلسة. لو فيه التهاب كبير أو العظم قليل، الأحسن نستنى المكان يلتئم أو نعمل ترقيع الأول. د. محمود عاطف بيحدد ده بعد الكشف والأشعة.")],
     source=SRC)
edit("en/dental-implants.html", "<h2>Implant, bridge or removable denture?</h2>",
     '<h2 id="immediate">Same-day implants: extraction and implant in one visit</h2>'
     "<p>In suitable cases, the tooth can be removed and the implant placed in the same visit. This means fewer surgeries and less waiting, but it does not suit everyone.</p>"
     "<ul><li>It depends on having enough bone to hold the implant firmly from day one, and healthy bone walls around the socket.</li>"
     "<li>If there is an abscess or infection around the root, the area has to be cleaned thoroughly first, and sometimes waiting for it to heal is better.</li>"
     "<li>A small bone graft around the implant may be needed.</li>"
     "<li>An immediate implant is not the same as immediate loading: the first means placing the implant on extraction day, the second means fitting a tooth on the implant without the usual months of healing.</li></ul>",
     faqs=[("Can I have an implant on the same day as the extraction?",
            "Sometimes, yes. If there is enough bone and the implant is firmly held, the extraction and the implant can be done in one visit. If there is significant infection or too little bone, it is better to let the area heal or graft it first. Dr. Mahmoud Atef decides this after the examination and X-ray.")],
     source=SRC)

# --- implant price page: the title now says Egypt, as people search; links to the new answers
edit("dental-implant-cost.html", subs=[
    ("سعر زراعة الأسنان في 6 أكتوبر 2026: من 6,000 جنيه | إنهانسد", "سعر زراعة الأسنان في مصر 2026: من 6,000 جنيه | إنهانسد 6 أكتوبر")],
     before="<h2>إيه اللي ممكن يغيّر التكلفة؟</h2>",
     block=f'<p><a href="dental-implants.html#immediate" {GOLD}>ينفع الزرعة في نفس يوم الخلع؟</a> · <a href="root-canal-vs-extraction.html" {GOLD}>السن ينفع يتنقذ بحشو العصب؟</a></p>')
edit("en/dental-implant-cost.html", "<h2>What can change the cost?</h2>",
     f'<p><a href="dental-implants.html#immediate" {GOLD}>Can the implant go in on extraction day?</a> · <a href="root-canal-vs-extraction.html" {GOLD}>Can the tooth be saved with a root canal?</a></p>')

print(f"cost tables + immediate implants: {done} files changed")

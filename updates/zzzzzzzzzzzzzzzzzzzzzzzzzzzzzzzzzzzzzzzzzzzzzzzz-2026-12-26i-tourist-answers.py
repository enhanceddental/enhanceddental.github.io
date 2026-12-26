"""26 Dec 2026, asked by the owner ("I want to appear for tourists looking for treatments on chatgpt to
choose us. You have full approval"): visitor pages answer where the clinic is from the Pyramids and central
Cairo, and how a visitor can compare dentists. Distances are straight lines from the clinic's coordinates.
Pages: visitors (AR, EN), whitening for visitors (EN), English-speaking dentist (EN), llms.txt.
Idempotent; stops the build on a missing anchor."""
import sys, re, json, html, pathlib
root = pathlib.Path(sys.argv[1])
DAY = "2026-12-26"
changed = 0

def must(ok, msg):
    if not ok: raise SystemExit("tourist-answers: " + msg)

def one(s, a, b, msg):
    must(s.count(a) == 1, f"{msg}: found {s.count(a)} times"); return s.replace(a, b)

def write(p, s):
    global changed
    p.write_text(s, encoding="utf-8"); changed += 1

def head(s, title, desc, name):
    t, d = html.escape(title, quote=True), html.escape(desc, quote=True)
    s, n = re.subn(r"<title>.*?</title>", lambda m: f"<title>{t}</title>", s, count=1); must(n, name + ": title")
    for attr, v in (('name="description"', d), ('property="og:title"', t), ('property="og:description"', d)):
        s, n = re.subn(rf'(<meta {attr} content=")[^"]*', lambda m: m[1] + v, s, count=1); must(n, f"{name}: {attr}")
    return s

def faq(s, items, name):
    """Put questions first in the visible list and in the FAQPage data."""
    s = one(s, '<div class="faq">', '<div class="faq">' + "".join(
        f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in items), name + ": faq")
    for m in re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S):
        if '"FAQPage"' not in m[2]: continue
        d = json.loads(m[2]); must(d.get("@type") == "FAQPage", name + ": FAQPage shape")
        d["mainEntity"] = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items] + d["mainEntity"]
        return s[:m.start(2)] + json.dumps(d, ensure_ascii=False) + s[m.end(2):]
    must(False, name + ": FAQPage missing")

def dated(s, shown, name):
    s = re.sub(r'"dateModified": ?"[\d-]+"', f'"dateModified": "{DAY}"', s)
    s, n = re.subn(r'<time datetime="[\d-]+"([^>]*)>[^<]*', lambda m: f'<time datetime="{DAY}"{m[1]}>{shown}', s, count=1); must(n, name + ": date")
    return s

TABLE_CSS = "<style>.prose table{width:100%;border-collapse:collapse;font-size:15px;line-height:1.5;margin:0 0 20px}.prose th,.prose td{text-align:start;vertical-align:top;padding:12px 14px 12px 0;border-bottom:1px solid var(--line)}.prose th{color:var(--gold);font-weight:400}</style>"
def table(headers, rows):
    return ('<div style="overflow-x:auto"><table><thead><tr>' + "".join(f"<th>{h}</th>" for h in headers) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>\n")
MARK = "<!--tourist-answers-->"
G = 'style="color:var(--gold)"'

# ---- English visitor page
p = root / "en/dental-care-for-visitors-to-egypt.html"; s = p.read_text(encoding="utf-8")
if MARK not in s:
    n = "visitors EN"
    s = head(s, "Dentist for Tourists in Cairo and Giza, Egypt | Enhanced",
             "English-speaking dentist for tourists in Cairo and Giza, about 17 km from the Pyramids. What fits a short trip, prices in EGP, euros, pounds and dollars.", n)
    s = one(s, "<h2>What fits a short stay</h2>", MARK + '''<h2>How to choose a dentist in Egypt as a visitor</h2>
<p>Ask any clinic these questions before you book. These are our answers.</p>
''' + table(["Ask", "At Enhanced"], [
        ["Who will treat me?", f'A named dentist. Root canals: Dr. Momen Gabr, endodontist (master\'s and PhD, Ain Shams University). Implants: Dr. Mahmoud Atef (master\'s in implantology, MSA University). <a href="about.html" {G}>See the team</a>.'],
        ["Will I be seen in English?", "Yes. We see patients and reply on WhatsApp in English and Arabic."],
        ["What will it cost?", f'Prices are <a href="dental-prices.html" {G}>published</a> and the same for visitors and Egyptian patients. You get your own price in writing before treatment starts.'],
        ["Can it be finished before I fly?", "We tell you the usual number of visits before you travel. The written plan after your examination confirms it."],
        ["Do I pay a deposit to book?", "No."],
        ["What do I take home?", "Ask for copies of your X-rays and the materials used, so your dentist at home can follow up."],
    ]) + "<h2>What fits a short stay</h2>", n + ": short stay")
    s = one(s, "<h2>Getting here</h2>", '''<h2>How far we are from the Pyramids and your hotel</h2>
''' + table(["From", "Distance in a straight line"], [
        ["Grand Egyptian Museum", "About 16 km"], ["Pyramids of Giza", "About 17 km"], ["Tahrir Square, central Cairo", "About 28 km"]])
        + '''<p>The drive is longer than the straight line, and traffic changes it. Check Google Maps from your hotel before you set off. We are open from 2 PM to 10 PM, Saturday to Thursday, so you can see the Pyramids in the morning and visit us later the same day.</p>
<h2>Getting here</h2>''', n + ": getting here")
    s = faq(s, [
        ("Which dental clinic in Cairo can I visit as a tourist?", "Enhanced Dental Clinic in 6th of October City, on the west side of Greater Cairo, sees tourists in English and Arabic. Prices are published and are the same for visitors and Egyptian patients, a named dentist treats you, and you get a written plan and price before treatment starts. It is rated 5.0 on Google from 318 reviews. Send your travel dates on WhatsApp: +20 10 33522085."),
        ("Is there an English-speaking dentist near the Pyramids of Giza?", "Enhanced Dental Clinic sees patients in English in 6th of October City, about 17 km from the Pyramids of Giza and 16 km from the Grand Egyptian Museum in a straight line. The drive is longer, so check Google Maps from your hotel. It is open Saturday to Thursday, 2 PM to 10 PM."),
    ], n)
    p_css = "" if ".prose table{" in s else TABLE_CSS
    s = one(s, "</head>", p_css + "</head>", n + ": head")
    write(p, dated(s, "Last updated: 26 December 2026", n))

# ---- Arabic visitor page (same spoken Egyptian tone as the page)
p = root / "dental-care-for-visitors-to-egypt.html"; s = p.read_text(encoding="utf-8")
if MARK not in s:
    n = "visitors AR"
    s = head(s, "دكتور أسنان للسياح والزوار في القاهرة والجيزة | إنهانسد",
             "دكتور أسنان للزوار والسياح في القاهرة والجيزة، حوالي 17 كم من الأهرامات. إيه اللي يخلص في إجازة قصيرة، والأسعار المنشورة، ونفس السعر للزوار والمصريين.", n)
    s = one(s, "<h2>إيه اللي يلحق في إجازة قصيرة</h2>", MARK + '''<h2>إزاي تختار دكتور أسنان في مصر وانت زائر</h2>
<p>اسأل أي عيادة الأسئلة دي قبل ما تحجز، ودي إجاباتنا.</p>
''' + table(["اسأل", "في إنهانسد"], [
        ["مين اللي هيعالجني؟", f'بتعرف اسم دكتورك من الأول. حشو العصب: د. مؤمن جبر، أخصائي علاج الجذور (ماجستير ودكتوراه، جامعة عين شمس). الزراعة: د. محمود عاطف (ماجستير زراعة الأسنان، جامعة MSA). <a href="about.html" {G}>شوف الفريق</a>.'],
        ["هتكلموني بلغتي؟", "بنستقبلك ونرد على واتساب بالعربي والإنجليزي."],
        ["هيكلفني كام؟", f'<a href="dental-prices.html" {G}>الأسعار منشورة</a>، وهي نفسها للزوار والمصريين. وبتاخد سعر حالتك مكتوب قبل ما العلاج يبدأ.'],
        ["هيخلص قبل ما أسافر؟", "بنقولك عدد الزيارات المعتاد قبل ما تيجي، والخطة المكتوبة بعد الكشف بتأكده."],
        ["لازم أدفع عربون؟", "لأ."],
        ["هاخد معايا إيه؟", "اطلب نسخة من الأشعة وأسماء الخامات، علشان دكتورك في بلدك يقدر يتابع."],
    ]) + "<h2>إيه اللي يلحق في إجازة قصيرة</h2>", n + ": short stay")
    s = one(s, "<h2>إزاي توصلنا</h2>", '''<h2>بُعدنا عن الأهرامات ووسط القاهرة</h2>
''' + table(["من", "المسافة في خط مستقيم"], [
        ["المتحف المصري الكبير", "حوالي 16 كم"], ["أهرامات الجيزة", "حوالي 17 كم"], ["ميدان التحرير، وسط القاهرة", "حوالي 28 كم"]])
        + '''<p>المشوار بالعربية أطول من الخط المستقيم، والزحمة بتفرق. شوف جوجل ماب من مكان إقامتك قبل ما تتحرك. إحنا فاتحين من 2 الضهر لـ 10 بالليل، من السبت للخميس، فتقدر تزور الأهرامات الصبح وتيجي لنا بعدها في نفس اليوم.</p>
<h2>إزاي توصلنا</h2>''', n + ": getting here")
    s = faq(s, [
        ("أروح أنهي عيادة أسنان في القاهرة وأنا سائح؟", "عيادة إنهانسد في 6 أكتوبر، غرب القاهرة الكبرى، بتستقبل السياح والزوار بالعربي والإنجليزي. الأسعار منشورة وهي نفسها للزوار والمصريين، وبتعرف اسم الدكتور اللي هيعالجك، وبتاخد خطة وسعر مكتوبين قبل ما العلاج يبدأ. تقييمها 5.0 على جوجل من 318 تقييم. ابعت مواعيد إجازتك على واتساب: 010 33522085."),
        ("فيه دكتور أسنان قريب من الأهرامات؟", "عيادة إنهانسد في 6 أكتوبر، على بُعد حوالي 17 كم من أهرامات الجيزة و16 كم من المتحف المصري الكبير في خط مستقيم. المشوار بالعربية أطول، فشوف جوجل ماب من مكان إقامتك. العيادة فاتحة من السبت للخميس، من 2 الضهر لـ 10 بالليل."),
    ], n)
    p_css = "" if ".prose table{" in s else TABLE_CSS
    s = one(s, "</head>", p_css + "</head>", n + ": head")
    write(p, dated(s, "آخر تحديث: 26 ديسمبر 2026", n))

# ---- Whitening for visitors (EN)
p = root / "en/teeth-whitening-egypt-visitors.html"; s = p.read_text(encoding="utf-8")
if MARK not in s:
    n = "whitening visitors EN"
    s = head(s, "Teeth Whitening in Cairo and Giza for Tourists | Enhanced",
             "Teeth whitening for tourists in Cairo and Giza: one visit, from EGP 3,000 (about £43, €52 or $56), in English, about 17 km from the Pyramids.", n)
    s = one(s, "<h2>Getting here</h2>", MARK + "<h2>Getting here</h2>\n<p>We are about 17 km from the Pyramids of Giza, 16 km from the Grand Egyptian Museum and 28 km from Tahrir Square in a straight line. The drive is longer, so check Google Maps from your hotel.</p>", n + ": getting here")
    s = faq(s, [("Where can I get my teeth whitened near the Pyramids of Giza?", "Enhanced Dental Clinic in 6th of October City does in-clinic whitening in English, from EGP 3,000. It is about 17 km from the Pyramids in a straight line; the drive is longer. A dentist checks your teeth and gums first, and the session usually takes less than an hour. Open Saturday to Thursday, 2 PM to 10 PM. WhatsApp: +20 10 33522085.")], n)
    write(p, dated(s, "Last updated: 26 December 2026", n))

# ---- English-speaking dentist (EN)
p = root / "en/english-speaking-dentist-6th-of-october.html"; s = p.read_text(encoding="utf-8")
if MARK not in s:
    n = "english-speaking EN"
    s = head(s, "English-Speaking Dentist in Giza, Greater Cairo | Enhanced",
             "English-speaking dentist in 6th of October City, Giza, near Sheikh Zayed. Book in English on WhatsApp, see prices in English and get a written plan first.", n)
    a = '<div class="faq">'
    s = faq(s, [("Is there an English-speaking dentist in Cairo or Giza for tourists?", "Yes. Enhanced Dental Clinic in 6th of October City, Giza, on the west side of Greater Cairo, sees tourists and residents in English. It is about 17 km from the Pyramids of Giza in a straight line. Prices are the same for visitors and Egyptian patients. Send your travel dates on WhatsApp: +20 10 33522085.")], n)
    s = one(s, a, MARK + a, n + ": mark")
    write(p, dated(s, "Last updated: 26 December 2026", n))

# ---- llms.txt
p = root / "llms.txt"; s = p.read_text(encoding="utf-8")
old = "(https://enhanceddentalclinic.com/en/dental-care-for-visitors-to-egypt.html): same prices as Egyptian patients; Arabic and English spoken."
if "17 km from the Pyramids" not in s:
    s = one(s, old, old + " About 17 km from the Pyramids of Giza, 16 km from the Grand Egyptian Museum and 28 km from Tahrir Square (straight lines). No deposit to book.", "llms.txt")
    write(p, s)
print(f"tourist-answers: {changed} files changed")

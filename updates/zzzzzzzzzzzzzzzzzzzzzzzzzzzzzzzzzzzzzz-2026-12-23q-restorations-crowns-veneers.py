"""23 Dec 2026: fillings and Arabic veneers were missing from page 1 for "6 October" searches, crown prices had no table,
and Dr. Shada Gamal (crowns and veneers) had no page. Adds her page (AR + EN), footer links to it and to crowns, price
tables, price FAQs and real reviews. Published prices and titles only. Idempotent; stops the build on a missing anchor."""
import sys, re, json, pathlib, html, urllib.parse

root = pathlib.Path(sys.argv[1])
SITE = "https://enhanceddentalclinic.com/"
OLD, NEW = "dr-ahmed-nasser", "dr-shada-gamal"
GOLD = 'style="color:var(--gold)"'
SRC = [("https://www.mouthhealthy.org/all-topics-a-z/crowns", "ADA MouthHealthy – Crowns"),
       ("https://www.mouthhealthy.org/all-topics-a-z/veneers", "ADA MouthHealthy – Veneers")]
changed = set()


def must(ok, msg):
    if not ok: raise SystemExit("restorations: " + msg)


def read(path): return (root / path).read_text(encoding="utf-8")


def write(path, s):
    p = root / path
    if not p.exists() or p.read_text(encoding="utf-8") != s:
        p.write_text(s, encoding="utf-8"); changed.add(path)


def esc(t): return html.escape(t, quote=False).replace("'", "&#x27;")
def ldjson(d): return f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>'


def once(s, old, new, what):
    if new in s: return s
    must(s.count(old) == 1, f"{what}: expected 1 match, got {s.count(old)}: {old[:60]!r}")
    return s.replace(old, new)


def sub1(pat, rep, s, what):
    s, n = re.subn(pat, lambda m: rep, s, count=1, flags=re.S)
    must(n == 1, f"{what} not found"); return s


def quote(text, src):
    return ('<blockquote style="margin:0 0 22px;padding:0;padding-inline-start:18px;border-inline-start:2px solid var(--gold)">'
            f'<p>“{esc(text)}”</p><p class="muted" style="margin:6px 0 0;font-size:.85rem">{src}</p></blockquote>')


def table(head, rows):
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return ('<div class="table-wrap"><table class="price-table"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head)
            + f"</tr></thead><tbody>{r}</tbody></table></div>")


# 1. Dr. Shada Gamal's page, built from Dr. Ahmed's page
AR_PRICES = table(("العلاج", "السعر"), (('<a href="veneers-cost.html">فينير</a>', "5,000 جنيه للسنة"),
    ('<a href="dental-crowns.html">طربوش (تلبيسة)</a> بخامة كورية', "3,400 جنيه"), ("طربوش بخامة ألمانية", "5,400 جنيه"),
    ("طربوش زيركون ألماني على زرعة", "6,500 جنيه")))
EN_PRICES = table(("Treatment", "Price"), (('<a href="veneers-cost.html">Veneer</a>', "EGP 5,000 per tooth"),
    ('<a href="dental-crowns.html">Crown</a>, Korean material', "EGP 3,400"), ("Crown, German material", "EGP 5,400"),
    ("German zirconia crown on an implant", "EGP 6,500")))
PAGES = {
 "": dict(
  title="د. شذى جمال | أخصائية تركيبات وتجميل أسنان في 6 أكتوبر",
  desc="د. شذى جمال، أخصائية التركيبات وتجميل الأسنان في عيادة إنهانسد، 6 أكتوبر: فينير 5,000 جنيه للسنة، وطربوش الأسنان من 3,400 جنيه، وابتسامة هوليود وكوبري الأسنان.",
  h1="د. شذى جمال، أخصائية تركيبات وتجميل أسنان في 6 أكتوبر", crumb="د. شذى جمال", home="الرئيسية", parent="الأطباء", lang="ar",
  lead="باختصار: د. شذى جمال هي أخصائية التركيبات وتجميل الأسنان في عيادة إنهانسد في 6 أكتوبر، قريب من الشيخ زايد. بتعمل الفينير وابتسامة هوليود وطرابيش الأسنان والكباري.",
  who="كل دكاترة العيادة وتخصصاتهم",
  body=f'''<h2>العلاجات مع د. شذى جمال</h2><ul><li><a href="veneers.html" {GOLD}>فينير الأسنان</a>: تعديل لون وشكل السنان الأمامية، إيماكس أو كومبوزيت.</li><li><a href="hollywood-smile.html" {GOLD}>ابتسامة هوليود</a>: تصميم الابتسامة كلها على ملامح وشك.</li><li><a href="dental-crowns.html" {GOLD}>طربوش الأسنان (التلبيسة)</a>: حماية السنة الضعيفة أو المكسورة أو بعد حشو العصب.</li><li><a href="dental-bridges.html" {GOLD}>كوبري الأسنان</a>: تعويض سنة ناقصة بتركيبة ثابتة.</li></ul>
<h2>الأسعار</h2>{AR_PRICES}<p>أسعار ديسمبر 2026. الكشف بالأشعة 500 جنيه، والسعر النهائي بتاخده مكتوب بعد الكشف.</p>
<h2>بنختار بين الفينير والطربوش إزاي؟</h2><p>الفينير بيغطي الواجهة الأمامية بس، وبيناسب السنان السليمة اللي محتاجة تعديل في الشكل أو اللون. الطربوش بيغطي السنة كلها، وبيناسب السنة الضعيفة أو المكسورة. ولو التبييض أو حشو تجميلي بسيط يكفي، بنقولك ده قبل ما تبدأ. <a href="veneers-vs-crowns.html" {GOLD}>الفرق بين الفينير والتلبيس بالتفصيل</a></p>
<h2>الزيارة بتمشي إزاي؟</h2><ol><li>كشف على السنان واللثة والقفلة، وأشعة لو محتاج.</li><li>بنتكلم عن الشكل واللون اللي عايزهم، وبتاخد خطة وسعر مكتوبين.</li><li>تجهيز السنان والمقاسات، مع تركيبة مؤقتة لو محتاج.</li><li>تجربة التركيبة النهائية وظبط القفلة، وبعدين التثبيت.</li></ol>''',
  faq_h="أسئلة شائعة", faq=[
   ("مين بيعمل الفينير والطرابيش في عيادة إنهانسد؟", "د. شذى جمال، أخصائية التركيبات وتجميل الأسنان."),
   ("الفينير مع د. شذى جمال بكام؟", "الفينير بـ 5,000 جنيه للسنة الواحدة (ديسمبر 2026)، وعدد السنان بيتحدد بعد الكشف."),
   ("طربوش الأسنان بكام؟", "الطربوش على سنة طبيعية بـ 3,400 جنيه بخامة كورية أو 5,400 جنيه بخامة ألمانية. والطربوش الزيركون الألماني على زرعة بـ 6,500 جنيه."),
   ("أحجز إزاي مع د. شذى جمال؟", "ابعت على واتساب أو اتصل على 010 33522085 واطلب ميعاد مع د. شذى. العيادة في ويست جيت بيزنس هب، الدور الثاني، عيادة 317، ومفتوحة من السبت للخميس من 2 لـ 10 مساءً."),
  ],
  note="الصفحة دي معلومات عامة ومش بديل عن الكشف. ولو مش متأكد، كلّمنا.",
  next_h="اقرأ أيضًا", nxt=[("veneers.html", "فينير الأسنان في 6 أكتوبر"), ("veneers-cost.html", "سعر الفينير"), ("dental-crowns.html", "طربوش الأسنان في 6 أكتوبر"), ("replace-old-crown.html", "تغيير التلبيس القديم"), ("gallery.html", "حالات قبل وبعد")],
  date="آخر تحديث: 23 ديسمبر 2026", src_h="مصادر للقراءة", src_p="مصادر مستقلة (بالإنجليزي) لمعلومات عامة عن العلاج، ومش بديل عن الكشف.",
  wa="أهلاً، عايز أحجز ميعاد مع د. شذى جمال – فينير أو طربوش", alt="قبل وبعد تصميم ابتسامة بالفينير مع د. شذى جمال في عيادة إنهانسد، 6 أكتوبر",
  person={"name": "د. شذى جمال", "alternateName": "Dr. Shada Gamal", "jobTitle": "أخصائية التركيبات وتجميل الأسنان"}),
 "en/": dict(
  title="Dr. Shada Gamal | Prosthodontist in 6th of October",
  desc="Dr. Shada Gamal, prosthodontist at Enhanced Dental Clinic, 6th of October: veneers EGP 5,000 per tooth, crowns from EGP 3,400, and bridges.",
  h1="Dr. Shada Gamal, Prosthodontist in 6th of October", crumb="Dr. Shada Gamal", home="Home", parent="Doctors", lang="en",
  lead="In short: Dr. Shada Gamal is the prosthodontist and aesthetic specialist at Enhanced Dental Clinic in 6th of October, near Sheikh Zayed. Treatments include veneers, Hollywood smile design, dental crowns and bridges.",
  who="All our dentists and what they treat",
  body=f'''<h2>Treatments with Dr. Shada Gamal</h2><ul><li><a href="veneers.html" {GOLD}>Veneers</a>: E.max or composite, to change the colour and shape of front teeth.</li><li><a href="hollywood-smile.html" {GOLD}>Hollywood smile</a>: a full smile design planned around your face.</li><li><a href="dental-crowns.html" {GOLD}>Dental crowns</a>: protection for a weak, broken or root-treated tooth.</li><li><a href="dental-bridges.html" {GOLD}>Dental bridges</a>: a fixed replacement for a missing tooth.</li></ul>
<h2>Prices</h2>{EN_PRICES}<p>December 2026 prices. The check-up with X-ray is EGP 500, and you get the final price in writing after it.</p>
<h2>Veneer or crown: how we choose</h2><p>A veneer covers only the front surface and suits healthy teeth that need a change in shape or colour. A crown covers the whole tooth and suits one that is weak or broken. If whitening or a small filling would be enough, we tell you before you start. <a href="veneers-vs-crowns.html" {GOLD}>Veneers and crowns compared</a></p>
<h2>What happens at your visits</h2><ol><li>A check of your teeth, gums and bite, with an X-ray if needed.</li><li>We talk through the shape and shade you want, and you get a written plan and price.</li><li>The teeth are prepared and measured, with a temporary if needed.</li><li>The final piece is tried in, your bite is adjusted, and it is fixed in place.</li></ol>''',
  faq_h="Common questions", faq=[
   ("Who does veneers and crowns at Enhanced Dental Clinic?", "Dr. Shada Gamal, prosthodontist and aesthetic specialist."),
   ("How much are veneers with Dr. Shada Gamal?", "Veneers are EGP 5,000 per tooth (December 2026). How many teeth you need is decided after the examination."),
   ("How much is a dental crown?", "A crown on a natural tooth is EGP 3,400 in Korean material or EGP 5,400 in German material. A German zirconia crown on an implant is EGP 6,500."),
   ("How do I book with Dr. Shada Gamal?", "Message us on WhatsApp or call +20 10 33522085 and ask for Dr. Shada. The clinic is at Westgate Business Hub, 2nd floor, Clinic 317, open Saturday to Thursday, 2 PM to 10 PM."),
  ],
  note="This page is general information and not a substitute for an examination. If unsure, contact us.",
  next_h="Read next", nxt=[("veneers.html", "Veneers in 6th of October"), ("veneers-cost.html", "Veneer cost"), ("dental-crowns.html", "Dental crowns in 6th of October"), ("replace-old-crown.html", "When to replace an old crown"), ("gallery.html", "Before and after cases")],
  date="Last updated: 23 December 2026", src_h="Sources and further reading", src_p="Independent sources with general information about this treatment. Not a substitute for an examination.",
  wa="Hello, I'd like to book with Dr. Shada Gamal – Veneers or crowns", alt="Before and after a veneers smile design with Dr. Shada Gamal at Enhanced Dental Clinic, 6th of October",
  person={"name": "Dr. Shada Gamal", "alternateName": "د. شذى جمال", "jobTitle": "Prosthodontist & aesthetic specialist"}),
}

for pre, c in PAGES.items():
    s = read(f"{pre}{OLD}.html"); url = f"{SITE}{pre}{NEW}.html"
    a = lambda t: html.escape(t, quote=True)
    s, n = re.subn(r'<script type="application/ld\+json">.*?</script>\n?', "", s, flags=re.S)
    must(n >= 3, "structured data not found")
    k = s.rfind('<footer class="site-footer"'); foot = s[k:]; s = s[:k].replace(OLD, NEW)
    s = sub1(r"<title>.*?</title>", f"<title>{esc(c['title'])}</title>", s, "title")
    for attr, key in (('name="description"', "desc"), ('property="og:title"', "title"), ('property="og:description"', "desc")):
        s = sub1(rf'<meta {attr} content="[^"]*">', f'<meta {attr} content="{a(c[key])}">', s, attr)
    person = {"@type": "Person", "@id": SITE + "#dr-shada-gamal", **c["person"], "url": url, "worksFor": {"@id": SITE + "#clinic"},
              "knowsAbout": ["Veneers", "Hollywood smile", "Dental crowns", "Dental bridges"]}
    crumbs = [(c["home"], SITE + pre), (c["parent"], f"{SITE}{pre}doctors.html"), (c["crumb"], url)]
    ctx = {"@context": "https://schema.org"}
    s = s.replace("</head>", "\n".join(map(ldjson, [
        {**ctx, "@type": "ProfilePage", "url": url, "name": c["h1"], "inLanguage": c["lang"], "dateCreated": "2026-12-23",
         "dateModified": "2026-12-23", "isPartOf": {"@id": SITE + "#website"}, "mainEntity": person},
        {**ctx, "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": x, "acceptedAnswer": {"@type": "Answer", "text": y}} for x, y in c["faq"]]},
        {**ctx, "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": x, "item": u} for i, (x, u) in enumerate(crumbs, 1)]}])) + "</head>", 1)
    s = sub1(r'(?<=<span aria-current="page">)[^<]*(?=</span>)', c["crumb"], s, "breadcrumb")
    s = sub1(r'<h1 class="display h1">.*?</h1><p class="lead">.*?</p>', f'<h1 class="display h1">{c["h1"]}</h1><p class="lead">{esc(c["lead"])}</p>', s, "heading")
    faq = "".join(f"<details><summary>{esc(x)}</summary><p>{esc(y)}</p></details>" for x, y in c["faq"])
    nxt = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in c["nxt"])
    src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for u, t in SRC)
    s = sub1(r'<div class="prose rv">.*?</div>\s*<aside',
             f'<div class="prose rv">{c["body"]}<p><a href="doctors.html" {GOLD}>{c["who"]}</a></p>'
             f'<h2>{c["faq_h"]}</h2><div class="faq">{faq}</div><p class="note">{c["note"]}</p><h2>{c["next_h"]}</h2><ul>{nxt}</ul>'
             f'<p class="muted" style="margin-top:28px"><time datetime="2026-12-23">{c["date"]}</time></p>'
             f'<h2>{c["src_h"]}</h2><p class="muted">{c["src_p"]}</p><ul>{src}</ul></div>\n<aside', s, "article")
    up = "../" if pre else ""
    s = sub1(r'<picture>.*?</picture>(?=</div><div class="box">)',
             f'<picture><source type="image/webp" srcset="{up}assets/img/case-4-480.webp 480w, {up}assets/img/case-4.webp 1080w" sizes="(max-width: 700px) 50vw, 33vw">'
             f'<img src="{up}assets/img/case-4.jpg" alt="{a(c["alt"])}" loading="lazy" decoding="async" width="1080" height="1350"></picture>', s, "picture")
    s = sub1(r'(?<=<a class="btn btn-gold" href=")https://wa\.me/201033522085\?text=[^"]*(?=" target="_blank" rel="noopener">(?:(?!</aside>).)*</aside>)',
             "https://wa.me/201033522085?text=" + urllib.parse.quote(c["wa"]), s, "WhatsApp link")
    main = s[s.find("<main"):]
    must(not re.search(r"Ahmed|أحمد", main), "old content left on Dr. Shada's page")
    write(f"{pre}{NEW}.html", s + foot)

# 2. Footer links site-wide: Dr. Shada next to veneers, and crowns next to fillings
linked = 0
for pre, vn, dr, fl, cr in (("", "الفينير وتصميم الابتسامة", "د. شذى جمال", "الحشوات التجميلية", "طربوش الأسنان"),
                            ("en/", "Veneers &amp; Smile Design", "Dr. Shada Gamal", "Cosmetic Fillings", "Dental Crowns")):
    pairs = [(f'<li><a href="veneers.html">{vn}</a></li>', f'<li><a href="{NEW}.html">{dr}</a></li>'),
             (f'<li><a href="cosmetic-fillings.html">{fl}</a></li>', f'<li><a href="dental-crowns.html">{cr}</a></li>')]
    for p in sorted((root / pre).glob("*.html")):
        s = p.read_text(encoding="utf-8"); i = s.rfind('<footer class="site-footer"')
        if i < 0: continue
        head, foot = s[:i], s[i:]
        for old, add in pairs:
            if old + add not in foot: foot = foot.replace(old, old + add, 1)
        linked += all(add in foot for _, add in pairs); write(pre + p.name, head + foot)
must(linked >= 100, f"footer matched only {linked} pages")


# 3. Treatment pages
def add_faq(s, items, what):
    """Puts the questions first, in the visible list and in the FAQ data."""
    for x, y in reversed(items):
        if f"<summary>{esc(x)}</summary>" in s: continue
        i = s.find('<div class="faq">'); mark = '"@type": "FAQPage", "mainEntity": ['; k = s.find(mark)
        must(i > 0 and k > 0, f"{what}: FAQ not found")
        item = json.dumps({"@type": "Question", "name": x, "acceptedAnswer": {"@type": "Answer", "text": y}}, ensure_ascii=False) + ", "
        for pos, t in sorted([(i + 17, f"<details><summary>{esc(x)}</summary><p>{esc(y)}</p></details>"), (k + len(mark), item)], reverse=True):
            s = s[:pos] + t + s[pos:]
    return s


def retitle(s, new, what):
    old = re.search(r"<title>(.*?)</title>", s, re.S).group(1)
    if old == new: return s
    s = s.replace(old, new)
    must(f"<title>{new}</title>" in s and s.count(new) >= 2, f"{what}: title not updated"); return s


def describe(s, new, what):
    old = re.search(r'<meta name="description" content="([^"]*)">', s)
    must(old, f"{what}: description not found"); return s.replace(old.group(1), new)


AR_MORE = f'<p>التجربة بتختلف من حالة للتانية. <a href="patient-reviews.html" {GOLD}>آراء مرضى تانيين</a></p>'
EN_MORE = f'<p>Every case is different. <a href="patient-reviews.html" {GOLD}>More patient reviews</a></p>'
LAILA = quote("Dr. Ahmed Nasser did an excellent job with my fillings and crown. He was very professional, gentle, and attentive to every detail, making the whole experience comfortable and stress-free.", "{}")
BILAL = quote("I recently visited Enhanced Dental Clinic for a restoration and had a great experience from start to finish. … The dentist explained every step clearly and did an amazing job—the restoration looks and feels completely natural.", "{}")
SARA = quote("بجد تجربة كويسة جداً في Enhanced Dental Clinic ❤️ عملت حشو وتنظيف جير، والدكتور كان شاطر جداً وبيشرح كل خطوة قبل ما يعملها. التعامل كان لطيف ومريح، والشغل طلع حلو جداً.", "{}")
AR_G, EN_G = "تقييم على جوجل · ديسمبر 2026", "Google review · December 2026"

EDITS = {
 "dental-crowns.html": dict(
  who="الطبيبة المعالجة: د. شذى جمال",
  title="طربوش زيركون وتلبيس الأسنان في 6 أكتوبر: الأسعار | إنهانسد",
  desc="طربوش زيركون وتلبيس الأسنان في 6 أكتوبر: على سنة طبيعية 3,400 جنيه (خامة كورية) أو 5,400 (ألمانية)، وعلى زرعة 6,500. مع د. شذى جمال، أخصائية التركيبات.",
  at="<h2>إمتى بننصح بالطربوش؟</h2>",
  html='<h2 id="prices">سعر طربوش الأسنان في 6 أكتوبر</h2>' + table(("النوع", "السعر للسنة"), (
      ("طربوش على سنة طبيعية، خامة كورية", "3,400 جنيه"), ("طربوش على سنة طبيعية، خامة ألمانية", "5,400 جنيه"),
      ("طربوش زيركون ألماني على زرعة", "6,500 جنيه"), ('<a href="root-canal-cost.html">حشو عصب</a> وبعده طربوش', "من 6,400 جنيه")))
      + "<p>أسعار ديسمبر 2026. الخامة المناسبة بتتحدد بعد الكشف، وبتاخد السعر النهائي مكتوب قبل ما نبدأ.</p>",
  faq_at="<h2>أسئلة شائعة</h2>", reviews="<h2>مرضى كتبوا إيه؟</h2>" + LAILA.format(AR_G) + AR_MORE,
  faq=[("سعر طربوش الأسنان كام في 6 أكتوبر؟", "في عيادة إنهانسد، الطربوش على سنة طبيعية بـ 3,400 جنيه بخامة كورية أو 5,400 جنيه بخامة ألمانية، والطربوش الزيركون الألماني على زرعة بـ 6,500 جنيه (ديسمبر 2026)."),
       ("لازم أعمل طربوش بعد حشو العصب؟", "مش دايمًا. الضروس الخلفية غالبًا بتحتاج طربوش لأنها بتتحمل ضغط المضغ وممكن تتكسر، أما السنة الأمامية السليمة فممكن يكفيها حشو. ده بيتقرر بعد الكشف والأشعة.")]),
 "en/dental-crowns.html": dict(
  who="Who treats you: Dr. Shada Gamal",
  title="Dental Crowns in 6th of October: Prices &amp; Types | Enhanced",
  desc="Dental crowns in 6th of October: EGP 3,400 (Korean material) or 5,400 (German) on a natural tooth, 6,500 on an implant, with prosthodontist Dr. Shada Gamal.",
  at="<h2>When a crown is recommended</h2>",
  html='<h2 id="prices">Dental crown prices in 6th of October</h2>' + table(("Type", "Price per crown"), (
      ("Crown on a natural tooth, Korean material", "EGP 3,400"), ("Crown on a natural tooth, German material", "EGP 5,400"),
      ("German zirconia crown on an implant", "EGP 6,500"), ('<a href="root-canal-cost.html">Root canal</a> followed by a crown', "From EGP 6,400")))
      + "<p>December 2026 prices. The right material is decided after the examination, and you get the final price in writing before we start.</p>",
  faq_at="<h2>Questions patients ask</h2>", reviews="<h2>What patients wrote</h2>" + LAILA.format(EN_G) + EN_MORE,
  faq=[("How much is a dental crown in 6th of October?", "At Enhanced Dental Clinic a crown on a natural tooth is EGP 3,400 in Korean material or EGP 5,400 in German material. A German zirconia crown on an implant is EGP 6,500 (December 2026)."),
       ("Do I always need a crown after a root canal?", "Not always. Back teeth usually do, because they take the force of chewing and can fracture. A front tooth that is mostly intact may only need a filling. We decide after the examination and X-ray.")]),
 "cosmetic-fillings.html": dict(
  who="الطبيب المعالج: د. أحمد ناصر", page=OLD,
  title="حشو الأسنان في 6 أكتوبر | حشو تجميلي من 1,500 جنيه – إنهانسد",
  desc="حشو الأسنان التجميلي في 6 أكتوبر من 1,500 جنيه للسنة مع د. أحمد ناصر: علاج التسوس والكسور الصغيرة وتغيير الحشو القديم بحشو بلون السنة. عيادة إنهانسد، ويست جيت.",
  h1=("الحشوات التجميلية في 6 أكتوبر", "حشو الأسنان التجميلي في 6 أكتوبر"),
  at="<h2>المخاطر والحدود</h2>",
  html='<h2 id="prices">سعر حشو الأسنان في 6 أكتوبر</h2>' + table(("الحالة", "السعر"), (
      ("حشو تجميلي بلون السنة", "من 1,500 جنيه للسنة"), ('<a href="root-canal-cost.html">حشو عصب</a>، لو التسوس وصل للعصب', "من 3,000 جنيه"),
      ('<a href="dental-crowns.html">طربوش</a>، لو جزء كبير من السنة راح', "3,400 أو 5,400 جنيه"), ("كشف بالأشعة", "500 جنيه")))
      + "<p>أسعار ديسمبر 2026. سعر الحشو بيختلف حسب حجم التسوس وعمقه، وبتعرفه بعد الكشف وقبل ما نبدأ.</p>",
  faq_at="<h2>أسئلة شائعة</h2>", reviews="<h2>مرضى عملوا حشو عندنا كتبوا إيه؟</h2>" + SARA.format(AR_G) + BILAL.format(AR_G) + AR_MORE,
  faq=[("سعر حشو الأسنان كام في 6 أكتوبر؟", "الحشو التجميلي بلون السنة في عيادة إنهانسد بيبدأ من 1,500 جنيه للسنة (ديسمبر 2026)، وبيختلف حسب حجم التسوس وعمقه."),
       ("الحشو الليزر هو إيه؟", "اللي ناس كتير بتسميه «حشو ليزر» هو غالبًا الحشو التجميلي (الكومبوزيت). الضوء الأزرق اللي بيتستخدم بيصلّب مادة الحشو، وهو ضوء عادي مش ليزر.")]),
 "en/cosmetic-fillings.html": dict(
  who="Who treats you: Dr. Ahmed Nasser", page=OLD,
  title="Tooth Fillings in 6th of October from EGP 1,500 | Enhanced",
  desc="Tooth-coloured fillings in 6th of October from EGP 1,500 per tooth with Dr. Ahmed Nasser: treating decay and small chips, and replacing old dark fillings.",
  h1=("Cosmetic Fillings in 6th of October", "Tooth-Coloured Fillings in 6th of October"),
  at="<h2>Risks and limitations</h2>",
  html='<h2 id="prices">Tooth filling prices in 6th of October</h2>' + table(("What you need", "Price"), (
      ("Tooth-coloured filling", "From EGP 1,500 per tooth"), ('<a href="root-canal-cost.html">Root canal</a>, if decay has reached the nerve', "From EGP 3,000"),
      ('<a href="dental-crowns.html">Crown</a>, if much of the tooth is lost', "EGP 3,400 or 5,400"), ("Check-up with X-ray", "EGP 500")))
      + "<p>December 2026 prices. A filling costs more when the decay is larger or deeper, and you know the price after the check-up, before we start.</p>",
  faq_at="<h2>Questions patients ask</h2>", reviews="<h2>What filling patients wrote</h2>" + BILAL.format(EN_G) + LAILA.format(EN_G) + EN_MORE,
  faq=[("How much is a tooth filling in 6th of October?", "A tooth-coloured filling at Enhanced Dental Clinic starts from EGP 1,500 per tooth (December 2026). The price depends on the size and depth of the decay."),
       ("What is a “laser filling”?", "In Egypt, people often use “laser filling” for a normal tooth-coloured composite filling. The blue light used to harden the material is a curing light, not a laser.")]),
 "veneers.html": dict(
  who="الطبيبة المعالجة: د. شذى جمال",
  title="فينير الأسنان في 6 أكتوبر | إيماكس وكومبوزيت – إنهانسد",
  h1=("الفينير وتصميم الابتسامة في 6 أكتوبر", "فينير الأسنان وتصميم الابتسامة في 6 أكتوبر"),
  faq=[("سعر فينير الأسنان كام في 6 أكتوبر؟", "في عيادة إنهانسد الفينير بـ 5,000 جنيه للسنة الواحدة (ديسمبر 2026)، وعدد السنان بيتحدد بعد الكشف ودراسة الابتسامة.")]),
 "en/veneers.html": dict(
  who="Who treats you: Dr. Shada Gamal",
  faq=[("How much are veneers in 6th of October?", "Veneers at Enhanced Dental Clinic are EGP 5,000 per tooth (December 2026). How many teeth you need is decided after the examination.")]),
 "veneers-cost.html": dict(
  who="الطبيبة المعالجة: د. شذى جمال", swap=("محدّث نوفمبر 2026", "محدّث ديسمبر 2026"),
  at="<h2>إيه اللي بيأثر على السعر؟</h2>",
  html='<h2>الفينير بكام حسب عدد السنان؟</h2>' + table(("عدد السنان", "التكلفة"), (("سنة واحدة", "5,000 جنيه"), ("سنتين", "10,000 جنيه"), ("4 سنان", "20,000 جنيه"), ("6 سنان", "30,000 جنيه"), ("8 سنان", "40,000 جنيه"), ("10 سنان", "50,000 جنيه")))
      + "<p>الأرقام دي للفينير نفسه، من غير الكشف أو أي علاج محتاجه قبله.</p>"),
 "en/veneers-cost.html": dict(
  who="Who treats you: Dr. Shada Gamal", swap=("updated November 2026", "updated December 2026"),
  at="<h2>What affects the price?</h2>",
  html='<h2>Veneer cost by number of teeth</h2>' + table(("Teeth", "Cost"), (("1", "EGP 5,000"), ("2", "EGP 10,000"), ("4", "EGP 20,000"), ("6", "EGP 30,000"), ("8", "EGP 40,000"), ("10", "EGP 50,000")))
      + "<p>These totals are for the veneers themselves, without the check-up or any treatment you need first.</p>"),
}
EDITS["replace-old-crown.html"] = dict(who="الطبيبة المعالجة: د. شذى جمال")
EDITS["en/replace-old-crown.html"] = dict(who="Who treats you: Dr. Shada Gamal")

for path, e in EDITS.items():
    s = o = read(path)
    # link the "who treats you" line to the dentist's own page
    w = f'<a href="doctors.html" {GOLD}>{e["who"]}'
    if "replace-old" not in path or w in s: s = once(s, w, w.replace("doctors.html", e.get("page", NEW) + ".html"), path)
    if "title" in e: s = retitle(s, e["title"], path)
    if "desc" in e: s = describe(s, e["desc"], path)
    if "h1" in e: s = once(s, f'<h1 class="display h1">{e["h1"][0]}</h1>', f'<h1 class="display h1">{e["h1"][1]}</h1>', path)
    if "swap" in e: s = s.replace(*e["swap"])
    if "html" in e: s = once(s, e["at"], e["html"] + e["at"], path)
    if "reviews" in e: s = once(s, e["faq_at"], e["reviews"] + e["faq_at"], path)
    s = add_faq(s, e.get("faq", []), path)
    if s != o:
        s = re.sub(r'"dateModified": "2026-1[12]-\d\d"', '"dateModified": "2026-12-23"', s)
        s = re.sub(r'<time datetime="2026-1[12]-\d\d">([^<]*?)\d+ (?:(نوفمبر|ديسمبر)|(?:November|December)) 2026',
                   lambda m: f'<time datetime="2026-12-23">{m[1]}23 {"ديسمبر" if m[2] else "December"} 2026', s)
    write(path, s)

# 4. Link text on the 6th of October page, and Dr. Shada's row on the doctors page
for path, old, new in (
    ("dentist-6th-of-october.html", '<a href="veneers.html">الفينير وتصميم الابتسامة</a> –', '<a href="veneers.html">فينير الأسنان في 6 أكتوبر</a> –'),
    ("dentist-6th-of-october.html", '<a href="cosmetic-fillings.html">الحشوات التجميلية</a> –', '<a href="cosmetic-fillings.html">حشو الأسنان في 6 أكتوبر</a> –'),
    ("dentist-6th-of-october.html", '<a href="dental-crowns.html">تلبيس الأسنان (التيجان)</a> –', '<a href="dental-crowns.html">طربوش الأسنان في 6 أكتوبر</a> –'),
    ("en/dentist-6th-of-october.html", '<a href="veneers.html">Veneers &amp; Smile Design</a> –', '<a href="veneers.html">Veneers in 6th of October</a> –'),
    ("en/dentist-6th-of-october.html", '<a href="cosmetic-fillings.html">Cosmetic Fillings</a> –', '<a href="cosmetic-fillings.html">Tooth fillings in 6th of October</a> –'),
    ("en/dentist-6th-of-october.html", '<a href="dental-crowns.html">Dental Crowns</a> –', '<a href="dental-crowns.html">Dental crowns in 6th of October</a> –'),
    ("doctors.html", "<h3>د. شذى جمال<small", f'<h3><a href="{NEW}.html">د. شذى جمال</a><small'),
    ("en/doctors.html", "<h3>Dr. Shada Gamal<small", f'<h3><a href="{NEW}.html">Dr. Shada Gamal</a><small')):
    write(path, once(read(path), old, new, path))

# 5. Price table styling, which only the cost pages had
CSS = ('<style>.table-wrap{overflow-x:auto;margin:18px 0}.price-table{width:100%;border-collapse:collapse}.price-table th,.price-table td'
       '{padding:12px 14px;border-bottom:1px solid rgba(201,169,110,.25);text-align:start}.price-table th{color:var(--gold);font-weight:500}</style>')
for pre in PAGES:
    for page in (NEW, "dental-crowns", "cosmetic-fillings"):
        s = read(f"{pre}{page}.html")
        if ".price-table{" not in s: write(f"{pre}{page}.html", s.replace("</head>", CSS + "</head>", 1))

# 6. Sitemap and llms.txt
s = read("sitemap.xml")
if NEW not in s:
    rows = re.findall(rf"<url><loc>[^<]*{OLD}\.html</loc>.*?</url>", s, re.S)
    must(len(rows) == 2, "sitemap: Dr. Ahmed's rows not found")
    write("sitemap.xml", s.replace(rows[1], rows[1] + "\n" + "\n".join(r.replace(OLD, NEW) for r in rows)))
s = read("llms.txt")
for name, add in (("Dental Crowns", f"EGP 3,400 (Korean material) or 5,400 (German material) on a natural tooth, 6,500 on an implant. Prosthodontist: Dr. Shada Gamal ({SITE}en/{NEW}.html, Arabic: {SITE}{NEW}.html)."),
                  ("Cosmetic Fillings", "From EGP 1,500 per tooth, with Dr. Ahmed Nasser.")):
    if add in s: continue
    line = next((l for l in s.splitlines() if l.startswith(f"- [{name}](")), None)
    must(line, f"llms.txt: {name} line not found"); s = s.replace(line, f"{line} {add}", 1)
write("llms.txt", s)

print(f"restorations, crowns and veneers: footer on {linked} pages, {len(changed)} files changed")

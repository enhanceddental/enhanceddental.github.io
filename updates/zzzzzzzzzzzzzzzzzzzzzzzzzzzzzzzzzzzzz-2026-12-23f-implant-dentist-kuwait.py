"""23 Dec 2026: a page for the implant dentist, Dr. Mahmoud Atef, matching the existing endodontist
page (AR + EN), linked from the implant pages, doctors, treatments, sitemap and llms.txt. Uses only
the approved title and published prices. Also adds Kuwait to the Gulf patients page and removes a
repeated dentist line on the English implants page. Idempotent; stops the build on a missing anchor."""
import sys, re, json, pathlib, html, urllib.parse

root = pathlib.Path(sys.argv[1])
SITE = "https://enhanceddentalclinic.com/"
OLD, NEW = "endodontist-6th-of-october", "implant-dentist-6th-of-october"
GOLD = 'style="color:var(--gold)"'
SRC = [("https://www.mouthhealthy.org/all-topics-a-z/missing-teeth/", "ADA MouthHealthy – Missing teeth"),
       ("https://www.mouthhealthy.org/glossary", "ADA MouthHealthy – Glossary (implant)")]
done = 0


def write(p, s):
    global done
    if not p.exists() or p.read_text(encoding="utf-8") != s:
        p.write_text(s, encoding="utf-8"); done += 1


def must(ok, msg):
    if not ok: raise SystemExit(msg)


PAGES = {
 "": dict(
  title="دكتور زراعة أسنان في 6 أكتوبر | د. محمود عاطف – إنهانسد",
  desc="دكتور زراعة أسنان في 6 أكتوبر قريب من الشيخ زايد: د. محمود عاطف، ماجستير زراعة الأسنان من جامعة MSA. ثلاثة أنظمة زراعة بأسعار معلنة في إنهانسد.",
  h1="دكتور زراعة أسنان في 6 أكتوبر", crumb="دكتور زراعة الأسنان", home="الرئيسية", parent="زراعة الأسنان",
  lead="باختصار: زراعة الأسنان في عيادة إنهانسد في 6 أكتوبر بيعملها د. محمود عاطف، طبيب زراعة الأسنان، حاصل على ماجستير زراعة الأسنان من جامعة MSA وضمن فريق التدريس فيها. بنبدأ بكشف وأشعة، وبتاخد خطة وسعر مكتوبين قبل ما تقرر.",
  who="مين بيعالجك: د. محمود عاطف، طبيب زراعة الأسنان (ماجستير زراعة الأسنان من جامعة MSA، وضمن فريق التدريس بالجامعة)",
  body=f'''<h2>د. محمود عاطف</h2><p>د. محمود عاطف طبيب زراعة الأسنان في إنهانسد. خريج جامعة MSA سنة 2021، وحاصل على ماجستير زراعة الأسنان من نفس الجامعة، وضمن فريق التدريس فيها. بيعمل الزراعة في عيادتنا في ويست جيت بيزنس هب، الحي الأول، 6 أكتوبر، قريب من الشيخ زايد.</p>
<h2>إمتى تيجي لدكتور زراعة؟</h2><ul><li>سنة ناقصة وعايز تعوّضها من غير ما تبرد السنان اللي جنبها.</li><li>أكتر من سنة ناقصة، أو طقم متحرك وعايز حل ثابت.</li><li>سن محتاج يتخلع وعايز تعرف البديل قبل الخلع.</li><li>اتقالك إن العظم قليل وعايز تعرف لو محتاج ترقيع.</li></ul>
<h2>إزاي بنشتغل في إنهانسد</h2><ol><li>كشف وأشعة عشان نقيّم العظم واللثة والسنان اللي جنب المكان.</li><li>خطة مكتوبة فيها نظام الزراعة والخطوات والمدة المتوقعة والسعر.</li><li>تركيب الزرعة تحت بنج موضعي.</li><li>فترة التئام، وغالبًا من 3 لـ 6 شهور حسب الحالة، وبعدها <a href="dental-crowns.html">التاج</a> النهائي.</li></ol>
<h2>أنظمة الزراعة والأسعار</h2><ul><li>DUAL المصري: 6,000 جنيه للزرعة، أو 12,500 مع تاج الزيركون الألماني.</li><li>Neobiotech IS-III الكوري: 11,000 جنيه للزرعة، أو 17,500 مع التاج.</li><li>ROOTT السويسري: 13,000 جنيه للزرعة، أو 19,500 مع التاج.</li></ul><p>ترقيع العظم، لو محتاجه، بيتحسب لوحده. <a href="dental-implant-cost.html" {GOLD}>تفاصيل سعر الزراعة</a></p>''',
  faq_h="أسئلة شائعة", faq=[
   ("مين بيعمل زراعة الأسنان في عيادة إنهانسد؟", "د. محمود عاطف، طبيب زراعة الأسنان، حاصل على ماجستير زراعة الأسنان من جامعة MSA وضمن فريق التدريس فيها."),
   ("أختار دكتور زراعة أسنان إزاي؟", "اسأل عن مؤهله في الزراعة، واسم نظام الزرعة اللي هيستخدمه، ولو هيعملك أشعة قبلها، وعن الخطة والسعر مكتوبين، والمتابعة بعد التركيب."),
   ("محتاج تحويل من دكتور تاني؟", "لا. تقدر تحجز على طول على واتساب أو بالتليفون، ولو عندك أشعة حديثة هاتها معاك."),
   ("كل الناس ينفع تزرع؟", "لا. ده بيعتمد على العظم واللثة والصحة العامة والتدخين. الكشف والأشعة بيوضحوا لو الزراعة مناسبة ليك أو فيه بديل أحسن."),
   ("العيادة قريبة من الشيخ زايد؟", "أيوه، العيادة في ويست جيت بيزنس هب، الحي الأول، 6 أكتوبر، على مسافة قصيرة بالعربية من الشيخ زايد."),
  ],
  note="الصفحة دي معلومات عامة ومش بديل عن الكشف. ولو مش متأكد، كلّمنا.",
  next_h="اقرأ أيضًا", nxt=[("dental-implants.html", "زراعة الأسنان"), ("korean-vs-swiss-implants.html", "زرعة كورية أم سويسرية؟"), ("bone-grafting-for-implants.html", "ترقيع العظم قبل الزراعة"), ("implant-vs-bridge-vs-denture.html", "زرعة ولا كوبري ولا طقم؟"), ("dental-implant-care.html", "إزاي تحافظ على الزرعة؟")],
  date="آخر تحديث: 23 ديسمبر 2026", src_h="مصادر للقراءة", src_p="مصادر مستقلة (بالإنجليزي) لمعلومات عامة عن العلاج، ومش بديل عن الكشف.",
  wa="أهلاً، عايز أحجز ميعاد – زراعة الأسنان", alt="غرفة العلاج مجهزة لزراعة الأسنان في عيادة إنهانسد، 6 أكتوبر", lang="ar",
  person={"name": "د. محمود عاطف", "alternateName": "Dr. Mahmoud Atef", "jobTitle": "طبيب زراعة الأسنان"}),
 "en/": dict(
  title="Implant Dentist in 6th of October | Dr. Mahmoud Atef",
  desc="Implant dentist in 6th of October near Sheikh Zayed: Dr. Mahmoud Atef, master's in implantology (MSA University). Three implant systems, published prices.",
  h1="Implant Dentist in 6th of October", crumb="Implant Dentist", home="Home", parent="Dental Implants",
  lead="In short: dental implants at Enhanced Dental Clinic in 6th of October are placed by Dr. Mahmoud Atef, implant dentist, who holds a master's in implantology from MSA University and is a Teaching Staff Member there. You have an examination and X-ray first, then a written plan and price before you decide.",
  who="Who treats you: Dr. Mahmoud Atef, implant dentist (master's in implantology, MSA University; Teaching Staff Member at MSA University)",
  body=f'''<h2>Dr. Mahmoud Atef</h2><p>Dr. Mahmoud Atef is the implant dentist at Enhanced. Dr. Atef graduated from MSA University in 2021, holds a master's in implantology from the same university and is a Teaching Staff Member there. Implants are placed at our clinic in Westgate Business Hub, 1st District, 6th of October, close to Sheikh Zayed.</p>
<h2>When is it worth seeing an implant dentist?</h2><ul><li>You have a missing tooth and want to replace it without preparing the teeth beside it.</li><li>You have several missing teeth, or a removable denture, and want a fixed option.</li><li>A tooth needs to come out and you want to know the replacement before it does.</li><li>You were told you have little bone and want to know whether you need a graft.</li></ul>
<h2>How implant treatment works at Enhanced</h2><ol><li>Examination and X-ray to assess the bone, the gums and the neighbouring teeth.</li><li>A written plan with the implant system, the steps, the expected timeline and the price.</li><li>Placing the implant under local anaesthesia.</li><li>Healing, often 3 to 6 months depending on the case, then the final <a href="dental-crowns.html">crown</a>.</li></ol>
<h2>Implant systems and prices</h2><ul><li>DUAL (Egyptian): EGP 6,000 for the implant, or 12,500 with a German zirconia crown.</li><li>Neobiotech IS-III (Korean): EGP 11,000 for the implant, or 17,500 with the crown.</li><li>ROOTT (Swiss): EGP 13,000 for the implant, or 19,500 with the crown.</li></ul><p>A bone graft, if you need one, is extra. <a href="dental-implant-cost.html" {GOLD}>See implant cost in detail</a></p>''',
  faq_h="Common questions", faq=[
   ("Who places dental implants at Enhanced Dental Clinic?", "Dr. Mahmoud Atef, implant dentist, who holds a master's in implantology from MSA University and is a Teaching Staff Member there."),
   ("How do I choose an implant dentist?", "Ask about their qualification in implantology, the name of the implant system, whether an X-ray is taken first, whether the plan and price are in writing, and what follow-up is included."),
   ("Do I need a referral?", "No. You can book directly on WhatsApp or by phone. If you have a recent X-ray, bring it with you."),
   ("Can everyone have an implant?", "No. It depends on your bone, gums, general health and smoking. The examination and X-ray show whether an implant suits you or another option is better."),
   ("Is it close to Sheikh Zayed?", "Yes. The clinic is at Westgate Business Hub, 1st District, 6th of October, a short drive from Sheikh Zayed."),
  ],
  note="This page is general information and not a substitute for an examination. If unsure, contact us.",
  next_h="Read next", nxt=[("dental-implants.html", "Dental implants"), ("korean-vs-swiss-implants.html", "Korean vs Swiss implants"), ("bone-grafting-for-implants.html", "Bone grafting before implants"), ("implant-vs-bridge-vs-denture.html", "Implant, bridge or denture?"), ("dental-implant-care.html", "Looking after your implants")],
  date="Last updated: 23 December 2026", src_h="Sources and further reading", src_p="Independent sources with general information about this treatment. Not a substitute for an examination.",
  wa="Hello, I'd like to book an appointment – Dental implants", alt="Our treatment room prepared for a dental implant procedure, Enhanced Dental Clinic, 6th of October", lang="en",
  person={"name": "Dr. Mahmoud Atef", "alternateName": "د. محمود عاطف", "jobTitle": "Implant dentist"}),
}


def sub1(pat, rep, s, what):
    s, n = re.subn(pat, lambda m: rep, s, count=1, flags=re.S)
    must(n == 1, f"implant dentist page: {what} not found")
    return s


def ldjson(d): return f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>'


def esc(t): return html.escape(t, quote=False).replace("'", "&#x27;")


for pre, c in PAGES.items():
    s = (root / f"{pre}{OLD}.html").read_text(encoding="utf-8")
    url = f"{SITE}{pre}{NEW}.html"
    a = lambda t: html.escape(t, quote=True)
    # structured data: drop the old page's blocks, add this page's
    s, n = re.subn(r'<script type="application/ld\+json">.*?</script>\n?', "", s, flags=re.S)
    must(n >= 4, "implant dentist page: structured data not found")
    s = s.replace(OLD, NEW)
    s = sub1(r"<title>.*?</title>", f"<title>{esc(c['title'])}</title>", s, "title")
    s = sub1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{a(c["desc"])}">', s, "description")
    s = sub1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{a(c["title"])}">', s, "og:title")
    s = sub1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{a(c["desc"])}">', s, "og:description")
    clinic = {"@id": SITE + "#clinic"}
    person = {"@type": "Person", "@id": SITE + "#dr-mahmoud-atef", **c["person"], "knowsAbout": ["Dental implants", "Implantology"],
              "alumniOf": {"@type": "CollegeOrUniversity", "name": "MSA University"}, "worksFor": clinic}
    q = [{"@type": "Question", "name": x, "acceptedAnswer": {"@type": "Answer", "text": y}} for x, y in c["faq"]]
    crumbs = [(c["home"], SITE + pre), (c["parent"], f"{SITE}{pre}dental-implants.html"), (c["h1"], url)]
    org = {"@type": "Organization", "name": "Enhanced Dental Clinic", "url": SITE, "@id": SITE + "#clinic"}
    ctx = {"@context": "https://schema.org"}
    blocks = "\n".join(map(ldjson, [
        {**ctx, "@type": "Article", "headline": c["h1"], "description": c["desc"], "inLanguage": c["lang"], "datePublished": "2026-12-23",
         "dateModified": "2026-12-23", "mainEntityOfPage": url, "image": SITE + "assets/img/implant-setup.jpg",
         "publisher": {**org, "logo": {"@type": "ImageObject", "url": SITE + "assets/img/logo-square.png", "width": 600, "height": 600}},
         "author": org, "citation": [u for u, _ in SRC]},
        {**ctx, "@type": "FAQPage", "mainEntity": q},
        {**ctx, "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": n_, "item": u} for i, (n_, u) in enumerate(crumbs, 1)]},
        {**ctx, **person}]))
    must("</head>" in s, "implant dentist page: head not found")
    s = s.replace("</head>", blocks + "</head>", 1)
    # visible content
    s = sub1(r'<a href="root-canal-treatment\.html">[^<]*</a> <span>/</span> <span aria-current="page">[^<]*</span>',
             f'<a href="dental-implants.html">{c["parent"]}</a> <span>/</span> <span aria-current="page">{c["crumb"]}</span>', s, "breadcrumb")
    s = sub1(r'<h1 class="display h1">.*?</h1><p class="lead">.*?</p>', f'<h1 class="display h1">{c["h1"]}</h1><p class="lead">{esc(c["lead"])}</p>', s, "heading")
    faq = "".join(f"<details><summary>{esc(x)}</summary><p>{esc(y)}</p></details>" for x, y in c["faq"])
    nxt = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in c["nxt"])
    src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for u, t in SRC)
    body = c["body"].replace("'s", "&#x27;s")
    prose = (f'<div class="prose rv"><p><a href="doctors.html" {GOLD}>{esc(c["who"])}</a></p>{body}'
             f'<h2>{c["faq_h"]}</h2><div class="faq">{faq}</div><p class="note">{c["note"]}</p><h2>{c["next_h"]}</h2><ul>{nxt}</ul>'
             f'<p class="muted" style="margin-top:28px"><time datetime="2026-12-23">{c["date"]}</time></p>'
             f'<h2>{c["src_h"]}</h2><p class="muted">{c["src_p"]}</p><ul>{src}</ul></div>\n<aside')
    s = sub1(r'<div class="prose rv">.*?</div>\s*<aside', prose, s, "article")
    up = "../" if pre else ""
    s = sub1(r'<picture>.*?</picture>(?=</div><div class="box">)',
             f'<picture><source type="image/webp" srcset="{up}assets/img/implant-setup-480.webp 480w, {up}assets/img/implant-setup.webp 1080w" sizes="(max-width: 700px) 50vw, 33vw">'
             f'<img src="{up}assets/img/implant-setup.jpg" alt="{a(c["alt"])}" loading="lazy" decoding="async" width="1080" height="1350"></picture>', s, "picture")
    s = sub1(r'(?<=<a class="btn btn-gold" href=")https://wa\.me/201033522085\?text=[^"]*(?=" target="_blank" rel="noopener">(?:(?!</aside>).)*</aside>)',
             "https://wa.me/201033522085?text=" + urllib.parse.quote(c["wa"]), s, "WhatsApp link")
    must("root-canal" not in s[s.find("<main"):s.find("</main>")] and "Momen" not in s and "مؤمن" not in s, "implant dentist page: old content left")
    write(root / f"{pre}{NEW}.html", s)


def edit(path, fn):
    p = root / path; write(p, fn(p.read_text(encoding="utf-8")))


# links in: implant pages, implant cost pages, doctors page
def implants(s, lines):
    for old, new in lines:
        if new and new in s: continue
        if not new:
            s = s.replace(old, ""); continue
        must(s.count(old) == 1, f"implants link: expected one {old[:70]!r}, found {s.count(old)}")
        s = s.replace(old, new)
    return s


edit("dental-implants.html", lambda s: implants(s, [
    (f'<a href="doctors.html" {GOLD}>الطبيب المعالج: د. محمود عاطف', f'<a href="{NEW}.html" {GOLD}>الطبيب المعالج: د. محمود عاطف')]))
edit("en/dental-implants.html", lambda s: implants(s, [
    (f'<p class="lead" style="margin:0 0 28px"><a href="doctors.html" {GOLD}>Your dentist: Dr. Mahmoud Atef, implant dentist (Teaching Staff Member at MSA University, MSA University graduate 2021, master&#x27;s in implantology from MSA University)</a></p>', ""),
    (f'<a href="doctors.html" {GOLD}>Who treats you: Dr. Mahmoud Atef', f'<a href="{NEW}.html" {GOLD}>Who treats you: Dr. Mahmoud Atef')]))

for pre, name, label in (("", "د. محمود عاطف<small", "دكتور زراعة الأسنان"), ("en/", "Dr. Mahmoud Atef<small", "Implant dentist")):
    def doctors(s, name=name, label=label):
        if f'<a href="{NEW}.html">' in s: return s
        i = s.find("<h3>" + name); must(i > 0, "doctors: row not found")
        j = s.find('<p class="doc-links"', i); k = s.find("</p>", j); must(0 < j < k and j - i < 1500, "doctors: links not found")
        return s[:k] + f' · <a href="{NEW}.html">{label}</a>' + s[k:]
    edit(pre + "doctors.html", doctors)

LINK = {"": "مين بيعمل الزراعة؟ د. محمود عاطف", "en/": "Who places the implants? Dr. Mahmoud Atef"}
for pre, text in LINK.items():
    for page in ("dental-implant-cost.html", "korean-vs-swiss-implants.html", "do-dental-implants-hurt.html", "bone-grafting-for-implants.html"):
        def link(s, page=page, text=text):
            if f'href="{NEW}.html"' in s: return s
            i = s.find('<div class="faq">'); must(i > 0, f"{page}: FAQ not found")
            i = s.rfind("<h2", 0, i); must(i > 0, f"{page}: heading not found")
            return s[:i] + f'<p><a href="{NEW}.html" {GOLD}>{text}</a></p>' + s[i:]
        edit(pre + page, link)


def sitemap(s):
    if NEW in s: return s
    rows = re.findall(rf"<url><loc>[^<]*{OLD}\.html</loc>.*?</url>", s, re.S)
    must(len(rows) == 2, "sitemap: endodontist rows not found")
    add = "\n".join(re.sub(r"<lastmod>[^<]*", "<lastmod>2026-12-23", r.replace(OLD, NEW)) for r in rows)
    return s.replace(rows[1], rows[1] + "\n" + add)


edit("sitemap.xml", sitemap)


def llms(s):
    if NEW in s: return s
    ar = "- زراعة الأسنان في 6 أكتوبر (د. محمود عاطف): " + SITE + "dental-implants.html"
    en = "master's degree in implantology from MSA University."
    must(s.count(ar) == 1 and s.count(en) == 1, "llms: anchors not found")
    return s.replace(ar, ar + " · دكتور زراعة الأسنان: " + SITE + NEW + ".html").replace(en, en + f" Places the implants at the clinic: {SITE}en/{NEW}.html")


edit("llms.txt", llms)

# Kuwait on the Gulf patients pages
KW = {
 "dental-treatment-egypt-gulf-faq.html": ("أنا من السعودية وأريد تركيب فينير في مصر، ماذا تقدم إنهانسد؟",
  "أنا من الكويت وأريد علاج أسناني في مصر، كيف أبدأ؟",
  "أرسل على واتساب ‎+20 10 33522085 صورة أشعة حديثة إن وجدت، والمشكلة التي تريد علاجها، ومواعيد سفرك. نخبرك بعدد الزيارات المتوقع قبل حجز الطيران. الأسعار هي نفسها للمرضى المصريين، والخطة والسعر النهائيان مكتوبان بعد الفحص والأشعة في العيادة. زراعة الأسنان تحتاج غالبًا رحلتين على الأقل."),
 "en/dental-treatment-egypt-gulf-faq.html": ("I live in Saudi Arabia and want veneers in Egypt. What does Enhanced offer?",
  "I live in Kuwait and want dental treatment in Egypt. How do I start?",
  "Send a recent X-ray if you have one, the problem you want treated and your travel dates on WhatsApp: +20 10 33522085. We tell you how many visits to expect before you book a flight. Prices are the same as for Egyptian patients, and the final plan and price are given in writing after an examination and X-ray in the clinic. Implants usually need at least two trips."),
}
for path, (last, x, y) in KW.items():
    def fn(s, last=last, x=x, y=y):
        if f"<summary>{x}</summary>" in s: return s
        i = s.find(f"<details><summary>{last}</summary>"); k = s.find('{"@type": "Question", "name": "' + last + '"')
        must(i > 0 and k > 0, f"{path}: anchor not found")
        j = s.find("</details>", i) + 10; e = s.find("}}", k) + 2
        item = {"@type": "Question", "name": x, "acceptedAnswer": {"@type": "Answer", "text": y}}
        for pos, add in sorted([(j, f"<details><summary>{x}</summary><p>{y}</p></details>"), (e, ", " + json.dumps(item, ensure_ascii=False))], reverse=True):
            s = s[:pos] + add + s[pos:]
        return s
    edit(path, fn)
edit("en/dental-treatment-egypt-gulf-faq.html", lambda s: s.replace("the UAE, Saudi Arabia or Qatar", "the UAE, Saudi Arabia, Kuwait or Qatar")
     .replace("Visits, trips, prices and weekend planning for veneers", "Visits, trips, prices and planning for veneers"))
edit("dental-treatment-egypt-gulf-faq.html", lambda s: s.replace("السعودية أو الإمارات أو قطر", "السعودية أو الإمارات أو الكويت أو قطر")
     .replace("السعودية والإمارات وقطر", "السعودية والإمارات والكويت وقطر"))

print(f"implant dentist and Kuwait: {done} files changed")

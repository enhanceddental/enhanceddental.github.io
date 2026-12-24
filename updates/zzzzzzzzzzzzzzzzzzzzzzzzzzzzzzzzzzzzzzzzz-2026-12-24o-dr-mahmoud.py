"""24 Dec 2026. Adds Dr. Mahmoud Atef's profile page (AR + EN), linked like Dr. Momen's. Title as the owner gave it:
maxillofacial surgeon with a master's in implantology (MSA), graduated 2021; never "consultant". No portrait or clinic days
published. Idempotent; stops the build on a missing anchor."""
import sys, re, json, pathlib, html, urllib.parse

root = pathlib.Path(sys.argv[1])
SITE = "https://enhanceddentalclinic.com/"
OLD, NEW, DAY = "dr-shada-gamal", "dr-mahmoud-atef", "2026-12-24"
PID = SITE + "#dr-mahmoud-atef"
GOLD = 'style="color:var(--gold)"'
NHS = ("https://www.mouthhealthy.org/all-topics-a-z/missing-teeth/", "ADA MouthHealthy – Missing teeth")
ADA = ("https://www.mouthhealthy.org/glossary", "ADA MouthHealthy – Glossary (implant)")
changed = set()


def must(ok, msg):
    if not ok: raise SystemExit("dr mahmoud: " + msg)


def read(path): return (root / path).read_text(encoding="utf-8")


def write(path, s):
    p = root / path
    if not p.exists() or p.read_text(encoding="utf-8") != s:
        p.write_text(s, encoding="utf-8"); changed.add(path)


def esc(t): return html.escape(t, quote=False).replace("'", "&#x27;")
def attr(t): return html.escape(t, quote=True)
def ldjson(d): return f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>'
def src_li(u, t): return f'<li><a href="{u}" target="_blank" rel="noopener">{esc(t)}</a></li>'


def once(s, old, new, what):
    if new in s: return s
    must(s.count(old) == 1, f"{what}: expected 1 match, got {s.count(old)}: {old[:60]!r}")
    return s.replace(old, new)


def sub1(pat, rep, s, what):
    s, n = re.subn(pat, lambda m: rep, s, count=1, flags=re.S)
    must(n == 1, f"{what} not found"); return s


def a(href, text): return f'<a href="{href}" {GOLD}>{text}</a>'


CRED = [{"@type": "EducationalOccupationalCredential", "credentialCategory": "degree", "name": "Master's in Implantology",
         "recognizedBy": {"@type": "CollegeOrUniversity", "name": "MSA University"}}]

PAGES = {
 "": dict(
  title="د. محمود عاطف | جراحة الوجه والفكين وزراعة الأسنان",
  desc="د. محمود عاطف، جراح وجه وفكين وماجستير زراعة الأسنان من جامعة MSA، بعيادة إنهانسد في 6 أكتوبر. زرعة الأسنان من 6,000 جنيه والتاج له سعر منفصل.",
  h1="د. محمود عاطف، جراحة الوجه والفكين وزراعة الأسنان", crumb="د. محمود عاطف", home="الرئيسية", parent="الأطباء", lang="ar",
  lead="باختصار: د. محمود عاطف جراح وجه وفكين، حاصل على ماجستير زراعة الأسنان من جامعة MSA، وضمن فريق التدريس فيها. يتولى زراعة الأسنان في عيادة إنهانسد في 6 أكتوبر، قريبًا من الشيخ زايد.",
  who="جميع أطباء العيادة وتخصصاتهم",
  body=f'''<h2>المؤهلات</h2><ul><li>ماجستير زراعة الأسنان، جامعة MSA.</li><li>ضمن فريق التدريس بجامعة MSA.</li><li>خريج جامعة MSA عام 2021.</li></ul>
<h2>ما الذي يقوم به</h2><ul><li>{a("dental-implants.html", "زراعة الأسنان")} لتعويض الأسنان المفقودة.</li><li>{a("bone-grafting-for-implants.html", "ترقيع العظم")} عندما لا يكفي العظم لتثبيت الزرعة.</li><li>{a("wisdom-tooth-removal.html", "خلع ضرس العقل")}، العادي والجراحي.</li></ul>
<h2>قبل الزراعة</h2><p>يبدأ العلاج بالكشف والأشعة لتقييم العظم واللثة، ثم تحصل على خطة مكتوبة بالخطوات والمدة والتكلفة قبل أن تقرر.</p>
<h2>أسعار الزرعة</h2><div class="table-wrap"><table class="price-table"><thead><tr><th>النظام</th><th>سعر الزرعة</th></tr></thead><tbody><tr><td>DUAL (مصري)</td><td>6,000 جنيه</td></tr><tr><td>Neobiotech IS-III (كوري)</td><td>11,000 جنيه</td></tr><tr><td>ROOTT (سويسري)</td><td>13,000 جنيه</td></tr><tr><td>Straumann (سويسري)</td><td>25,000 جنيه</td></tr></tbody></table></div><p>أسعار ديسمبر 2026. التاج الزيركون الألماني على الزرعة 6,500 جنيه، وترقيع العظم إن لزم له سعر منفصل. {a("dental-implant-cost.html", "تفاصيل تكلفة الزراعة")}</p>''',
  faq_h="أسئلة شائعة", faq=[
   ("من هو د. محمود عاطف؟", "جراح وجه وفكين يتولى زراعة الأسنان في عيادة إنهانسد في 6 أكتوبر، حاصل على ماجستير زراعة الأسنان من جامعة MSA وضمن فريق التدريس فيها."),
   ("هل يشمل سعر الزرعة التاج؟", "لا. التاج له سعر منفصل: 6,500 جنيه للتاج الزيركون الألماني على الزرعة."),
   ("كيف أحجز مع د. محمود عاطف؟", "أرسل رسالة على واتساب أو اتصل على 010 33522085 واطلب موعدًا مع د. محمود. العيادة في ويست جيت بيزنس هب، الدور الثاني، عيادة 317، وتعمل من السبت إلى الخميس من 2 ظهرًا حتى 10 مساءً، وسنؤكد معك الموعد المتاح."),
  ],
  note="هذه الصفحة معلومات عامة وليست بديلًا عن الكشف. وإن لم تكن متأكدًا، فتواصل معنا.",
  next_h="اقرأ أيضًا", nxt=[("implant-dentist-6th-of-october.html", "دكتور زراعة أسنان في 6 أكتوبر"), ("do-dental-implants-hurt.html", "هل زراعة الأسنان مؤلمة؟"), ("how-long-do-implants-last.html", "كم تدوم الزرعة؟"), ("dental-implant-care.html", "العناية بعد الزراعة")],
  date="آخر تحديث: 24 ديسمبر 2026", src_h="مصادر للقراءة", src_p="مصادر مستقلة (بالإنجليزية) لمعلومات عامة عن العلاج، وليست بديلًا عن الكشف.",
  wa="أهلاً، أريد حجز موعد مع د. محمود عاطف لزراعة الأسنان", alt="استقبال عيادة إنهانسد في 6 أكتوبر",
  person={"name": "د. محمود عاطف", "alternateName": "Dr. Mahmoud Atef", "jobTitle": "جراح وجه وفكين وزراعة الأسنان"}),
 "en/": dict(
  title="Dr. Mahmoud Atef | Implants & Maxillofacial Surgery",
  desc="Dr. Mahmoud Atef, maxillofacial surgeon with a master's in implantology (MSA), at Enhanced Dental Clinic, 6th of October. Implants from EGP 6,000, crown extra.",
  h1="Dr. Mahmoud Atef, Implants and Maxillofacial Surgery", crumb="Dr. Mahmoud Atef", home="Home", parent="Doctors", lang="en",
  lead="In short: Dr. Mahmoud Atef is a maxillofacial surgeon with a master's in implantology from MSA University, where he is a Teaching Staff Member. He places dental implants at Enhanced Dental Clinic in 6th of October, near Sheikh Zayed.",
  who="All our dentists and what they treat",
  body=f'''<h2>Qualifications</h2><ul><li>Master&#x27;s in implantology, MSA University.</li><li>Teaching Staff Member at MSA University.</li><li>Graduated from MSA University, 2021.</li></ul>
<h2>What he does</h2><ul><li>{a("dental-implants.html", "Dental implants")} to replace missing teeth.</li><li>{a("bone-grafting-for-implants.html", "Bone grafting")} when there is not enough bone to hold an implant.</li><li>{a("wisdom-tooth-removal.html", "Wisdom tooth removal")}, simple and surgical.</li></ul>
<h2>Before an implant</h2><p>Treatment starts with an examination and X-ray to assess the bone and gums. You then get a written plan with the steps, timeline and cost before you decide.</p>
<h2>Implant prices</h2><div class="table-wrap"><table class="price-table"><thead><tr><th>System</th><th>Implant price</th></tr></thead><tbody><tr><td>DUAL (Egyptian)</td><td>EGP 6,000</td></tr><tr><td>Neobiotech IS-III (Korean)</td><td>EGP 11,000</td></tr><tr><td>ROOTT (Swiss)</td><td>EGP 13,000</td></tr><tr><td>Straumann (Swiss)</td><td>EGP 25,000</td></tr></tbody></table></div><p>December 2026 prices. A German zirconia crown on the implant is EGP 6,500, and a bone graft, if needed, is priced separately. {a("dental-implant-cost.html", "Implant cost in detail")}</p>''',
  faq_h="Common questions", faq=[
   ("Who is Dr. Mahmoud Atef?", "A maxillofacial surgeon who places implants at Enhanced Dental Clinic in 6th of October. He holds a master's in implantology from MSA University and is a Teaching Staff Member there."),
   ("Does the implant price include the crown?", "No. The crown is priced separately: EGP 6,500 for a German zirconia crown on an implant."),
   ("How do I book with Dr. Mahmoud Atef?", "Message us on WhatsApp or call +20 10 33522085 and ask for Dr. Mahmoud. The clinic is at Westgate Business Hub, 2nd floor, Clinic 317, open Saturday to Thursday, 2 PM to 10 PM. We'll confirm the available time with you."),
  ],
  note="This page is general information and not a substitute for an examination. If unsure, contact us.",
  next_h="Read next", nxt=[("implant-dentist-6th-of-october.html", "Implant dentist in 6th of October"), ("do-dental-implants-hurt.html", "Do dental implants hurt?"), ("how-long-do-implants-last.html", "How long do implants last?"), ("dental-implant-care.html", "Implant aftercare")],
  date="Last updated: 24 December 2026", src_h="Sources and further reading", src_p="Independent sources with general information about this treatment. Not a substitute for an examination.",
  wa="Hello, I'd like to book an implant consultation with Dr. Mahmoud Atef", alt="Reception at Enhanced Dental Clinic, 6th of October",
  person={"name": "Dr. Mahmoud Atef", "alternateName": "د. محمود عاطف", "jobTitle": "Implant dentist and maxillofacial surgeon"}),
}

for pre, c in PAGES.items():
    s = read(f"{pre}{OLD}.html"); url = f"{SITE}{pre}{NEW}.html"; up = "../" if pre else ""
    s, n = re.subn(r'<script type="application/ld\+json">.*?</script>\n?', "", s, flags=re.S)
    must(n >= 3, "structured data not found")
    k = s.rfind('<footer class="site-footer"'); foot = s[k:]; s = s[:k].replace(OLD, NEW)
    s = sub1(r"<title>.*?</title>", f"<title>{esc(c['title'])}</title>", s, "title")
    for at, key in (('name="description"', "desc"), ('property="og:title"', "title"), ('property="og:description"', "desc")):
        s = sub1(rf'<meta {at} content="[^"]*">', f'<meta {at} content="{attr(c[key])}">', s, at)
    person = {"@type": "Person", "@id": PID, **c["person"], "url": url,
              "worksFor": {"@id": SITE + "#clinic"}, "alumniOf": {"@type": "CollegeOrUniversity", "name": "MSA University"},
              "hasCredential": CRED, "knowsAbout": ["Dental implants", "Implantology", "Bone grafting", "Wisdom tooth removal"]}
    crumbs = [(c["home"], SITE + pre), (c["parent"], f"{SITE}{pre}doctors.html"), (c["crumb"], url)]
    ctx = {"@context": "https://schema.org"}
    s = s.replace("</head>", "\n".join(map(ldjson, [
        {**ctx, "@type": "ProfilePage", "url": url, "name": c["h1"], "inLanguage": c["lang"], "dateCreated": DAY + "T12:00:00+02:00",
         "dateModified": DAY + "T12:00:00+02:00", "isPartOf": {"@id": SITE + "#website"}, "mainEntity": person},
        {**ctx, "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": x, "acceptedAnswer": {"@type": "Answer", "text": y}} for x, y in c["faq"]]},
        {**ctx, "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": x, "item": u} for i, (x, u) in enumerate(crumbs, 1)]}])) + "</head>", 1)
    s = sub1(r'(?<=<span aria-current="page">)[^<]*(?=</span>)', c["crumb"], s, "breadcrumb")
    s = sub1(r'<h1 class="display h1">.*?</h1><p class="lead">.*?</p>', f'<h1 class="display h1">{c["h1"]}</h1><p class="lead">{esc(c["lead"])}</p>', s, "heading")
    faq = "".join(f"<details><summary>{esc(x)}</summary><p>{esc(y)}</p></details>" for x, y in c["faq"])
    nxt = "".join(f'<li><a href="{h}">{esc(t)}</a></li>' for h, t in c["nxt"])
    s = sub1(r'<div class="prose rv">.*?</div>\s*<aside',
             f'<div class="prose rv">{c["body"]}<p><a href="doctors.html" {GOLD}>{c["who"]}</a></p>'
             f'<h2>{c["faq_h"]}</h2><div class="faq">{faq}</div><p class="note">{c["note"]}</p><h2>{c["next_h"]}</h2><ul>{nxt}</ul>'
             f'<p class="muted" style="margin-top:28px"><time datetime="{DAY}">{c["date"]}</time></p>'
             f'<h2>{c["src_h"]}</h2><p class="muted">{c["src_p"]}</p><ul>{src_li(*NHS)}{src_li(*ADA)}</ul></div>\n<aside', s, "article")
    img = f"{up}assets/img/clinic-reception"
    s = sub1(r'<picture>.*?</picture></div>(?=<div class="box">)',
             f'<picture><source type="image/webp" srcset="{img}-480.webp 480w, {img}.webp 1400w" sizes="(max-width: 700px) 50vw, 33vw">'
             f'<img src="{img}.jpg" alt="{attr(c["alt"])}" loading="lazy" decoding="async" width="1400" height="1049"></picture></div>', s, "picture")
    s = sub1(r'(?<=<a class="btn btn-gold" href=")https://wa\.me/201033522085\?text=[^"]*(?=" target="_blank" rel="noopener">(?:(?!</aside>).)*</aside>)',
             "https://wa.me/201033522085?text=" + urllib.parse.quote(c["wa"]), s, "WhatsApp link")
    must(not re.search(r"Shada|شذى", s), "old content left on Dr. Mahmoud's page")
    write(f"{pre}{NEW}.html", s + foot)

# Footer: his name after "our endodontist", on every page
linked = 0
for pre, label, dr in (("", "", "د. محمود عاطف"), ("en/", "", "Dr. Mahmoud Atef")):
    add = f'<li><a href="{NEW}.html">{dr}</a></li>'
    for p in sorted((root / pre).glob("*.html")):
        s = p.read_text(encoding="utf-8"); i = s.rfind('<footer class="site-footer"')
        if i < 0: continue
        foot = s[i:]
        if add not in foot: foot = re.sub(r'<li><a href="implant-dentist-6th-of-october\.html">[^<]*</a></li>', lambda m: m[0] + add, foot, count=1)
        linked += add in foot; write(pre + p.name, s[:i] + foot)
must(linked >= 100, f"footer matched only {linked} pages")

# Doctors pages and the endodontist pages
for path, old, new in (
    ("doctors.html", "<h3>د. محمود عاطف<small", f'<h3><a href="{NEW}.html">د. محمود عاطف</a><small'),
    ("en/doctors.html", "<h3>Dr. Mahmoud Atef<small", f'<h3><a href="{NEW}.html">Dr. Mahmoud Atef</a><small')):
    write(path, once(read(path), old, new, path))
for pre, name, more in (("", "د. محمود عاطف", "مؤهلاته وأسعار الزراعة"), ("en/", "Dr. Mahmoud Atef", "His qualifications and implant prices")):
    path = f"{pre}implant-dentist-6th-of-october.html"; s = read(path)
    add = f'<p><a href="{NEW}.html" {GOLD}>{more}</a></p>'
    if add not in s:
        s, n = re.subn(rf"<h2[^>]*>{re.escape(name)}</h2><p>.*?</p>", lambda m: m[0] + add, s, count=1, flags=re.S)
        must(n == 1, f"{path}: Dr. Mahmoud section not found")
    write(path, s)

# Sitemap and llms.txt
s = read("sitemap.xml")
if NEW not in s:
    rows = re.findall(rf"<url><loc>[^<]*{OLD}\.html</loc>.*?</url>", s, re.S)
    must(len(rows) == 2, "sitemap: Dr. Shada's rows not found")
    write("sitemap.xml", s.replace(rows[1], rows[1] + "\n" + "\n".join(r.replace(OLD, NEW) for r in rows)))
s = read("llms.txt")
if NEW not in s:
    line = next((l for l in s.splitlines() if l.startswith("- Dr. Mahmoud Atef")), None)
    must(line, "llms.txt: Dr. Mahmoud's line not found")
    s = s.replace(line, f"{line.rstrip('.')}. Profile: {SITE}en/{NEW}.html (Arabic: {SITE}{NEW}.html)", 1)
    write("llms.txt", s)

print(f"Dr. Mahmoud's page: footer on {linked} pages, {len(changed)} files changed")

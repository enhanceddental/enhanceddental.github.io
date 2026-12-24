"""24 Dec 2026, owner: "Create page for Dr momen". Adds Dr. Momen Gabr's profile page (AR + EN) and links to it from the
doctors pages, the footer, the endodontist page and the sitemap. Uses only facts already on the site: no portrait, clinic
days or retreatment price, because none are published. The endodontist page stays the page for "endodontist" searches;
this one is for his name. Idempotent; stops the build on a missing anchor."""
import sys, re, json, pathlib, html, urllib.parse

root = pathlib.Path(sys.argv[1])
SITE = "https://enhanceddentalclinic.com/"
OLD, NEW, DAY = "dr-shada-gamal", "dr-momen-gabr", "2026-12-24"
PID = SITE + "#dr-momen-gabr"
GOLD = 'style="color:var(--gold)"'
AAE = ("https://www.aae.org/patients/root-canal-treatment/what-is-a-root-canal/", "American Association of Endodontists – What is a root canal?")
NHS = ("https://www.nhs.uk/conditions/root-canal-treatment/", "NHS – Root canal treatment")
changed = set()


def must(ok, msg):
    if not ok: raise SystemExit("dr momen: " + msg)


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


CRED = [{"@type": "EducationalOccupationalCredential", "credentialCategory": "degree", "name": n,
         "recognizedBy": {"@type": "CollegeOrUniversity", "name": "Ain Shams University"}}
        for n in ("MSc in Endodontics", "PhD in Endodontics")]

PAGES = {
 "": dict(
  title="د. مؤمن جبر | دكتوراه في علاج الجذور – إنهانسد",
  desc="د. مؤمن جبر، أخصائي علاج الجذور بعيادة إنهانسد في 6 أكتوبر: ماجستير ودكتوراه من جامعة عين شمس ومدرس علاج الجذور. حشو العصب من 3,000 جنيه.",
  h1="د. مؤمن جبر، أخصائي علاج الجذور", crumb="د. مؤمن جبر", home="الرئيسية", parent="الأطباء", lang="ar",
  lead="باختصار: د. مؤمن جبر حاصل على الماجستير والدكتوراه في علاج الجذور من جامعة عين شمس، ومدرس علاج الجذور. يتولى حالات حشو العصب وإعادة العلاج في عيادة إنهانسد في 6 أكتوبر، قريبًا من الشيخ زايد.",
  who="جميع أطباء العيادة وتخصصاتهم",
  body=f'''<h2>المؤهلات</h2><ul><li>دكتوراه في علاج الجذور، جامعة عين شمس.</li><li>ماجستير في علاج الجذور، جامعة عين شمس.</li><li>مدرس علاج الجذور.</li></ul>
<h2>الحالات التي يعالجها</h2><ul><li>{a("root-canal-treatment.html", "حشو العصب")} للأسنان الملتهبة أو المتأثرة بتسوس عميق.</li><li>{a("root-canal-retreatment.html", "إعادة علاج العصب")} لسن سبق حشوها وعاد الألم أو الورم.</li><li>القنوات المنحنية أو الضيقة أو المسدودة، خاصة في الضروس.</li><li>الألم الذي يصعب تحديد السن المسببة له.</li></ul>
<h2>نبدأ بسؤال واحد: هل يمكن الحفاظ على السن؟</h2><p>بعد الكشف والأشعة تعرف إن كان علاج العصب مناسبًا لسنك، أو إن كان الخلع هو الخيار الأفضل، وتحصل على خطة وسعر مكتوبين قبل أن تقرر. {a("root-canal-vs-extraction.html", "حشو العصب أم الخلع؟ المقارنة كاملة")}</p>
<h2>الأسعار</h2><div class="table-wrap"><table class="price-table"><thead><tr><th>الخدمة</th><th>السعر</th></tr></thead><tbody><tr><td>الكشف مع الأشعة</td><td>500 جنيه</td></tr><tr><td>{a("root-canal-cost.html", "حشو العصب")}</td><td>من 3,000 جنيه</td></tr></tbody></table></div><p>أسعار ديسمبر 2026. يتحدد السعر النهائي حسب السن وعدد القنوات، ويُكتب لك قبل البدء. التاج بعد العلاج له سعر منفصل.</p>''',
  faq_h="أسئلة شائعة", faq=[
   ("من هو د. مؤمن جبر؟", "أخصائي علاج الجذور في عيادة إنهانسد في 6 أكتوبر، حاصل على الماجستير والدكتوراه من جامعة عين شمس، ومدرس علاج الجذور."),
   ("هل أحتاج إلى تحويل من طبيب آخر؟", "لا. يمكنك الحجز مباشرة. وإذا كان طبيب آخر قد بدأ العلاج فأحضر أي أشعة لديك."),
   ("كيف أحجز مع د. مؤمن جبر؟", "أرسل رسالة على واتساب أو اتصل على 010 33522085 واطلب موعدًا مع د. مؤمن. العيادة في ويست جيت بيزنس هب، الدور الثاني، عيادة 317، وتعمل من السبت إلى الخميس من 2 ظهرًا حتى 10 مساءً، وسنؤكد معك الموعد المتاح."),
  ],
  note="هذه الصفحة معلومات عامة وليست بديلًا عن الكشف. وإن لم تكن متأكدًا، فتواصل معنا.",
  next_h="اقرأ أيضًا", nxt=[("endodontist-6th-of-october.html", "متى تحتاج إلى أخصائي علاج الجذور؟"), ("does-root-canal-hurt.html", "هل حشو العصب مؤلم؟"), ("tooth-nerve-inflammation.html", "أعراض التهاب العصب"), ("root-canal-cost.html", "سعر حشو العصب")],
  date="آخر تحديث: 24 ديسمبر 2026", src_h="مصادر للقراءة", src_p="مصادر مستقلة (بالإنجليزية) لمعلومات عامة عن العلاج، وليست بديلًا عن الكشف.",
  wa="أهلاً، أريد حجز موعد مع د. مؤمن جبر لعلاج العصب", alt="غرفة العلاج في عيادة إنهانسد في 6 أكتوبر",
  person={"name": "د. مؤمن جبر", "alternateName": "Dr. Momen Gabr", "jobTitle": "أخصائي علاج الجذور"}),
 "en/": dict(
  title="Dr. Momen Gabr | Endodontist, PhD | Enhanced",
  desc="Dr. Momen Gabr, endodontist at Enhanced Dental Clinic, 6th of October: MSc and PhD, Ain Shams, lecturer of endodontics. Root canals from EGP 3,000.",
  h1="Dr. Momen Gabr, Endodontist", crumb="Dr. Momen Gabr", home="Home", parent="Doctors", lang="en",
  lead="In short: Dr. Momen Gabr holds an MSc and a PhD in endodontics from Ain Shams University and is a lecturer of endodontics. He treats root canal and retreatment cases at Enhanced Dental Clinic in 6th of October, near Sheikh Zayed.",
  who="All our dentists and what they treat",
  body=f'''<h2>Qualifications</h2><ul><li>PhD in endodontics, Ain Shams University.</li><li>MSc in endodontics, Ain Shams University.</li><li>Lecturer of endodontics.</li></ul>
<h2>Cases he treats</h2><ul><li>{a("root-canal-treatment.html", "Root canal treatment")} for inflamed teeth or deep decay.</li><li>{a("root-canal-retreatment.html", "Root canal retreatment")} when a treated tooth becomes painful or swollen again.</li><li>Curved, narrow or blocked canals, especially in molars.</li><li>Pain where it is not clear which tooth is the cause.</li></ul>
<h2>The first question: can the tooth be saved?</h2><p>After the examination and X-ray you learn whether root canal treatment suits your tooth, or whether extraction is the better choice, and you get the plan and price in writing before you decide. {a("root-canal-vs-extraction.html", "Root canal or extraction: the full comparison")}</p>
<h2>Prices</h2><div class="table-wrap"><table class="price-table"><thead><tr><th>Treatment</th><th>Price</th></tr></thead><tbody><tr><td>Check-up with X-ray</td><td>EGP 500</td></tr><tr><td>{a("root-canal-cost.html", "Root canal treatment")}</td><td>From EGP 3,000</td></tr></tbody></table></div><p>December 2026 prices. The final price depends on the tooth and the number of canals, and is written down before you start. A crown afterwards is priced separately.</p>''',
  faq_h="Common questions", faq=[
   ("Who is Dr. Momen Gabr?", "The endodontist at Enhanced Dental Clinic in 6th of October. He holds an MSc and a PhD from Ain Shams University and is a lecturer of endodontics."),
   ("Do I need a referral?", "No. You can book directly. If another dentist has started treatment, bring any X-rays you have."),
   ("How do I book with Dr. Momen Gabr?", "Message us on WhatsApp or call +20 10 33522085 and ask for Dr. Momen. The clinic is at Westgate Business Hub, 2nd floor, Clinic 317, open Saturday to Thursday, 2 PM to 10 PM. We'll confirm the available time with you."),
  ],
  note="This page is general information and not a substitute for an examination. If unsure, contact us.",
  next_h="Read next", nxt=[("endodontist-6th-of-october.html", "When to see an endodontist"), ("does-root-canal-hurt.html", "Does a root canal hurt?"), ("tooth-nerve-inflammation.html", "Signs of an inflamed tooth nerve"), ("root-canal-cost.html", "Root canal cost")],
  date="Last updated: 24 December 2026", src_h="Sources and further reading", src_p="Independent sources with general information about this treatment. Not a substitute for an examination.",
  wa="Hello, I'd like to book a root canal appointment with Dr. Momen Gabr", alt="Treatment room at Enhanced Dental Clinic, 6th of October",
  person={"name": "Dr. Momen Gabr", "alternateName": "د. مؤمن جبر", "jobTitle": "Endodontist"}),
}

for pre, c in PAGES.items():
    s = read(f"{pre}{OLD}.html"); url = f"{SITE}{pre}{NEW}.html"; up = "../" if pre else ""
    s, n = re.subn(r'<script type="application/ld\+json">.*?</script>\n?', "", s, flags=re.S)
    must(n >= 3, "structured data not found")
    k = s.rfind('<footer class="site-footer"'); foot = s[k:]; s = s[:k].replace(OLD, NEW)
    s = sub1(r"<title>.*?</title>", f"<title>{esc(c['title'])}</title>", s, "title")
    for at, key in (('name="description"', "desc"), ('property="og:title"', "title"), ('property="og:description"', "desc")):
        s = sub1(rf'<meta {at} content="[^"]*">', f'<meta {at} content="{attr(c[key])}">', s, at)
    person = {"@type": "Person", "@id": PID, **c["person"], "honorificSuffix": "MSc, PhD", "url": url,
              "worksFor": {"@id": SITE + "#clinic"}, "alumniOf": {"@type": "CollegeOrUniversity", "name": "Ain Shams University"},
              "hasCredential": CRED, "knowsAbout": ["Endodontics", "Root canal treatment", "Root canal retreatment"]}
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
             f'<h2>{c["src_h"]}</h2><p class="muted">{c["src_p"]}</p><ul>{src_li(*AAE)}{src_li(*NHS)}</ul></div>\n<aside', s, "article")
    img = f"{up}assets/img/clinic-treatment"
    s = sub1(r'<picture>.*?</picture></div>(?=<div class="box">)',
             f'<picture><source type="image/webp" srcset="{img}-480.webp 480w, {img}.webp 1400w" sizes="(max-width: 700px) 50vw, 33vw">'
             f'<img src="{img}.jpg" alt="{attr(c["alt"])}" loading="lazy" decoding="async" width="1400" height="1050"></picture></div>', s, "picture")
    s = sub1(r'(?<=<a class="btn btn-gold" href=")https://wa\.me/201033522085\?text=[^"]*(?=" target="_blank" rel="noopener">(?:(?!</aside>).)*</aside>)',
             "https://wa.me/201033522085?text=" + urllib.parse.quote(c["wa"]), s, "WhatsApp link")
    must(not re.search(r"Shada|شذى", s), "old content left on Dr. Momen's page")
    write(f"{pre}{NEW}.html", s + foot)

# Footer: his name after "our endodontist", on every page
linked = 0
for pre, label, dr in (("", "طبيب علاج العصب", "د. مؤمن جبر"), ("en/", "Our endodontist", "Dr. Momen Gabr")):
    add = f'<li><a href="{NEW}.html">{dr}</a></li>'
    for p in sorted((root / pre).glob("*.html")):
        s = p.read_text(encoding="utf-8"); i = s.rfind('<footer class="site-footer"')
        if i < 0: continue
        foot = s[i:]
        if add not in foot: foot = re.sub(r'<li><a href="endodontist-6th-of-october\.html">[^<]*</a></li>', lambda m: m[0] + add, foot, count=1)
        linked += add in foot; write(pre + p.name, s[:i] + foot)
must(linked >= 100, f"footer matched only {linked} pages")

# Doctors pages and the endodontist pages
for path, old, new in (
    ("doctors.html", "<h3>د. مؤمن جبر<small", f'<h3><a href="{NEW}.html">د. مؤمن جبر</a><small'),
    ("en/doctors.html", "<h3>Dr. Momen Gabr<small", f'<h3><a href="{NEW}.html">Dr. Momen Gabr</a><small')):
    write(path, once(read(path), old, new, path))
for pre, name, more in (("", "د. مؤمن جبر", "مؤهلاته والحالات التي يعالجها"), ("en/", "Dr. Momen Gabr", "His qualifications and the cases he treats")):
    path = f"{pre}endodontist-6th-of-october.html"; s = read(path)
    add = f'<p><a href="{NEW}.html" {GOLD}>{more}</a></p>'
    if add not in s:
        s, n = re.subn(rf"<h2[^>]*>{re.escape(name)}</h2><p>.*?</p>", lambda m: m[0] + add, s, count=1, flags=re.S)
        must(n == 1, f"{path}: Dr. Momen section not found")
    write(path, s)

# Sitemap and llms.txt
s = read("sitemap.xml")
if NEW not in s:
    rows = re.findall(rf"<url><loc>[^<]*{OLD}\.html</loc>.*?</url>", s, re.S)
    must(len(rows) == 2, "sitemap: Dr. Shada's rows not found")
    write("sitemap.xml", s.replace(rows[1], rows[1] + "\n" + "\n".join(r.replace(OLD, NEW) for r in rows)))
s = read("llms.txt")
if NEW not in s:
    line = next((l for l in s.splitlines() if l.startswith("- Dr. Momen Gabr")), None)
    must(line, "llms.txt: Dr. Momen's line not found")
    s = s.replace(line, f"{line.rstrip('.')}. Profile: {SITE}en/{NEW}.html (Arabic: {SITE}{NEW}.html)", 1)
    write("llms.txt", s)

print(f"Dr. Momen's page: footer on {linked} pages, {len(changed)} files changed")

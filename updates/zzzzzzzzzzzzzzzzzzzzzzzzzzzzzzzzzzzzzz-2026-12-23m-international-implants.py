"""23 Dec 2026: a page about dental implants for
patients travelling to Egypt (AR + EN), built from the implant dentist page, linked from the implant,
Gulf and visitor pages, sitemap and llms.txt. Uses only facts and prices already published on the site.
Idempotent; stops the build on a missing anchor."""
import sys, re, json, pathlib, html, urllib.parse

root = pathlib.Path(sys.argv[1])
SITE = "https://enhanceddentalclinic.com/"
OLD, NEW = "implant-dentist-6th-of-october", "dental-implants-egypt-international-patients"
DAY = "2026-12-23"
GOLD = 'style="color:var(--gold)"'
done = 0


def write(p, s):
    global done
    if not p.exists() or p.read_text(encoding="utf-8") != s:
        p.write_text(s, encoding="utf-8"); done += 1


def must(ok, msg):
    if not ok: raise SystemExit("international implants page: " + msg)


PAGES = {
 "": dict(
  title="زراعة الأسنان في مصر للمرضى من الخارج | إنهانسد",
  desc="زراعة الأسنان في مصر للقادمين من السعودية والإمارات والكويت وقطر: عدد الرحلات، فترة الالتئام، الأسعار بالجنيه، ومن يعالجك في عيادة إنهانسد.",
  h1="زراعة الأسنان في مصر للمرضى من الخارج", crumb="المرضى من الخارج",
  lead="باختصار: زراعة الأسنان تحتاج غالبًا رحلتين على الأقل إلى مصر. تُوضع الزرعة في الرحلة الأولى، ويُركّب التاج النهائي عادةً بعد 3 إلى 6 أشهر من الالتئام. في عيادة إنهانسد في 6 أكتوبر تكلفة السن الواحد مع تاج زيركون ألماني من 12,500 إلى 19,500 جنيه، بنفس أسعار المرضى المصريين.",
  who="من يعالجك: د. محمود عاطف، طبيب زراعة الأسنان (ماجستير زراعة الأسنان من جامعة MSA، وضمن فريق التدريس بالجامعة)",
  body=f'''<h2>رحلتان وليست رحلة واحدة</h2><ol><li><b>قبل السفر:</b> أرسل على واتساب صورة أشعة حديثة إن وجدت، والأدوية التي تتناولها، ومواعيد سفرك. نخبرك بما يمكن توقعه، لكن الخطة النهائية تحتاج فحصًا في العيادة.</li><li><b>الرحلة الأولى:</b> فحص وأشعة، ثم خطة وسعر مكتوبان. إذا كانت الزراعة مناسبة لك ووافقت على الخطة، تُوضع الزرعة تحت بنج موضعي.</li><li><b>في بلدك:</b> فترة التئام من 3 إلى 6 أشهر في الغالب، حسب حالتك.</li><li><b>الرحلة الثانية:</b> المقاسات ثم تركيب التاج النهائي. اسألنا عن عدد الأيام المطلوبة قبل حجز الطيران.</li></ol><p>في حالات مناسبة يمكن تركيب سن في وقت أقرب، ولا يتقرر ذلك إلا بعد الفحص والأشعة.</p>
<h2>الأسعار</h2><ul><li>DUAL المصري: 6,000 جنيه للزرعة، أو 12,500 مع تاج الزيركون الألماني.</li><li>Neobiotech IS-III الكوري: 11,000 جنيه للزرعة، أو 17,500 مع التاج.</li><li>ROOTT السويسري: 13,000 جنيه للزرعة، أو 19,500 مع التاج.</li></ul><p>الكشف مع الأشعة 500 جنيه. ترقيع العظم، إذا احتجت إليه، يُحسب منفصلًا. تدفع بالبطاقة، أو نقدًا بالجنيه أو الدولار أو اليورو. <a href="dental-implant-cost.html" {GOLD}>تفاصيل سعر الزراعة</a></p>
<h2>متى لا يستحق الأمر السفر؟</h2><p>إذا كنت تحتاج زرعة واحدة فقط ولا تزور مصر عادةً، فقد تلغي تذاكر الطيران والإقامة لرحلتين فرق السعر. قارن التكلفة كاملة مع طبيب قريب منك. السفر منطقي أكثر إذا كنت تحتاج علاج عدة أسنان، أو تزور مصر بانتظام.</p>
<h2>قبل أن تعود إلى بلدك</h2><ul><li>اطلب نسخة من الأشعة.</li><li>اطلب اسم نظام الزرعة ومقاسها مكتوبين، حتى يستطيع أي طبيب متابعة حالتك.</li><li>اسأل عن تعليمات العناية وعن الأعراض التي تستدعي رؤية طبيب فورًا.</li></ul>''',
  faq=[
   ("كم رحلة أحتاج لزراعة الأسنان في مصر؟", "رحلتان على الأقل في الغالب. تُوضع الزرعة في الأولى، ويُركّب التاج النهائي عادةً بعد 3 إلى 6 أشهر من الالتئام."),
   ("كم تكلفة زراعة سن واحد مع التاج؟", "12,500 جنيه بالنظام المصري DUAL، أو 17,500 بالكوري Neobiotech IS-III، أو 19,500 بالسويسري ROOTT، مع تاج زيركون ألماني. ترقيع العظم يُحسب منفصلًا إذا احتجت إليه."),
   ("هل يدفع المرضى من الخارج أكثر؟", "لا. الأسعار المنشورة واحدة لكل المرضى."),
   ("هل أحصل على خطة نهائية من صورة الأشعة؟", "لا. الأشعة تساعدنا على إخبارك بما يمكن توقعه، لكن الخطة والسعر النهائيين يُكتبان بعد الفحص في العيادة."),
   ("ماذا أفعل إذا حدثت مشكلة بعد عودتي؟", "راسلنا على واتساب وصف ما تشعر به. بعض المشكلات تحتاج فحصًا مباشرًا عند طبيب قريب منك. توجّه إلى طوارئ المستشفى فورًا إذا كان هناك تورم ينتشر أو حرارة عالية أو صعوبة في التنفس أو البلع."),
  ],
  faq_h="أسئلة شائعة", note="هذه الصفحة معلومات عامة وليست بديلًا عن الفحص. طبيبك يحدد ما يناسب حالتك.",
  next_h="اقرأ أيضًا", nxt=[("dental-treatment-egypt-gulf-faq.html", "أسئلة مرضى الخليج"), ("dental-care-for-visitors-to-egypt.html", "علاج الأسنان لزوار مصر"), ("implant-dentist-6th-of-october.html", "د. محمود عاطف، طبيب زراعة الأسنان"), ("korean-vs-swiss-implants.html", "زرعة كورية أم سويسرية؟"), ("bone-grafting-for-implants.html", "ترقيع العظم قبل الزراعة")],
  date="آخر تحديث: 23 ديسمبر 2026", wa="السلام عليكم، أنا من خارج مصر وأريد الاستفسار عن زراعة الأسنان", lang="ar", name="زراعة الأسنان للمرضى من الخارج"),
 "en/": dict(
  title="Dental Implants in Egypt for International Patients",
  desc="Dental implants in Egypt for patients from Saudi Arabia, the UAE, Kuwait, Qatar and beyond: trips, healing time, published prices and who treats you.",
  h1="Dental Implants in Egypt for International Patients", crumb="International Patients",
  lead="In short: dental implants usually need at least two trips to Egypt. The implant is placed on the first trip, and the final crown is usually fitted after 3 to 6 months of healing. At Enhanced Dental Clinic in 6th of October, one tooth with a German zirconia crown costs EGP 12,500 to 19,500, the same price Egyptian patients pay.",
  who="Who treats you: Dr. Mahmoud Atef, implant dentist (master's in implantology, MSA University; Teaching Staff Member at MSA University)",
  body=f'''<h2>Two trips, not one</h2><ol><li><b>Before you travel:</b> send a recent X-ray if you have one, a list of your medicines and your travel dates on WhatsApp. We tell you what to expect, but the final plan needs an examination in the clinic.</li><li><b>First trip:</b> examination and X-ray, then a written plan and price. If an implant suits you and you agree to the plan, it is placed under local anaesthesia.</li><li><b>At home:</b> healing, often 3 to 6 months depending on your case.</li><li><b>Second trip:</b> measurements, then the final crown. Ask us how many days to allow before you book your flight.</li></ol><p>In suitable cases a tooth can be fitted sooner. This is decided only after the examination and X-ray.</p>
<h2>Prices</h2><ul><li>DUAL (Egyptian): EGP 6,000 for the implant, or 12,500 with a German zirconia crown.</li><li>Neobiotech IS-III (Korean): EGP 11,000 for the implant, or 17,500 with the crown.</li><li>ROOTT (Swiss): EGP 13,000 for the implant, or 19,500 with the crown.</li></ul><p>A consultation with X-ray is EGP 500. A bone graft, if you need one, is extra. You can pay by card, or in cash in Egyptian pounds, US dollars or euros. <a href="dental-implant-cost.html" {GOLD}>See implant cost in detail</a></p>
<h2>When the trip is not worth it</h2><p>If you need a single implant and do not normally visit Egypt, flights and accommodation for two trips can cancel out the difference in price. Compare the full cost with a dentist near you. Travelling makes more sense when you need several teeth treated, or already visit Egypt regularly.</p>
<h2>Before you go home</h2><ul><li>Ask for a copy of your X-rays.</li><li>Ask for the name and size of your implant in writing, so any dentist can follow up your case.</li><li>Ask how to look after the implant, and which symptoms mean you should see a dentist straight away.</li></ul>''',
  faq=[
   ("How many trips to Egypt do dental implants need?", "Usually at least two. The implant is placed on the first trip, and the final crown is usually fitted after 3 to 6 months of healing."),
   ("How much does one implant with a crown cost?", "EGP 12,500 with the Egyptian DUAL system, EGP 17,500 with the Korean Neobiotech IS-III or EGP 19,500 with the Swiss ROOTT, including a German zirconia crown. A bone graft, if you need one, is extra."),
   ("Do international patients pay more?", "No. Every patient pays the same published prices."),
   ("Can I get a final plan from my X-ray?", "No. An X-ray helps us tell you what to expect, but the final plan and price are written after an examination in the clinic."),
   ("What if I have a problem after I return home?", "Message us on WhatsApp and describe what you feel. Some problems need a dentist near you to see you in person. Go to a hospital emergency department straight away for spreading swelling, a high fever, or difficulty breathing or swallowing."),
  ],
  faq_h="Common questions", note="This page is general information and not a substitute for an examination. Your dentist confirms what suits your case.",
  next_h="Read next", nxt=[("dental-treatment-egypt-gulf-faq.html", "Questions from Gulf patients"), ("dental-care-for-visitors-to-egypt.html", "Dental care for visitors to Egypt"), ("implant-dentist-6th-of-october.html", "Dr. Mahmoud Atef, implant dentist"), ("korean-vs-swiss-implants.html", "Korean vs Swiss implants"), ("bone-grafting-for-implants.html", "Bone grafting before implants")],
  date="Last updated: 23 December 2026", wa="Hello, I live outside Egypt and would like to ask about dental implants", lang="en", name="Dental implants for international patients"),
}


def sub1(pat, rep, s, what):
    s, n = re.subn(pat, lambda m: rep, s, count=1, flags=re.S)
    must(n == 1, what + " not found")
    return s


def esc(t): return html.escape(t, quote=False).replace("'", "&#x27;")


for pre, c in PAGES.items():
    s = (root / f"{pre}{OLD}.html").read_text(encoding="utf-8")
    url = f"{SITE}{pre}{NEW}.html"
    a = lambda t: html.escape(t, quote=True)
    old_ld = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)]
    art = next((x for x in old_ld if x.get("@type") == "Article"), None)
    crumbs = next((x for x in old_ld if x.get("@type") == "BreadcrumbList"), None)
    must(art and crumbs, "structured data not found")
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", s, flags=re.S).replace(OLD, NEW)
    s = sub1(r"<title>.*?</title>", f"<title>{esc(c['title'])}</title>", s, "title")
    for attr, val in (('name="description"', c["desc"]), ('property="og:title"', c["title"]), ('property="og:description"', c["desc"])):
        s = sub1(rf'<meta {attr} content="[^"]*">', f'<meta {attr} content="{a(val)}">', s, attr)
    art.update(headline=c["h1"], description=c["desc"], datePublished=DAY, dateModified=DAY, mainEntityOfPage=url)
    crumbs["itemListElement"][-1].update(name=c["h1"], item=url)
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": x, "acceptedAnswer": {"@type": "Answer", "text": y}} for x, y in c["faq"]]}
    blocks = "\n".join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in (art, faq_ld, crumbs))
    s = s.replace("</head>", blocks + "</head>", 1)
    s = sub1(r'<span aria-current="page">[^<]*</span>', f'<span aria-current="page">{c["crumb"]}</span>', s, "breadcrumb")
    s = sub1(r'<h1 class="display h1">.*?</h1><p class="lead">.*?</p>', f'<h1 class="display h1">{c["h1"]}</h1><p class="lead">{esc(c["lead"])}</p>', s, "heading")
    m = re.search(r'<div class="prose rv">.*?</div>\s*<aside', s, re.S); must(m, "article not found")
    tail = re.search(r'</time></p>(<h2>.*?</ul>)</div>\s*<aside$', m[0], re.S); must(tail, "sources not found")
    faq = "".join(f"<details><summary>{esc(x)}</summary><p>{esc(y)}</p></details>" for x, y in c["faq"])
    nxt = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in c["nxt"])
    s = s.replace(m[0], f'<div class="prose rv"><p><a href="{OLD}.html" {GOLD}>{esc(c["who"])}</a></p>{c["body"]}'
        f'<h2>{c["faq_h"]}</h2><div class="faq">{faq}</div><p class="note">{c["note"]}</p><h2>{c["next_h"]}</h2><ul>{nxt}</ul>'
        f'<p class="muted" style="margin-top:28px"><time datetime="{DAY}">{c["date"]}</time></p>{tail[1]}</div>\n<aside')
    s = sub1(r'(?<=<a class="btn btn-gold" href=")https://wa\.me/201033522085\?text=[^"]*(?=" target="_blank" rel="noopener">(?:(?!</aside>).)*</aside>)',
             "https://wa.me/201033522085?text=" + urllib.parse.quote(c["wa"]), s, "WhatsApp link")
    write(root / f"{pre}{NEW}.html", s)
    # links in
    for page in ("dental-implants.html", "dental-treatment-egypt-gulf-faq.html", "dental-care-for-visitors-to-egypt.html"):
        p = root / f"{pre}{page}"; t = p.read_text(encoding="utf-8")
        if f'href="{NEW}.html"' in t: continue
        i = t.find('<div class="faq">'); must(i > 0, f"{pre}{page}: FAQ not found")
        i = t.rfind("<h2", 0, i); must(i > 0, f"{pre}{page}: heading not found")
        write(p, t[:i] + f'<p><a href="{NEW}.html" {GOLD}>{c["name"]}</a></p>' + t[i:])

p = root / "sitemap.xml"; s = p.read_text(encoding="utf-8")
if NEW not in s:
    rows = re.findall(rf"<url><loc>[^<]*{OLD}\.html</loc>.*?</url>", s, re.S); must(len(rows) == 2, "sitemap rows not found")
    write(p, s.replace(rows[1], rows[1] + "\n" + "\n".join(re.sub(r"<lastmod>[^<]*", f"<lastmod>{DAY}", r.replace(OLD, NEW)) for r in rows)))
p = root / "llms.txt"; s = p.read_text(encoding="utf-8")
if NEW not in s:
    end = f"{SITE}en/{OLD}.html"; must(s.count(end) == 1, "llms anchor not found")
    write(p, s.replace(end, end + f" Implants for international patients: {SITE}en/{NEW}.html"))
print(f"international implants page: {done} files changed")

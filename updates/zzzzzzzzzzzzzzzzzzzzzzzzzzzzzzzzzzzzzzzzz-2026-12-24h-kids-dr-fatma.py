"""24 Dec 2026: kids' dentistry push. The kids' pages had no footer link and Dr. Fatma Hesham (the clinic's female pediatric
dentist) had no page. Adds her page (AR + EN), footer links site-wide, and fuller kids' pages. Titles and main headings of
the kids' pages are left alone. No prices: none are published for children. Idempotent; stops the build on a missing anchor."""
import sys, re, json, pathlib, html, urllib.parse

root = pathlib.Path(sys.argv[1])
SITE = "https://enhanceddentalclinic.com/"
OLD, NEW, DAY = "dr-shada-gamal", "dr-fatma-hesham", "2026-12-24"
PID = SITE + "#dr-fatma-hesham"
GOLD = 'style="color:var(--gold)"'
FIRST = ("https://www.mouthhealthy.org/life-stages/babies-and-kids/first-dental-visit-for-baby", "ADA MouthHealthy – Your baby's first dental visit")
KNOCKED = ("https://www.nhs.uk/conditions/knocked-out-tooth/", "NHS – Knocked-out tooth")
NHS = ("https://www.nhs.uk/live-well/healthy-teeth-and-gums/taking-care-of-childrens-teeth/", "NHS – Taking care of children's teeth")
changed = set()


def must(ok, msg):
    if not ok: raise SystemExit("kids: " + msg)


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


# 1. Dr. Fatma Hesham's page, built from Dr. Shada's page
PAGES = {
 "": dict(
  title="د. فاطمة هشام | دكتورة أسنان أطفال – إنهانسد",
  desc="د. فاطمة هشام، دكتورة أسنان أطفال في عيادة إنهانسد في 6 أكتوبر، قريب من الشيخ زايد. كشف هادي، حشو السنان اللبنية ووقاية، وزيارة بتمشي على راحة طفلك.",
  h1="د. فاطمة هشام، دكتورة أسنان أطفال", crumb="د. فاطمة هشام", home="الرئيسية", parent="الأطباء", lang="ar",
  lead="باختصار: د. فاطمة هشام هي طبيبة أسنان الأطفال في عيادة إنهانسد في 6 أكتوبر، قريب من الشيخ زايد. بتعرف تتعامل مع الأطفال، وبتشرح للطفل كل خطوة بكلام يفهمه ومن غير استعجال.",
  who="كل دكاترة العيادة وتخصصاتهم",
  body=f'''<h2>بتعالج إيه؟</h2><ul><li><a href="kids-dentistry.html" {GOLD}>كشف ومتابعة أسنان الأطفال</a>، مع نصايح للأهل عن التفريش والأكل.</li><li>حشو السنان اللبنية وعلاجها.</li><li>وقاية من التسوس، علشان المشكلة الصغيرة ماتكبرش.</li></ul>
<h2>بتتعامل إزاي مع الطفل الخايف؟</h2><ul><li>أول زيارة للتعارف والكشف، والطفل بيشوف الكرسي والأدوات من غير ضغط.</li><li>كل خطوة بتتشرح للطفل ببساطة قبل ما تتعمل.</li><li>لو الطفل محتاج أكتر من زيارة علشان يتعود، بنمشي على راحته.</li><li>الأهل بيعرفوا إيه اللي ظهر في الكشف، وإيه اللي محتاج علاج دلوقتي وإيه اللي يتتابع.</li></ul>
<h2>تجيب طفلك إمتى؟</h2><p>مع ظهور أول سنة، وقبل ما يتم سنة من عمره. ولو طفلك أكبر من كده ولسه ماكشفش، ابدأ دلوقتي قبل ما يحس بوجع. ولو فيه وجع، تورم، سنة مكسورة أو بقعة غامقة على السنة، كلّمنا من غير ما تستنى ميعاد المتابعة.</p>
<h2>تحضّر طفلك للزيارة إزاي؟</h2><ul><li>قوله إن الدكتورة هتعد سنانه وتشوفها، من غير تفاصيل كتير.</li><li>بلاش كلمات زي «حقنة» أو «مش هيوجعك».</li><li>اختار وقت يكون فيه نايم كويس وواكل.</li><li>قولنا وإنت بتحجز لو كان عنده تجربة صعبة قبل كده أو أي حالة صحية.</li></ul>''',
  faq_h="أسئلة شائعة", faq=[
   ("مين دكتورة أسنان الأطفال في عيادة إنهانسد؟", "د. فاطمة هشام، طبيبة أسنان أطفال. العيادة في ويست جيت بيزنس هب في 6 أكتوبر، قريب من الشيخ زايد."),
   ("طفلي بيخاف من الدكاترة، هتتعاملوا معاه إزاي؟", "بنبدأ بزيارة تعارف وكشف هادي، ود. فاطمة بتشرحله كل خطوة بكلام يفهمه. ولو محتاج وقت أكتر، بنقسم العلاج على أكتر من زيارة لما الحالة تسمح."),
   ("أحجز إزاي مع د. فاطمة هشام؟", "ابعت على واتساب أو اتصل على 010 33522085 واطلب ميعاد مع د. فاطمة، وقولنا سن الطفل وسبب الزيارة. العيادة في الدور الثاني، عيادة 317، ومفتوحة من السبت للخميس من 2 لـ 10 مساءً، وهنأكد معاك الميعاد المتاح."),
  ],
  note="الصفحة دي معلومات عامة ومش بديل عن الكشف. ولو مش متأكد، كلّمنا.",
  next_h="اقرأ أيضًا", nxt=[("kids-dentistry.html", "أسنان الأطفال في 6 أكتوبر"), ("orthodontics.html", "تقويم الأسنان"), ("is-it-a-dental-emergency.html", "دي طوارئ أسنان ولا تستنى؟"), ("dentist-sheikh-zayed.html", "إزاي توصل لنا من الشيخ زايد")],
  date="آخر تحديث: 24 ديسمبر 2026", src_h="مصادر للقراءة", src_p="مصادر مستقلة (بالإنجليزي) لمعلومات عامة، ومش بديل عن الكشف.",
  wa="أهلاً، عايز أحجز ميعاد لطفلي مع د. فاطمة هشام", alt="د. فاطمة هشام، دكتورة أسنان الأطفال، مع طفلتين في عيادة إنهانسد في 6 أكتوبر",
  cap="د. فاطمة هشام مع اثنين من مرضانا الصغار",
  person={"name": "د. فاطمة هشام", "alternateName": "Dr. Fatma Hesham", "jobTitle": "طبيبة أسنان أطفال"}),
 "en/": dict(
  title="Dr. Fatma Hesham | Pediatric Dentist | Enhanced",
  desc="Dr. Fatma Hesham is the female pediatric dentist at Enhanced Dental Clinic, 6th of October: gentle check-ups, baby-tooth fillings and prevention for kids.",
  h1="Dr. Fatma Hesham, Pediatric Dentist", crumb="Dr. Fatma Hesham", home="Home", parent="Doctors", lang="en",
  lead="In short: Dr. Fatma Hesham is the female pediatric dentist at Enhanced Dental Clinic in 6th of October, near Sheikh Zayed. She knows how to deal with children, and explains each step in words they understand, without rushing.",
  who="All our dentists and what they treat",
  body=f'''<h2>What she treats</h2><ul><li><a href="kids-dentistry.html" {GOLD}>Children&#x27;s check-ups and follow-up</a>, with brushing and diet advice for parents.</li><li>Fillings and treatment for baby teeth.</li><li>Prevention, so small problems don&#x27;t become big ones.</li></ul>
<h2>How she works with a nervous child</h2><ul><li>The first visit is for getting to know each other and a check-up. Your child can look at the chair and instruments with no pressure.</li><li>Each step is explained simply before it happens.</li><li>If your child needs more than one visit to feel comfortable, we go at their pace.</li><li>You hear what the check-up showed, what needs treatment now and what can be watched.</li></ul>
<h2>When to bring your child</h2><p>When the first tooth appears, and before the first birthday. If your child is older and hasn&#x27;t had a check-up yet, start now, before there is pain. For pain, swelling, a broken tooth or a dark spot, contact us without waiting for a routine visit.</p>
<h2>How to prepare your child</h2><ul><li>Say the dentist will count and look at their teeth, without too much detail.</li><li>Avoid words like “needle” or “it won&#x27;t hurt”.</li><li>Pick a time when they are rested and have eaten.</li><li>Tell us when booking about any difficult past visit or medical condition.</li></ul>''',
  faq_h="Common questions", faq=[
   ("Do you have a female pediatric dentist?", "Yes. Dr. Fatma Hesham is the pediatric dentist at Enhanced Dental Clinic, Westgate Business Hub, 6th of October City, near Sheikh Zayed."),
   ("My child is scared of dentists. How do you handle that?", "We start with a get-to-know-you visit and a gentle check-up, and Dr. Fatma explains each step in words your child understands. If more time is needed, treatment is split over several visits where the case allows."),
   ("How do I book with Dr. Fatma Hesham?", "Message us on WhatsApp or call +20 10 33522085, ask for Dr. Fatma, and tell us your child's age and the reason for the visit. The clinic is on the 2nd floor, Clinic 317, open Saturday to Thursday, 2 PM to 10 PM. We'll confirm the available time with you."),
  ],
  note="This page is general information and not a substitute for an examination. If unsure, contact us.",
  next_h="Read next", nxt=[("kids-dentistry.html", "Kids' dentistry in 6th of October"), ("orthodontics.html", "Braces and orthodontics"), ("is-it-a-dental-emergency.html", "Is it a dental emergency?"), ("dentist-sheikh-zayed.html", "Getting here from Sheikh Zayed")],
  date="Last updated: 24 December 2026", src_h="Sources and further reading", src_p="Independent sources with general information. Not a substitute for an examination.",
  wa="Hello, I'd like to book an appointment for my child with Dr. Fatma Hesham", alt="Dr. Fatma Hesham, pediatric dentist, with two young patients at Enhanced Dental Clinic, 6th of October",
  cap="Dr. Fatma Hesham with two of our young patients",
  person={"name": "Dr. Fatma Hesham", "alternateName": "د. فاطمة هشام", "jobTitle": "Pediatric dentist"}),
}

for pre, c in PAGES.items():
    s = read(f"{pre}{OLD}.html"); url = f"{SITE}{pre}{NEW}.html"; up = "../" if pre else ""
    s, n = re.subn(r'<script type="application/ld\+json">.*?</script>\n?', "", s, flags=re.S)
    must(n >= 3, "structured data not found")
    k = s.rfind('<footer class="site-footer"'); foot = s[k:]; s = s[:k].replace(OLD, NEW)
    s = sub1(r"<title>.*?</title>", f"<title>{esc(c['title'])}</title>", s, "title")
    for at, key in (('name="description"', "desc"), ('property="og:title"', "title"), ('property="og:description"', "desc")):
        s = sub1(rf'<meta {at} content="[^"]*">', f'<meta {at} content="{attr(c[key])}">', s, at)
    img = f"{up}assets/img/kids-dentist-dr-fatma-hesham"
    person = {"@type": "Person", "@id": PID, **c["person"], "gender": "Female", "url": url, "image": SITE + "assets/img/kids-dentist-dr-fatma-hesham.jpg",
              "worksFor": {"@id": SITE + "#clinic"}, "knowsAbout": ["Pediatric dentistry", "Kids dentistry", "Baby teeth", "Tooth decay prevention"]}
    crumbs = [(c["home"], SITE + pre), (c["parent"], f"{SITE}{pre}doctors.html"), (c["crumb"], url)]
    ctx = {"@context": "https://schema.org"}
    s = s.replace("</head>", "\n".join(map(ldjson, [
        {**ctx, "@type": "ProfilePage", "url": url, "name": c["h1"], "inLanguage": c["lang"], "dateCreated": DAY,
         "dateModified": DAY, "isPartOf": {"@id": SITE + "#website"}, "mainEntity": person},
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
             f'<h2>{c["src_h"]}</h2><p class="muted">{c["src_p"]}</p><ul>{src_li(*FIRST)}{src_li(*NHS)}</ul></div>\n<aside', s, "article")
    s = sub1(r'<picture>.*?</picture></div>(?=<div class="box">)',
             f'<picture><source type="image/webp" srcset="{img}-480.webp 480w, {img}.webp 800w" sizes="(max-width: 700px) 50vw, 33vw">'
             f'<img src="{img}.jpg" alt="{attr(c["alt"])}" loading="lazy" decoding="async" width="800" height="1000"></picture></div>'
             f'<p class="muted" style="font-size:.8rem;margin:8px 2px 0">{c["cap"]}</p>', s, "picture")
    s = sub1(r'(?<=<a class="btn btn-gold" href=")https://wa\.me/201033522085\?text=[^"]*(?=" target="_blank" rel="noopener">(?:(?!</aside>).)*</aside>)',
             "https://wa.me/201033522085?text=" + urllib.parse.quote(c["wa"]), s, "WhatsApp link")
    must(not re.search(r"Shada|شذى", s), "old content left on Dr. Fatma's page")
    write(f"{pre}{NEW}.html", s + foot)

# 2. Footer links site-wide
linked = 0
for pre, crowns, kids, dr in (("", "طربوش الأسنان", "أسنان الأطفال", "د. فاطمة هشام"), ("en/", "Dental Crowns", "Kids&#x27; Dentistry", "Dr. Fatma Hesham")):
    old = f'<li><a href="dental-crowns.html">{crowns}</a></li>'
    add = f'<li><a href="kids-dentistry.html">{kids}</a></li><li><a href="{NEW}.html">{dr}</a></li>'
    for p in sorted((root / pre).glob("*.html")):
        s = p.read_text(encoding="utf-8"); i = s.rfind('<footer class="site-footer"')
        if i < 0: continue
        foot = s[i:]
        if add not in foot: foot = foot.replace(old, old + add, 1)
        linked += add in foot; write(pre + p.name, s[:i] + foot)
must(linked >= 100, f"footer matched only {linked} pages")


# 3. Kids' pages
def add_faq(s, items, what):
    for x, y in reversed(items):
        if f"<summary>{esc(x)}</summary>" in s: continue
        i = s.find('<div class="faq">'); mark = '"@type": "FAQPage", "mainEntity": ['; k = s.find(mark)
        must(i > 0 and k > 0, f"{what}: FAQ not found")
        item = json.dumps({"@type": "Question", "name": x, "acceptedAnswer": {"@type": "Answer", "text": y}}, ensure_ascii=False) + ", "
        for pos, t in sorted([(i + 17, f"<details><summary>{esc(x)}</summary><p>{esc(y)}</p></details>"), (k + len(mark), item)], reverse=True):
            s = s[:pos] + t + s[pos:]
    return s


KIDS = {
 "kids-dentistry.html": dict(
  desc="دكتورة أسنان أطفال في 6 أكتوبر قرب الشيخ زايد: د. فاطمة هشام في عيادة إنهانسد. كشف هادي، حشو وعلاج السنان اللبنية، ووقاية، وزيارة بتمشي على راحة طفلك.",
  lead="دكتورة أسنان أطفال بتعرف تتعامل مع الأطفال: د. فاطمة هشام بتشرح كل خطوة ببساطة، وبتمشي على راحة طفلك، في عيادة إنهانسد في 6 أكتوبر.",
  who="الطبيب المعالج: د. فاطمة هشام، طبيبة أسنان أطفال", who_new="الطبيبة المعالجة: د. فاطمة هشام، طبيبة أسنان أطفال",
  at="<h2>بنقدّم إيه؟</h2>",
  top=f'''<h2>دكتورة أسنان أطفال في 6 أكتوبر</h2><p><a href="{NEW}.html" {GOLD}>د. فاطمة هشام</a> هي طبيبة أسنان الأطفال في العيادة. بتبدأ بالتعارف قبل الكشف، وبتشرح للطفل اللي هيحصل بكلام يفهمه، ومابتستعجلش أي خطوة. ولو طفلك خايف أو عنده تجربة صعبة قبل كده، قولنا وإنت بتحجز.</p>''',
  at2="<h2>إزاي نحمي سنان طفلك من التسوس؟</h2>",
  mid='''<h2 id="baby-teeth-treatment">علاج السنان اللبنية بيتحدد إزاي؟</h2><ul><li><strong>تسوس صغير:</strong> غالبًا حشو بسيط.</li><li><strong>تسوس عميق أو وجع:</strong> كشف وأشعة لو محتاج، علشان نعرف العصب اتأثر ولا لأ، وبعدها نحدد لو السنة تتعالج ولا الأفضل تتخلع.</li><li><strong>سنة لبنية اتخلعت بدري:</strong> بنتابع المكان، لأن السنان اللي جنبها ممكن تميل، وبعض الأطفال بيحتاجوا حافظ مسافة.</li></ul><h2 id="knocked-tooth">سنة طفلك اتكسرت أو وقعت من خبطة؟</h2><ul><li><strong>سنة لبنية وقعت كلها:</strong> ماترجعهاش مكانها، لأن ده ممكن يأذي السنة الدايمة اللي تحتها. كلّمنا علشان نكشف عليه.</li><li><strong>سنة دايمة وقعت كلها:</strong> امسكها من التاج مش من الجدر. لو متسخة، اشطفها بلبن بسرعة، وحاول ترجعها مكانها، ولو ماعرفتش حطها في لبن. الوقت مهم جدًا: روح لدكتور أسنان أو طوارئ فورًا.</li><li><strong>لو فيه إغماء، قيء، خبطة في الراس أو نزيف مش بيقف:</strong> روح طوارئ المستشفى الأول.</li></ul>''',
  faq=[("عندكم دكتورة أسنان أطفال في 6 أكتوبر؟", "أيوه. د. فاطمة هشام، طبيبة أسنان أطفال في عيادة إنهانسد في ويست جيت بيزنس هب، الحي الأول، 6 أكتوبر. بتعرف تتعامل مع الأطفال وبتشرحلهم كل خطوة بهدوء."),
       ("أحضّر طفلي إزاي لأول زيارة؟", "قوله إن الدكتورة هتعد سنانه وتشوفها، وبلاش كلمات زي «حقنة» أو «مش هيوجعك». واختار وقت يكون فيه نايم كويس وواكل.")],
  src="NHS – Taking care of children&#x27;s teeth</a></li>"),
 "en/kids-dentistry.html": dict(
  desc="Pediatric dentist in 6th of October near Sheikh Zayed: Dr. Fatma Hesham treats children gently, with check-ups, baby-tooth fillings and prevention.",
  lead="Our female pediatric dentist, Dr. Fatma Hesham, knows how to deal with children. She explains every step simply and goes at your child's pace, at Enhanced Dental Clinic in 6th of October.",
  who="Who treats you: Dr. Fatma Hesham, pediatric dentist", who_new="Who treats your child: Dr. Fatma Hesham, pediatric dentist",
  at="<h2>What we offer</h2>",
  top=f'''<h2>A female pediatric dentist in 6th of October</h2><p><a href="{NEW}.html" {GOLD}>Dr. Fatma Hesham</a> is the clinic&#x27;s pediatric dentist. She gets to know your child before the check-up, explains what will happen in words they understand, and doesn&#x27;t rush a step. If your child is nervous or has had a difficult visit before, tell us when you book.</p>''',
  at2="<h2>What happens at the first visit?</h2>",
  mid='''<h2 id="baby-teeth-treatment">How treatment for baby teeth is decided</h2><ul><li><strong>Small decay:</strong> usually a simple filling.</li><li><strong>Deep decay or pain:</strong> a check-up, with an X-ray if needed, shows whether the nerve is affected. Then we decide whether to treat the tooth or whether removing it is better.</li><li><strong>A baby tooth lost early:</strong> we watch the gap, because neighbouring teeth can tilt into it. Some children need a space maintainer.</li></ul><h2 id="knocked-tooth">Broken or knocked-out tooth?</h2><ul><li><strong>A baby tooth knocked out:</strong> don&#x27;t put it back, as this can harm the permanent tooth underneath. Contact us so we can check your child.</li><li><strong>A permanent tooth knocked out:</strong> hold it by the crown, not the root. If it is dirty, rinse it briefly in milk, and try to put it back in place. If you can&#x27;t, keep it in milk. Time matters: go to a dentist or emergency department immediately.</li><li><strong>Fainting, vomiting, a head injury or bleeding that won&#x27;t stop:</strong> go to a hospital emergency department first.</li></ul>''',
  faq=[("Do you have a female pediatric dentist in 6th of October?", "Yes. Dr. Fatma Hesham is the pediatric dentist at Enhanced Dental Clinic, Westgate Business Hub, 1st District, 6th of October City. She knows how to deal with children and explains each step calmly."),
       ("How do I prepare my child for the first visit?", "Say the dentist will count and look at their teeth, and avoid words like “needle” or “it won't hurt”. Pick a time when your child is rested and has eaten."),
       ("We live in Sheikh Zayed. Is the clinic close?", "Yes. The clinic is at Westgate Business Hub in the 1st District of 6th of October, a short drive from Sheikh Zayed, and is open Saturday to Thursday, 2 PM to 10 PM.")],
  src="NHS – Taking care of children&#x27;s teeth</a></li>"),
}
for path, e in KIDS.items():
    s = o = read(path)
    d = re.search(r'<meta name="description" content="([^"]*)">', s); must(d, "description not found")
    s = s.replace(d[1], attr(e["desc"]))
    s = sub1(r'(?<=</h1>)<p class="lead">.*?</p>', f'<p class="lead">{esc(e["lead"])}</p>', s, "lead")
    s = once(s, f'<a href="doctors.html" {GOLD}>{e["who"]}</a>', f'<a href="{NEW}.html" {GOLD}>{e["who_new"]}</a>', path)
    s = s.replace(f"<li>{e['who']}</li>", f"<li>{e['who_new']}</li>")
    s = once(s, e["at"], e["top"] + e["at"], path)
    s = once(s, e["at2"], e["mid"] + e["at2"], path)
    s = add_faq(s, e["faq"], path)
    s = once(s, e["src"], e["src"] + src_li(*FIRST) + src_li(*KNOCKED), path)
    if s != o:
        s = re.sub(r'"dateModified": "2026-1[12]-\d\d"', f'"dateModified": "{DAY}"', s)
        s = re.sub(r'<time datetime="2026-1[12]-\d\d">([^<]*?)\d+ (?:(نوفمبر|ديسمبر)|(?:November|December)) 2026',
                   lambda m: f'<time datetime="{DAY}">{m[1]}24 {"ديسمبر" if m[2] else "December"} 2026', s)
    write(path, s)

# 4. Links from the 6th of October page and the doctors page
for path, old, new in (
    ("dentist-6th-of-october.html", '<a href="kids-dentistry.html">أسنان الأطفال</a> –', '<a href="kids-dentistry.html">دكتور أسنان أطفال في 6 أكتوبر</a> –'),
    ("en/dentist-6th-of-october.html", '<a href="kids-dentistry.html">Children&#x27;s Dentistry</a> –', '<a href="kids-dentistry.html">Pediatric dentist in 6th of October</a> –'),
    ("doctors.html", "<h3>د. فاطمة هشام<small", f'<h3><a href="{NEW}.html">د. فاطمة هشام</a><small'),
    ("en/doctors.html", "<h3>Dr. Fatma Hesham<small", f'<h3><a href="{NEW}.html">Dr. Fatma Hesham</a><small')):
    write(path, once(read(path), old, new, path))

# 5. Sitemap and llms.txt
s = read("sitemap.xml")
if NEW not in s:
    rows = re.findall(rf"<url><loc>[^<]*{OLD}\.html</loc>.*?</url>", s, re.S)
    must(len(rows) == 2, "sitemap: Dr. Shada's rows not found")
    write("sitemap.xml", s.replace(rows[1], rows[1] + "\n" + "\n".join(r.replace(OLD, NEW) for r in rows)))
s = read("llms.txt")
s = once(s, "- Dr. Fatma Hesham: Pediatric dentist\n", f"- Dr. Fatma Hesham: Pediatric dentist (female), treats children at the clinic: {SITE}en/{NEW}.html (Arabic: {SITE}{NEW}.html)\n", "llms.txt")
line = next((l for l in s.splitlines() if l.startswith("- [Children's Dentistry](")), None)
must(line, "llms.txt: children's line not found")
if "Dr. Fatma" not in line: s = s.replace(line, line + " With Dr. Fatma Hesham, a female pediatric dentist, in 6th of October City near Sheikh Zayed.", 1)
write("llms.txt", s)

print(f"kids' dentistry: footer on {linked} pages, {len(changed)} files changed")

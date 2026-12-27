"""Dr. Ahmed, 28 Dec 2026: "I want to be the best dental clinic for implants and root canal".
The pages that rank for 6th of October and Sheikh Zayed (Everest, Professors, Capital, Smart, Damas) answered some questions better than ours:
how long each stage takes, diabetes and blood thinners, MRI, success rate, pregnancy and laser. Those answers are added to the existing pages, with
sources. "Does a root canal hurt" uses the words people type and shows how pain falls. On every implant and root canal page the WhatsApp message
and the booking form now open with the treatment already named. No price changes. Idempotent; stops the build on a missing anchor."""
import sys, re, json, html, pathlib, urllib.parse

sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from guide_page_lib import Release, UI, CSS, a, table

r = Release(sys.argv[1], "patient-answers", "2026-12-28")
DATE = {"": "28 ديسمبر 2026", "en/": "28 December 2026"}
MARK = "<!--patient-answers-->"

CUH = ("https://www.cuh.nhs.uk/patient-information/insertion-of-dental-implants/", "Cambridge University Hospitals NHS – Insertion of dental implants")
DIAB = ("https://pmc.ncbi.nlm.nih.gov/articles/PMC11759002/", "Success rates of dental implants in patients with diabetes: a systematic review")
THIN = ("https://sdcep.org.uk/published-guidance/anticoagulants-and-antiplatelets/", "SDCEP – Dental patients taking anticoagulants or antiplatelet drugs")
MRI = ("https://pmc.ncbi.nlm.nih.gov/articles/PMC6369045/", "Titanium implants and MRI: a review of safety and image quality")
NHSRC = ("https://www.nhs.uk/tests-and-treatments/root-canal-treatment/what-happens/", "NHS – What happens during root canal treatment")
LEEDS = ("https://www.leedsth.nhs.uk/patients/resources/understanding-your-endodontic-root-canal-treatment/", "Leeds Teaching Hospitals NHS – Understanding your root canal treatment")
PREG = ("https://www.ada.org/resources/ada-library/oral-health-topics/pregnancy", "American Dental Association – Pregnancy")
LASER = ("https://www.aae.org/wp-content/uploads/2019/10/UseOfLasersInDentistry_PositionStatement_v1.pdf", "American Association of Endodontists – Use of lasers in dentistry")
PAIN = ("https://pubmed.ncbi.nlm.nih.gov/21419285/", "Pain before, during and after root canal treatment: a systematic review")

LASER_FAQ = {"": ("حشو العصب بالليزر أحسن؟", "مش بالضرورة. التنضيف الأساسي للقنوات بيتعمل بالأدوات ومحاليل التعقيم. الليزر ممكن يساعد في التعقيم، لكن جمعية أخصائيي علاج الجذور الأمريكية بتقول إن تأثيره على نتيجة العلاج النهائية لسه مش معروف. الأهم إن كل القنوات تتلاقي وتتنضف، والسن يتقفل كويس."),
             "en/": ("Is a laser root canal better?", "Not necessarily. The main cleaning is done with instruments and disinfecting solutions. A laser may help with disinfection, but the American Association of Endodontists says its effect on the final result is not yet known. What matters more is that every canal is found and cleaned, and the tooth is sealed well.")}

EDIT = {
 "dental-implants": dict(
  swap=[("<h2>المراحل</h2><ol><li>تركيب الزرعة تحت تخدير موضعي.</li><li>فترة التئام لحد ما الزرعة تثبت في العظم.</li><li>تركيب التركيبة النهائية بلون مناسب لباقي سنانك.</li></ol>",
   "<h2 id=\"stages\">المراحل، وكل مرحلة بتاخد قد إيه</h2>" + table(("المرحلة", "بيحصل إيه", "المدة"), (
     ("الكشف", "كشف وأشعة، وخطة وسعر مكتوبين", "زيارة واحدة"),
     ("الزرعة", "تركيبها تحت بنج موضعي", "حوالي نص ساعة للزرعة الواحدة، وأكتر لو فيه ترقيع أو كذا زرعة"),
     ("الراحة", "كمادات وأكل طري، ومتابعة الجرح", "فضّي باقي اليوم، وممكن يوم زيادة حسب شغلك"),
     ("الالتئام", "العظم بيثبت حوالين الزرعة", "غالبًا من 3 لـ 6 شهور"),
     ("التاج", "المقاسات واللون، وبعدها التركيب وضبط العضة", "زيارتين قصيرين غالبًا")))
   + "<p>مدة تركيب الزرعة رقم عام من مستشفيات كامبريدج الجامعية. مدة حالتك بتتكتب في خطتك بعد الأشعة.</p>")],
  blocks=[("<h2 id=\"stages\">", "<h2 id=\"health\">عندك سكر أو ضغط أو بتاخد سيولة؟</h2><p>في أغلب الحالات ده مش معناه إن الزراعة ممنوعة، بس لازم نعرف قبلها:</p>"
   + table(("حالتك", "المهم قبل الزراعة"), (
     ("سكر", "هات آخر تحليل سكر تراكمي. في مراجعة للأبحاث، نسبة بقاء الزرعات كانت قريبة من غير مرضى السكر لما التراكمي أقل من 8%، والسكر الأعلى زوّد مشاكل اللثة والعظم حوالين الزرعة."),
     ("أدوية سيولة", "متوقفش الدوا من نفسك أبدًا. قول لنا اسمه وجرعته، والقرار بيتاخد مع الدكتور اللي كاتبه ليك."),
     ("ضغط أو قلب", "خد علاجك في ميعاده، وهات قايمة أدويتك. لو الضغط مش منتظم أو حصل تعب قريب، راجع دكتورك الأول."),
     ("أدوية هشاشة أو أورام", "قول لنا قبل أي جراحة، حتى لو كنت وقفتها. بعضها محتاج تقييم خاص."),
     ("تدخين", "بيزوّد احتمال فشل الزرعة. الأحسن تبطّل قبلها وطول فترة الالتئام.")))
   + "<p>ابعت قايمة أدويتك وآخر تحاليلك مع رسالة الحجز، علشان نبقى جاهزين ليك.</p>")],
  faq=[("ينفع أعمل أشعة رنين مغناطيسي وأنا عندي زرعة أسنان؟", "غالبًا أيوه. الزرعات من التيتانيوم، والأبحاث بتقول إنه مش بيتأثر بمجال الرنين، لكن المعدن ممكن يشوّش الصورة لو الأشعة على الوش أو الفك. قول لفني الأشعة قبلها إن عندك زرعة أو تركيبات.")],
  sources=[CUH, DIAB, THIN, MRI]),
 "en/dental-implants": dict(
  swap=[("<h2>The stages</h2><ol><li>Placing the implant under local anaesthesia.</li><li>A healing period while the implant bonds with the bone.</li><li>Fitting the final crown, matched to your other teeth.</li></ol>",
   "<h2 id=\"stages\">The stages, and how long each takes</h2>" + table(("Stage", "What happens", "How long"), (
     ("Check-up", "Examination, X-ray, written plan and price", "One visit"),
     ("The implant", "Placed under local anaesthetic", "About half an hour for one implant, longer with a graft or several implants"),
     ("Rest", "Cold compress, soft food, and a healing check", "Keep the rest of the day free, and perhaps one more depending on your job"),
     ("Healing", "The bone fixes around the implant", "Usually 3 to 6 months"),
     ("The crown", "Impressions and shade, then fitting and bite adjustment", "Usually two short visits")))
   + "<p>The time to place an implant is a general figure from Cambridge University Hospitals. Your own timeline is written in your plan after the X-ray.</p>")],
  blocks=[("<h2 id=\"stages\">", "<h2 id=\"health\">Diabetes, blood pressure or blood thinners?</h2><p>In most cases these don't rule out an implant, but we need to know first:</p>"
   + table(("Your situation", "What matters before an implant"), (
     ("Diabetes", "Bring your latest HbA1c result. In a review of studies, implants survived about as well as in people without diabetes when HbA1c was below 8%. Higher levels brought more gum and bone problems around the implant."),
     ("Blood thinners", "Never stop the medicine on your own. Tell us its name and dose, and the decision is made with the doctor who prescribed it."),
     ("Blood pressure or heart", "Take your medicine on time and bring your list. If your pressure is unstable or you were ill recently, see your doctor first."),
     ("Osteoporosis or cancer medicines", "Tell us before any surgery, even if you have stopped them. Some need a special assessment."),
     ("Smoking", "It raises the chance that an implant fails. It is best to stop before surgery and throughout healing.")))
   + "<p>Send your medicine list and latest test results with your booking message, so we are ready for you.</p>")],
  faq=[("Can I have an MRI scan with a dental implant?", "Usually, yes. Implants are made of titanium, which research says is not affected by the MRI field, but metal can blur the picture if the scan is of the face or jaw. Tell the scan team beforehand that you have an implant or crowns.")],
  sources=[CUH, DIAB, THIN, MRI]),
 "root-canal-treatment": dict(
  h1=("حشو العصب", "حشو العصب في 6 أكتوبر"),
  swap=[("<h2>خطوات العلاج</h2><ol><li>أشعة نأكد بيها التشخيص.</li><li>بنج موضعي، وبعدها تنضيف القنوات وتشكيلها.</li><li>حشو القنوات وترميم السنة، وغالبًا تلبيسة تحميها.</li></ol>",
   "<h2 id=\"steps\">خطوات حشو العصب</h2><ol><li>كشف وأشعة نعرف بيهم السن المسؤول، وهل ينفع يتنقذ.</li><li>بنج موضعي، وبنتأكد إن السن نمّل قبل ما نبدأ.</li><li>العازل المطاطي حوالين السن.</li>"
   "<li>فتحة صغيرة في السن، ونشيل العصب الملتهب أو الميت.</li><li>قياس القنوات وتنضيفها وتشكيلها وتعقيمها.</li><li>قفل القنوات، وبعدها حشو مؤقت أو نهائي.</li><li>تاج يحمي السن، غالبًا للضروس الخلفية.</li></ol>"
   "<p>الجلسة ممكن تاخد من ساعة لساعتين، والضروس أطول من الأسنان الأمامية.</p>"),
   ("بيختلف حسب السن وعدد القنوات. الأسنان الأمامية غالبًا أسرع من الضروس، والطبيب بيقولك المدة المتوقعة بعد الأشعة.", "الجلسة ممكن تاخد من ساعة لساعتين. الأسنان الأمامية غالبًا أسرع من الضروس، والطبيب بيقولك المدة المتوقعة بعد الأشعة.")],
  faq=[("نسبة نجاح حشو العصب كام؟", "مستشفيات ليدز الجامعية في بريطانيا بتقول حوالي 96% لو مفيش التهاب عند طرف الجذر، وحوالي 85% لو الالتهاب موجود. دي أرقام عامة مش وعد لحالتك. بنقولك المتوقع لسنتك بعد الأشعة، وعلاجها بدري بيفرق."),
       ("ينفع أعمل حشو عصب وأنا حامل؟", "أيوه في أغلب الحالات. جمعية أطباء الأسنان الأمريكية بتقول إن حشو العصب والبنج الموضعي وأشعة الأسنان آمنين في الحمل، والتأجيل ممكن يكبّر المشكلة. قولي لنا إنك حامل وفي أنهي شهر، ولو حملك فيه متابعة خاصة اسألي دكتورك."), LASER_FAQ[""]],
  sources=[NHSRC, LEEDS, PREG, LASER]),
 "en/root-canal-treatment": dict(
  h1=("Root Canal Treatment", "Root Canal Treatment in 6th of October"),
  swap=[("<h2>The treatment</h2><ol><li>X-ray to confirm the diagnosis.</li><li>Local anaesthesia, then cleaning and shaping the canals.</li><li>Sealing the canals and restoring the tooth, often with a crown for strength.</li></ol>",
   "<h2 id=\"steps\">Root canal treatment step by step</h2><ol><li>Examination and X-ray, to find the tooth responsible and see whether it can be saved.</li><li>Local anaesthetic, and we check the tooth is numb before we start.</li><li>The rubber dam goes around the tooth.</li>"
   "<li>A small opening in the tooth, and the inflamed or dead nerve is removed.</li><li>The canals are measured, cleaned, shaped and disinfected.</li><li>The canals are sealed, then a temporary or final filling is placed.</li><li>A crown to protect the tooth, usually for back teeth.</li></ol>"
   "<p>A visit can take one to two hours, and molars take longer than front teeth.</p>"),
   ("It depends on the tooth and number of canals. Front teeth are usually quicker than molars, and your dentist tells you the expected time after the X-ray.", "A visit can take one to two hours. Front teeth are usually quicker than molars, and your dentist tells you the expected time after the X-ray.")],
  faq=[("What is the success rate of a root canal?", "Leeds Teaching Hospitals in the UK give about 96% when there is no inflammation at the tip of the root, and about 85% when there is. These are general figures, not a promise for your tooth. We tell you what to expect after the X-ray, and treating it early helps."),
       ("Can I have a root canal while pregnant?", "In most cases, yes. The American Dental Association says root canals, local anaesthetic and dental X-rays are safe during pregnancy, and that delaying can make the problem worse. Tell us you are pregnant and which month, and ask your doctor first if your pregnancy needs special care."), LASER_FAQ["en/"]],
  sources=[NHSRC, LEEDS, PREG, LASER]),
 "does-root-canal-hurt": dict(
  every=("علاج العصب بيوجع؟", "هل حشو العصب مؤلم؟"),
  blocks=[("<h2>أثناء العلاج</h2>", "<h2 id=\"numbers\">الألم بيقل إزاي؟ الأرقام</h2><p>مراجعة علمية جمعت دراسات عن الألم قبل حشو العصب وبعده، ودي نسبة المرضى اللي كان عندهم ألم:</p>"
   + table(("الوقت", "عندهم ألم", "شدته من 100"), (("قبل العلاج", "81%", "54"), ("بعد يوم", "40%", "24"), ("بعد أسبوع", "11%", "5")))
   + "<p>يعني أغلب الألم بيكون قبل العلاج، وبيقل بعده يوم بعد يوم. دي متوسطات، وحالتك ممكن تختلف. ولو محتاج بنج زيادة وقت الجلسة، ده شائع: قول لنا ونزوّده.</p>")],
  faq=[], sources=[PAIN]),
 "en/does-root-canal-hurt": dict(
  blocks=[("<h2>During the treatment</h2>", "<h2 id=\"numbers\">How the pain falls, in numbers</h2><p>A scientific review pooled studies of pain before and after root canal treatment. This is the share of patients who had pain:</p>"
   + table(("When", "Had pain", "How strong, out of 100"), (("Before treatment", "81%", "54"), ("After one day", "40%", "24"), ("After one week", "11%", "5")))
   + "<p>So most of the pain comes before treatment, and it eases day by day afterwards. These are averages and your case may differ. Needing extra anaesthetic during the visit is common: tell us and we add more.</p>")],
  faq=[], sources=[PAIN]),
 "root-canal-cost": dict(blocks=[], sources=[LASER], faq=[("حشو العصب بالليزر بكام؟", "السعر عندنا بيبدأ من 3,000 جنيه لحشو العصب نفسه حسب السن وعدد القنوات، ومفيش سعر منفصل لليزر. الليزر أداة ممكن تساعد في التعقيم، مش علاج مختلف، وفايدته في النتيجة النهائية لسه مش مؤكدة علميًا. لو عيادة عرضته عليك بسعر أعلى، اسأل هيضيف إيه لحالتك.")]),
 "en/root-canal-cost": dict(blocks=[], sources=[LASER], faq=[("How much is a laser root canal?", "Our price starts at EGP 3,000 for the root canal itself, by tooth and number of canals, and we list no separate laser price. A laser is a tool that may help with disinfection, not a different treatment, and its benefit to the final result is not yet proven. If a clinic offers it at a higher price, ask what it adds in your case.")]),
 "implant-dentist-6th-of-october": dict(h1=("دكتور زراعة أسنان", "دكتور زراعة أسنان في 6 أكتوبر"), blocks=[], sources=[DIAB, THIN], faq=[("عندي سكر أو باخد أدوية سيولة، ينفع أزرع؟", "غالبًا أيوه لو حالتك منتظمة. هات آخر تحليل سكر تراكمي وقايمة أدويتك، ومتوقفش دوا السيولة من نفسك. القرار بيتاخد بعد الكشف ومع دكتورك المعالج لو محتاجين.")]),
 "en/implant-dentist-6th-of-october": dict(h1=("Implant Dentist", "Implant Dentist in 6th of October"), blocks=[], sources=[DIAB, THIN], faq=[("I have diabetes or take blood thinners. Can I have an implant?", "Usually, if your condition is stable. Bring your latest HbA1c result and your medicine list, and never stop a blood thinner on your own. The decision is made after the examination, with your own doctor if needed.")]),
 "endodontist-6th-of-october": dict(h1=("أخصائي علاج جذور", "أخصائي علاج جذور في 6 أكتوبر"), blocks=[], sources=[LEEDS], faq=[("أجيب معايا إيه في أول زيارة؟", "أي أشعة قديمة للسن، وقايمة أدويتك، واسم أي دوا أو بنج عندك حساسية منه. ولو دكتور تاني بدأ العلاج، قول لنا إمتى وعمل إيه. وافتكر أسئلة زي: الألم بييجي إمتى، ومع السخن ولا الساقع ولا العض؟")]),
 "en/endodontist-6th-of-october": dict(blocks=[], sources=[LEEDS], faq=[("What should I bring to the first visit?", "Any old X-rays of the tooth, a list of your medicines, and the name of any medicine or anaesthetic you are allergic to. If another dentist started the treatment, tell us when and what was done. Note when the pain comes, and whether heat, cold or biting sets it off.")]),
}

# the ready-made WhatsApp message and the booking form say which treatment the patient is asking about
IMPL, ROOT = ("dental-implants", "زراعة الأسنان", "Dental implants"), ("root-canal-treatment", "حشو العصب", "Root canal treatment")
ZAYED = lambda t: (t[0], t[1] + " (من الشيخ زايد)", t[2] + " (from Sheikh Zayed)")
TOPIC = {**{p: IMPL for p in ("dental-implants", "implant-dentist-6th-of-october", "dental-implant-cost", "bone-grafting-for-implants", "dental-implant-care", "do-dental-implants-hurt", "how-long-do-implants-last",
                              "implant-vs-bridge-vs-denture", "korean-vs-swiss-implants", "dental-implants-egypt-international-patients", "dr-mahmoud-atef")},
         **{p: ROOT for p in ("root-canal-treatment", "endodontist-6th-of-october", "root-canal-cost", "root-canal-vs-extraction", "does-root-canal-hurt", "tooth-nerve-inflammation", "dr-momen-gabr")},
         "full-mouth-dental-implants": ("dental-implants", "زراعة الأسنان بالكامل", "Full-mouth implants"), "dental-implant-problems": ("dental-implants", "مشكلة في زرعة أسنان", "A problem with an implant"),
         "root-canal-retreatment": ("root-canal-treatment", "إعادة حشو العصب", "Root canal retreatment"), "dental-implants-sheikh-zayed": ZAYED(IMPL), "root-canal-sheikh-zayed": ZAYED(ROOT)}


def add_faq(s, items, what):
    m = re.search(r'<script type="application/ld\+json">((?:(?!</script>).)*"FAQPage".*?)</script>', s, re.S); r.must(m, f"{what}: FAQ data not found")
    d = json.loads(m[1]); node = next((n for n in d.get("@graph", [d]) if n.get("@type") == "FAQPage"), None); r.must(node, f"{what}: FAQ node not found")
    node["mainEntity"] += [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in items]
    s = s.replace(m[1], json.dumps(d, ensure_ascii=False)); r.must(s.count('<div class="faq">') == 1, f"{what}: question list not found")
    i = s.index('<div class="faq">'); j = s.index("</div>", i)
    return s[:j] + "".join(f"<details><summary>{html.escape(q, quote=False)}</summary><p>{html.escape(t, quote=False)}</p></details>" for q, t in items) + s[j:]


for page, e in EDIT.items():
    path = f"{page}.html"; pre = "en/" if page.startswith("en/") else ""; s = r.read(path)
    if MARK in s: continue
    if "h1" in e: old, new = (f'<h1 class="display h1">{t}</h1>' for t in e["h1"]); r.must(s.count(old) == 1, f"{path}: heading not found"); s = s.replace(old, new)
    if "every" in e: r.must(e["every"][0] in s, f"{path}: old heading not found"); s = s.replace(*e["every"])
    for old, new in e.get("swap", []): r.must(old in s, f"{path}: {old[:60]} not found"); s = s.replace(old, new)  # an answer is on the page and in its data
    for anchor, block in e.get("blocks", []): r.must(s.count(anchor) == 1, f"{path}: {anchor} not found"); s = s.replace(anchor, block + anchor)
    if e["faq"]: s = add_faq(s, e["faq"], path)
    i = s.find(f"<h2>{UI[pre]['src']}</h2>"); r.must(i > 0, f"{path}: sources not found"); j = s.index("</ul>", i)
    s = s[:j] + "".join(f'<li><a href="{h}" target="_blank" rel="noopener">{html.escape(t, quote=False)}</a></li>' for h, t in e["sources"] if h not in s[i:j]) + s[j:]
    s = r.sub1(r'<time datetime="[^"]*">([^<]*?)\d+ \S+ 20\d\d</time>', f'<time datetime="{r.day}">{UI[pre]["updated"]}{DATE[pre]}</time>', s, path + " date") if "<time datetime" in s else s
    s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{r.day}"', s, count=1)
    for cls, css in CSS.items():
        if f'class="{cls}"' in s and f".{cls}{{" not in s: s = s.replace("</head>", css + "</head>", 1)
    r.write(path, s.replace(f"<h2>{UI[pre]['src']}</h2>", f"{MARK}<h2>{UI[pre]['src']}</h2>", 1))

for page, (option, ar, en) in TOPIC.items():
    for pre, topic in (("", ar), ("en/", en)):
        path = f"{pre}{page}.html"; s = r.read(path)
        def named(m):
            text = urllib.parse.unquote(html.unescape(m[2])).split(" – ")[0]  # the greeting, without an earlier topic
            return m[1] + urllib.parse.quote(f"{text} – {topic}", safe="") if text.startswith(("أهلًا", "أهلاً", "Hello")) else m[0]
        s = re.sub(r'(href="https://wa\.me/201033522085\?text=)([^"]*)', named, s); r.must(urllib.parse.quote(topic, safe="") in s, f"{path}: WhatsApp button not found")
        r.write(path, s.replace('href="book.html"', f'href="book.html#{option}"'))

for p in sorted(r.root.glob("*.html")):  # links to the renamed heading
    s = p.read_text(encoding="utf-8"); r.write(p.name, s.replace(">علاج العصب بيوجع؟</a>", ">هل حشو العصب مؤلم؟</a>"))
print(f"patient-answers: {len(EDIT)} pages answer more, {len(TOPIC)} page pairs name the treatment in WhatsApp and booking")

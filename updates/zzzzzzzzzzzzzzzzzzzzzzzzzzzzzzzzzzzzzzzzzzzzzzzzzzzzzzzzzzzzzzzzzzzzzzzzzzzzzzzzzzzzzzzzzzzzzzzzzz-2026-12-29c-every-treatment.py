"""Dr. Ahmed, 29 Dec 2026: lead for every priority treatment in 6th of October, night guards, jaw pain and gingivectomy included.
Strengthens existing pages, no new ones. Night guard page: the words Egyptians use (نايت جارد), city, and a sourced "jaw pain" answer; it says who
assesses the jaw and claims no TMJ treatment. Gum page: what gingivectomy is, as information; the clinic is not said to perform it (unconfirmed).
Veneers, scaling, children, bridges: titles, headings and prices. Every treatment, guide, doctor and area page names its topic in the WhatsApp
message and the booking form. No price changes. Idempotent; stops the build on a missing anchor."""
import sys, re, json, html, pathlib, urllib.parse

sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from guide_page_lib import Release, UI, CSS, GOLD, a, table

r = Release(sys.argv[1], "every-treatment", "2026-12-29")
DATE = {"": "29 ديسمبر 2026", "en/": "29 December 2026"}
MARK = "<!--every-treatment-->"
NG = "night-guard-bruxism-6-october"
TMD = ("https://www.nhs.uk/conditions/temporomandibular-disorder-tmd/", "NHS – Temporomandibular disorder (TMD)")
GING = ("https://my.clevelandclinic.org/health/treatments/24749-gingivectomy", "Cleveland Clinic – Gingivectomy")

EDIT = {
 NG: dict(
  title="نايت جارد: واقي ليلي للجز على الأسنان في 6 أكتوبر | Enhanced",
  desc="نايت جارد (واقي ليلي) متفصّل، صلب أو طري، وجبيرة إطباقية مع د. محمود عاطف في عيادة إنهانسد، 6 أكتوبر. علامات الجز على الأسنان، ووجع الفك، والخطوات.",
  h1="نايت جارد للجز على الأسنان في 6 أكتوبر",
  swap=[("بنعمل واقي ليلي متفصّل على مقاس سنانك، صلب أو طري، بعد كشف", "بنعمل نايت جارد (واقي ليلي) متفصّل على مقاس سنانك، صلب أو طري، بعد كشف"),
        ("سعر الواقي الليلي كام في 6 أكتوبر؟", "سعر النايت جارد (الواقي الليلي) كام في 6 أكتوبر؟")],
  blocks=[('<h2 id="steps">', '<h2 id="jaw-pain" style="scroll-margin-top:100px">وجع الفك أو طقطقته: تبدأ منين؟</h2><p>الجز على السنان من الأسباب المعروفة لوجع مفصل الفك (TMJ)، بس مش السبب الوحيد. الخطوات دي مبنية على إرشادات هيئة الصحة البريطانية:</p>'
    + table(("الوضع", "تعمل إيه"), (
      ("وجع خفيف حوالين الفك أو الودن أو الصدغ، أو طقطقة", "كُل أكل طري، وحط كمادة دافية أو ساقعة على الفك، وابعد عن اللبان وقضم الضوافر وفتح البق على الآخر. غالبًا بيتحسن لوحده."),
      ("الوجع مش بيروح، أو بتجز على سنانك", "احجز كشف. الدكتور بيشوف السنان والفك والعضة، ويقولك لو واقي ليلي أو جبيرة ممكن يساعدوا، أو محتاج تتوجه لتخصص تاني."),
      ("فكك علّق، أو مش قادر تفتح بقك أو تاكل أو تشرب، أو صداع شديد بيتكرر، أو مشكلة في النظر", "محتاج كشف طبي بسرعة، ومتستناش ميعاد أسنان عادي."))))],
  faq=[("النايت جارد بيعالج مفصل الفك؟", "النايت جارد بيحمي السنان من الجز، وممكن يخفف الضغط على الفك لو الجز هو السبب. لكن وجع مفصل الفك له أسباب تانية، فمش بنوعدك إنه يعالجه. الكشف بيحدد السبب، ولو محتاج تخصص تاني بنقولك.")],
  sources=[TMD]),
 "en/" + NG: dict(
  title="Night Guards for Teeth Grinding in 6th of October | Enhanced",
  desc="Custom night guards (mouth guards for grinding), hard or soft, and occlusal splints with Dr. Mahmoud Atef in 6th of October. Bruxism signs, jaw pain and steps.",
  h1="Night Guards for Teeth Grinding in 6th of October",
  swap=[("we make custom night guards, hard or soft, fitted to your teeth", "we make custom night guards (dental mouth guards for grinding), hard or soft, fitted to your teeth")],
  blocks=[('<h2 id="steps">', '<h2 id="jaw-pain" style="scroll-margin-top:100px">Jaw pain or clicking: where to start</h2><p>Teeth grinding is a known cause of jaw joint (TMJ) pain, but not the only one. These steps are based on NHS guidance:</p>'
    + table(("What you notice", "What to do"), (
      ("Mild pain around the jaw, ear or temple, or clicking", "Eat soft food, hold a warm or cold pack to the jaw, and avoid chewing gum, biting your nails and yawning wide. It usually gets better on its own."),
      ("Pain that doesn't go away, or you grind your teeth", "Book an examination. The dentist checks your teeth, jaw and bite, and tells you whether a night guard or splint may help, or whether you need another specialist."),
      ("Your jaw locks, you can't open your mouth fully, eat or drink, you have frequent severe headaches or problems with your vision", "Get medical help quickly. Don't wait for a routine dental appointment."))))],
  faq=[("Does a night guard treat TMJ problems?", "A night guard protects teeth from grinding, and may ease pressure on the jaw if grinding is the cause. Jaw joint pain has other causes too, so we don't promise it will treat it. The examination looks for the cause, and we tell you if you need another specialist.")],
  sources=[TMD]),
 "gum-treatment": dict(
  desc="نزيف اللثة أو تورمها أو رائحة الفم؟ علاج التهاب اللثة في عيادة إنهانسد، 6 أكتوبر: قياس جيوب اللثة وتنظيف عميق ومتابعة، وإمتى بيكون قص اللثة حل.",
  blocks=[("<h2>إيه اللي بيزوّد احتمال أمراض اللثة؟</h2>", '<h2 id="gingivectomy" style="scroll-margin-top:100px">قص اللثة (Gingivectomy): إيه هو وإمتى بيتعمل؟</h2><p>قص اللثة إجراء بسيط بيشيل الزيادة من اللثة، ببنج موضعي، بالمشرط أو بالليزر. مش كل لثة وارمة محتاجاه: كتير من التورم بيروح بعلاج الالتهاب والتنظيف.</p>'
    + table(("الحالة", "اللي غالبًا بيتناقش"), (
      ("لثة وارمة وبتنزف", "علاج الالتهاب والتنظيف الأول، وبعدها نشوف لو فضل زيادة"),
      ("لثة كبرت مع التقويم أو بسبب دوا", "تنظيف وعناية، ومراجعة الدوا مع الدكتور اللي كتبه. وقص اللثة لو الزيادة فضلت"),
      ("ابتسامة بتبين لثة كتير (ابتسامة لثوية)", "السبب الأول: اللثة ولا العضم ولا الشفة. قص اللثة بيناسب بعض الحالات بس"),
      ("سنة قصيرة محتاجة طربوش", "إطالة التاج، وفيها اللثة والعضم بيتعدلوا مع بعض"),
      ("لثة نازلة", "قص اللثة مش حلها. لازم نعرف سبب النزول الأول")))
    + "<p>عمومًا، الإجراء بياخد من نص ساعة لساعة، والالتئام حوالي أسبوع، والوجع بيقل خلال 3 أو 4 أيام. في الكشف بنقولك لو حالتك محتاجاه وإيه الاختيارات قدامك.</p>")],
  faq=[("قص اللثة بيرجع ينمو تاني؟", "غالبًا لأ، لو السبب اتعالج والعناية كويسة. لو الزيادة سببها دوا أو التهاب مستمر، ممكن ترجع."),
       ("الابتسامة اللثوية ليها حل؟", "على حسب السبب. لو اللثة مغطية جزء من السنة، تعديلها ممكن يساعد. لو السبب العضم أو حركة الشفة، الحل بيختلف. علشان كده الكشف قبل أي قرار.")],
  sources=[GING]),
 "en/gum-treatment": dict(
  desc="Bleeding or swollen gums? Gum disease treatment in 6th of October: pocket measurement, deep cleaning and follow-up, and when a gingivectomy is considered.",
  blocks=[("<h2>What raises the risk of gum disease?</h2>", '<h2 id="gingivectomy" style="scroll-margin-top:100px">Gingivectomy: what it is and when it is done</h2><p>A gingivectomy removes excess gum under local anaesthetic, with a scalpel or a laser. Not every swollen gum needs it: much of the swelling settles once the inflammation is treated and the teeth are cleaned.</p>'
    + table(("Situation", "What is usually discussed"), (
      ("Swollen, bleeding gums", "Treating the inflammation and cleaning first, then checking whether any excess remains"),
      ("Gums that grew with braces or a medicine", "Cleaning and home care, and reviewing the medicine with the doctor who prescribed it. A gingivectomy if the excess remains"),
      ("A gummy smile", "The cause first: gum, bone or lip. A gingivectomy suits only some cases"),
      ("A short tooth that needs a crown", "Crown lengthening, which reshapes gum and bone together"),
      ("Receding gums", "A gingivectomy is not the answer. The cause of the recession comes first")))
    + "<p>In general the procedure takes 30 to 60 minutes, healing takes about a week, and soreness eases within three to four days. At the examination we tell you whether your case needs it and what your options are.</p>")],
  faq=[("Does gum grow back after a gingivectomy?", "Usually not, if the cause is treated and home care is good. If a medicine or ongoing inflammation caused the excess, it can return."),
       ("Can a gummy smile be corrected?", "It depends on the cause. If gum covers part of the tooth, reshaping it may help. If the cause is the bone or the way the lip moves, the answer is different. That is why the examination comes before any decision.")],
  sources=[GING]),
 "veneers": dict(title="فينير الأسنان في 6 أكتوبر: إيماكس وكومبوزيت | Enhanced",
  desc="فينير إيماكس (5,000 جنيه للسن) وكومبوزيت (من 2,500) في 6 أكتوبر قرب الشيخ زايد، مع أخصائية تركيبات. مناسب لمين، والفرق بينهم، والعناية والمخاطر."),
 "en/veneers": dict(title="E.max & Composite Veneers in 6th of October | Enhanced",
  desc="E.max veneers (EGP 5,000 per tooth) and composite (from EGP 2,500) in 6th of October near Sheikh Zayed, with a prosthodontist. Who they suit, care and risks."),
 "veneers-cost": dict(title="سعر الفينير في 6 أكتوبر 2026: من 2,500 جنيه للسن | Enhanced", h1="سعر الفينير في 6 أكتوبر"),
 "scaling-and-polishing": dict(desc="تنظيف الأسنان وإزالة الجير والتلميع في 6 أكتوبر من 700 إلى 1,000 جنيه، وغالبًا في 15 إلى 30 دقيقة. لنزيف اللثة ورائحة الفم والترسبات. عيادة إنهانسد."),
 "en/scaling-and-polishing": dict(desc="Teeth scaling and polishing in 6th of October near Sheikh Zayed, EGP 700 to 1,000, usually 15 to 30 minutes. Removes tartar and protects your gums."),
 "kids-dentistry": dict(h1="دكتور أسنان أطفال في 6 أكتوبر"),
 "en/kids-dentistry": dict(h1="Children's Dentist in 6th of October"),
 "dental-bridges": dict(h1="كوبري الأسنان في 6 أكتوبر"),
 "en/dental-bridges": dict(h1="Dental Bridges in 6th of October"),
}

GUARD, ZAY, OCT = "night-guard", ("consult", "كشف أسنان (من الشيخ زايد)", "Dental check-up (from Sheikh Zayed)"), ("consult", "كشف أسنان", "Dental check-up")
TOPIC = {  # page: booking form choice, words added to the WhatsApp message
 NG: (GUARD, "واقي الأسنان الليلي", "Night guard"),
 "after-wisdom-tooth-removal": ("extractions-wisdom-teeth", "متابعة بعد خلع ضرس العقل", "After wisdom tooth removal"), "wisdom-tooth-removal": ("extractions-wisdom-teeth", "خلع ضرس العقل", "Wisdom tooth removal"),
 "extractions-wisdom-teeth": ("extractions-wisdom-teeth", "خلع الأسنان وضروس العقل", "Extractions and wisdom teeth"),
 "bleeding-gums": ("gum-treatment", "نزيف اللثة", "Bleeding gums"), "gum-treatment": ("gum-treatment", "علاج اللثة", "Gum treatment"),
 "broken-tooth": ("emergency-dental-care", "سنة مكسورة", "Broken tooth"), "emergency-dental-care": ("emergency-dental-care", "طوارئ أسنان", "Dental emergency"),
 "is-it-a-dental-emergency": ("emergency-dental-care", "حالة مستعجلة", "Urgent dental problem"), "toothache-at-night": ("emergency-dental-care", "وجع ضرس", "Toothache"),
 "clear-aligners": ("clear-aligners", "التقويم الشفاف", "Clear aligners"), "clear-aligners-vs-braces": ("orthodontics", "تقويم شفاف أو ثابت", "Clear aligners or braces"), "orthodontics": ("orthodontics", "تقويم الأسنان", "Braces"),
 "cosmetic-dentistry": ("cosmetic-dentistry", "تجميل الأسنان", "Cosmetic dentistry"), "hollywood-smile": ("hollywood-smile", "ابتسامة هوليود", "Hollywood smile"), "fixed-vs-removable-hollywood-smile": ("hollywood-smile", "ابتسامة هوليود", "Hollywood smile"),
 "cosmetic-fillings": ("cosmetic-fillings", "حشو الأسنان", "Tooth filling"), "signs-you-need-a-filling": ("cosmetic-fillings", "حشو الأسنان", "Tooth filling"), "tooth-sensitivity": ("consult", "حساسية الأسنان", "Tooth sensitivity"),
 "dental-bridges": ("dental-bridges", "كوبري الأسنان", "Dental bridge"), "dental-crowns": ("dental-crowns", "طربوش الأسنان", "Dental crown"), "replace-old-crown": ("dental-crowns", "تغيير طربوش قديم", "Replacing an old crown"), "dentures": ("dentures", "طقم الأسنان", "Dentures"),
 "scaling-and-polishing": ("scaling-and-polishing", "تنظيف الجير", "Scaling and polishing"), "scaling-cost": ("scaling-and-polishing", "تنظيف الجير", "Scaling and polishing"),
 "how-often-scaling": ("scaling-and-polishing", "تنظيف الجير", "Scaling and polishing"), "does-scaling-damage-enamel": ("scaling-and-polishing", "تنظيف الجير", "Scaling and polishing"),
 "veneers": ("veneers", "الفينير", "Veneers"), "veneers-cost": ("veneers", "سعر الفينير", "Veneer prices"), "veneers-vs-crowns": ("veneers", "فينير أو طربوش", "Veneers or crowns"), "veneers-vs-lumineers": ("veneers", "الفينير", "Veneers"),
 "kids-dentistry": ("kids-dentistry", "كشف أسنان لطفلي", "My child's dental visit"), "full-mouth-rehabilitation": ("full-mouth-rehabilitation", "إعادة تأهيل الفم بالكامل", "Full-mouth rehabilitation"), "general-dentistry": OCT,
 "dr-ahmed-nasser": ("consult", "مع د. أحمد ناصر", "with Dr. Ahmed Nasser"), "dr-shada-gamal": ("consult", "مع د. شذى جمال", "with Dr. Shada Gamal"), "dr-fatma-hesham": ("kids-dentistry", "كشف أسنان لطفلي مع د. فاطمة هشام", "My child's visit with Dr. Fatma Hesham"),
 "dentist-6th-of-october": OCT, "dentist-sheikh-zayed": ZAY, "dentist-near-al-hosary-6th-of-october": OCT, "dentist-near-mall-of-arabia-6th-of-october": OCT, "english-speaking-dentist-6th-of-october": OCT, "how-to-choose-a-dentist-6th-of-october": OCT,
 "dental-care-for-visitors-to-egypt": ("consult", "أنا جاي مصر زيارة", "I am visiting Egypt"), "dental-prices": ("consult", "أسعار العلاج", "Treatment prices"),
}
BOOK_ONLY = {p: "teeth-whitening" for p in ("teeth-whitening", "whitening-cost", "teeth-whitening-what-to-expect", "sensitivity-after-teeth-whitening", "scaling-or-whitening", "whitening-before-wedding", "whitening-with-crowns-fillings", "compare-whitening-offers",
                                          "teeth-whitening-egypt-visitors", "whitening-or-veneers", "safe-teeth-whitening-abroad", "when-to-whiten-teeth-on-a-trip")}
GENERIC = ("أهلاً، عايز أحجز ميعاد", "أهلًا، عايز أحجز ميعاد", "Hello, I'd like to book an appointment")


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
    if "title" in e:
        t = html.escape(e["title"], quote=False)
        s = r.sub1(r"<title>.*?</title>", f"<title>{t}</title>", s, path + " title"); s = r.sub1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{t}">', s, path + " share title")
    if "desc" in e:
        for k in ('name="description"', 'property="og:description"'): s = r.sub1(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{html.escape(e["desc"])}">', s, f"{path} {k}")
    if "h1" in e: s = r.sub1(r'<h1 class="display h1">.*?</h1>', f'<h1 class="display h1">{html.escape(e["h1"])}</h1>', s, path + " heading")
    for old, new in e.get("swap", []): r.must(old in s, f"{path}: {old[:60]} not found"); s = s.replace(old, new)
    for anchor, block in e.get("blocks", []): r.must(s.count(anchor) == 1, f"{path}: {anchor} not found"); s = s.replace(anchor, block + anchor)
    if "faq" in e:
        s = add_faq(s, e["faq"], path)
        m = re.search(r"<h2>(?:مصادر للقراءة|Sources and further reading|Further reading)</h2>", s); r.must(m, f"{path}: sources not found"); j = s.index("</ul>", m.end())
        s = s[:j] + "".join(f'<li><a href="{h}" target="_blank" rel="noopener">{html.escape(t, quote=False)}</a></li>' for h, t in e["sources"]) + s[j:]
        s = re.sub(r'<time datetime="[^"]*">([^<\d]*)\d+ \S+ 20\d\d</time>', f'<time datetime="{r.day}">{UI[pre]["updated"]}{DATE[pre]}</time>', s, count=1)
        s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{r.day}"', s, count=1)
    for cls, css in CSS.items():
        if f'class="{cls}"' in s and f".{cls}{{" not in s: s = s.replace("</head>", css + "</head>", 1)
    r.write(path, s.replace("</main>", MARK + "</main>", 1) if "</main>" in s else s.replace("</body>", MARK + "</body>", 1))

for page in {**TOPIC, **BOOK_ONLY}:
    for pre in ("", "en/"):
        path = f"{pre}{page}.html"
        if page in BOOK_ONLY and not (r.root / path).exists(): continue
        s = r.read(path)
        if page in TOPIC:
            option, topic = TOPIC[page][0], TOPIC[page][2 if pre else 1]
            def named(m):
                text = urllib.parse.unquote(html.unescape(m[2])).split(" – ")[0]
                return m[1] + urllib.parse.quote(f"{text} – {topic}", safe="") if text in GENERIC else m[0]
            s = re.sub(r'(href="https://wa\.me/201033522085\?text=)([^"]*)', named, s); r.must(urllib.parse.quote(topic, safe="") in s, f"{path}: WhatsApp button not found")
        else: option = BOOK_ONLY[page]
        s = s.replace('href="book.html"', f'href="book.html#{option}"')
        r.write(path, s.replace('href="book.html#root-canal-treatment"', f'href="book.html#{GUARD}"') if page == NG else s)

LINK = {"": ("النايت جارد (واقي الأسنان الليلي)", "نايت جارد (واقي ليلي) متفصّل", "وجع الفك أو طقطقته: تبدأ منين؟", "قص اللثة: إيه هو وإمتى بيتعمل؟", "دكتور أسنان أطفال"),
        "en/": ("Night guard for teeth grinding", "Custom night guards", "Jaw pain or clicking: where to start", "Gingivectomy: when it is done", "Children&#x27;s dentist")}
for pre, (guard, custom, jaw, ging, kids) in LINK.items():
    def put(page, anchor, new, done):
        s = r.read(f"{pre}{page}.html")
        if done in s: return
        r.must(s.count(anchor) == 1, f"{pre}{page}: {anchor[:60]} found {s.count(anchor)} times"); r.write(f"{pre}{page}.html", s.replace(anchor, new))
    gum = f'<li><a href="gum-treatment.html" {GOLD}>'
    put("treatments", gum, f'<li>{a(NG, guard)}</li>{gum}', f'{NG}.html')
    opt = '<option value="general-dentistry">'
    put("book", opt, f'<option value="{GUARD}">{guard}</option>{opt}', f'value="{GUARD}"')
    for term, nxt, page, frag, text in (("bruxism", "knocked-out", NG, "", custom), ("tmd", "ulcer", NG, "#jaw-pain", jaw), ("crown-lengthening", None, "gum-treatment", "#gingivectomy", ging)):
        s = r.read(f"{pre}dental-terms.html"); i = s.find(f'<h3 id="{term}">'); r.must(i > 0, f"{pre}dental-terms: {term} not found"); j = s.index("</p>", i); link = f' <a href="{page}.html{frag}" {GOLD}>{text}</a>'
        if link not in s[i:j]: r.write(f"{pre}dental-terms.html", s[:j] + link + s[j:])
    s = r.read(f"{pre}dr-mahmoud-atef.html")
    if NG not in s:
        m = re.search(r'<li><a href="wisdom-tooth-removal\.html"[^>]*>.*?</li>', s); r.must(m, f"{pre}dr-mahmoud-atef: list not found")
        extra = f'<li>{a(NG, "الجبيرة الإطباقية")} للجز على الأسنان، بعد كشف على السنان والفك والعضة.</li>' if not pre else f'<li>{a(NG, "Occlusal splints")} for teeth grinding, after an examination of the teeth, jaw and bite.</li>'
        r.write(f"{pre}dr-mahmoud-atef.html", s[:m.end()] + extra + s[m.end():])
    s = r.read(f"{pre}dentist-sheikh-zayed.html"); r.must('<a href="kids-dentistry.html">' in s, "Zayed page: children link not found")
    r.write(f"{pre}dentist-sheikh-zayed.html", re.sub(r'(<a href="kids-dentistry\.html">)[^<]*(</a> –)', lambda m: m[1] + kids + m[2], s))
    s = r.read(f"{pre}hollywood-smile.html")
    if "#gingivectomy" not in s:
        m = re.search(r"<li>(?:تجميل اللثة|Gum contouring)[^<]*", s); r.must(m, f"{pre}hollywood-smile: gum line not found")
        r.write(f"{pre}hollywood-smile.html", s[:m.end()] + f' <a href="gum-treatment.html#gingivectomy" {GOLD}>{ging}</a>' + s[m.end():])
print(f"every-treatment: {len(EDIT)} pages improved, {len(TOPIC)} page pairs name their topic in WhatsApp and booking")

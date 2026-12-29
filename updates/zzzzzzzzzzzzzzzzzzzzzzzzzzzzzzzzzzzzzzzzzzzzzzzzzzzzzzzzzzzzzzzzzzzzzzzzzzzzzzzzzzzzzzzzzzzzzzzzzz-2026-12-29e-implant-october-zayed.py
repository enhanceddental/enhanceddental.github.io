#!/usr/bin/env python3
"""Dr. Ahmed, 29 Dec 2026: lead implant searches in 6th of October and Sheikh Zayed (existing pages only, no new URLs).
- dental-implants: consultation and CBCT planning, single tooth, systems table, the zirconia crown, benefits, the doctor, a map.
- dental-implants-sheikh-zayed: the implant dentist, the way from Zayed, a patient review, a map, its own Service entity.
- All five main implant pages: booking buttons in the first screen.
- Internal links: the Zayed implant page from every AR/EN footer and from the related guides.
- Structured data: page name, description and sources match what the page shows; the implant dentist is a full Person node.
Every price, distance and credential here is already published on the site. The 3D scan is described as "when the case needs it";
the site does not say whether the scanner is in the clinic. Idempotent; stops the build on a missing anchor."""
import html, json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from guide_page_lib import Release, UI, CSS, SITE, a, table

r = Release(sys.argv[1], "implant-lead", "2026-12-29")
DATE = {"": "آخر تحديث: 29 ديسمبر 2026", "en/": "Last updated: 29 December 2026"}
MARK = "<!--implant-lead-->"
MAIN, ZAYED = "dental-implants", "dental-implants-sheikh-zayed"
CLINIC, ATEF = SITE + "#clinic", SITE + "#dr-mahmoud-atef"
DIRECTIONS = "https://www.google.com/maps/dir/?api=1&amp;destination=Enhanced%20Dental%20Clinic&amp;destination_place_id=ChIJvfYyawBXWBQRUVuQn_mC864"
GOLD = 'style="color:var(--gold)"'

# ---------- text ----------
CTA = {"": ("احجز استشارة زراعة", "احسب تكلفة الزراعة"), "en/": ("Book an implant consultation", "Estimate your cost")}

CONSULT = {
 "": "<h2>استشارة الزراعة: بنشوف إيه؟</h2><p>الكشف مع الأشعة 500 جنيه. في الزيارة دي الدكتور بيشوف العظم واللثة والسنان اللي جنب الفراغ والعضة، وبيسألك عن صحتك وأدويتك.</p>"
     "<ul><li>لو فيه التهاب لثة أو تسوس، بيتعالج الأول.</li><li>بتاخد خطة مكتوبة فيها نوع الزرعة والخطوات والمدة المتوقعة والتكلفة.</li><li>لو الزراعة مش أنسب حل ليك، بنقولك وبنشرحلك البدايل.</li></ul>"
     "<h2>الأشعة المقطعية CBCT وتخطيط الزراعة</h2><p>الأشعة العادية بتوضح الصورة العامة. ولو الحالة محتاجة تفاصيل أكتر، بنطلب أشعة مقطعية ثلاثية الأبعاد (CBCT)، ودي بتوضح:</p>"
     "<ul><li>ارتفاع وعرض العظم في مكان الزرعة.</li><li>مكان العصب في الفك السفلي والجيب الأنفي في الفك العلوي.</li><li>مقاس الزرعة المناسب، وهل محتاج ترقيع عظم ولا لأ.</li></ul>"
     "<p>مش كل حالة محتاجة CBCT، والدكتور بيحدد بعد الكشف. " + a("bone-grafting-for-implants", "اعرف أكتر عن الأشعة المقطعية وترقيع العظم") + ".</p>",
 "en/": "<h2>Your implant consultation</h2><p>The examination with X-ray is EGP 500. At this visit the dentist checks the bone, the gums, the teeth beside the gap and your bite, and asks about your health and medicines.</p>"
     "<ul><li>Gum disease or decay is treated first.</li><li>You get a written plan with the implant system, the steps, the expected timeline and the cost.</li><li>If an implant is not the best answer for you, we say so and explain the alternatives.</li></ul>"
     "<h2>CBCT imaging and treatment planning</h2><p>A standard X-ray gives the overall picture. When a case needs more detail, we ask for a 3D CBCT scan. It shows:</p>"
     "<ul><li>The height and width of the bone where the implant would go.</li><li>The nerve in the lower jaw and the sinus in the upper jaw.</li><li>Which implant size fits, and whether a bone graft is needed.</li></ul>"
     "<p>Not every case needs a CBCT scan; the dentist decides after the examination. " + a("bone-grafting-for-implants", "More about CBCT scans and bone grafting") + ".</p>"}

SINGLE = {
 "": "<h2>زراعة سن واحدة</h2><p>لو ناقصك سن أو ضرس واحد، زرعة واحدة بتشيل تاج واحد، والسنان اللي جنبها بتفضل زي ما هي من غير برد. السن الواحدة كاملة، زرعة ودعامة وتاج زيركون ألماني، من 12,500 جنيه.</p>",
 "en/": "<h2>Replacing a single tooth</h2><p>For one missing tooth, a single implant carries a single crown, and the teeth on either side are left untouched. One complete tooth, with the implant, abutment and German zirconia crown, starts from EGP 12,500.</p>"}

CROWN = {
 "": "<h2>أنظمة الزراعة المتاحة</h2>" + table(("النظام", "الزرعة", "السن كاملة بالتاج"), (("DUAL (مصري)", "6,000 جنيه", "12,500 جنيه"), ("Neobiotech IS-III (كوري)", "11,000 جنيه", "17,500 جنيه"), ("ROOTT (سويسري)", "13,000 جنيه", "19,500 جنيه"), ("Straumann (سويسري)", "25,000 جنيه", "31,500 جنيه")))
     + "<p>الزرعة نفسها من التيتانيوم. ومفيش نظام واحد هو الأفضل لكل الناس: العظم ومكان السن والعضة والميزانية كلهم بيدخلوا في الاختيار. " + a("korean-vs-swiss-implants", "الفرق بين الأنظمة") + ".</p>"
     "<h2>تاج الزيركون على الزرعة</h2><p>بعد ما العظم يثبت حوالين الزرعة، بناخد المقاسات ونختار اللون. الدعامة هي الجزء اللي بيوصّل الزرعة بالتاج، وفوقها بيتركب تاج زيركون ألماني بلون قريب من سنانك. وقبل ما تمشي بنظبط العضة علشان الضغط يتوزع صح. التاج 6,500 جنيه، والسعر شامل الدعامة.</p>",
 "en/": "<h2>Implant systems available</h2>" + table(("System", "Implant", "Complete tooth with crown"), (("DUAL (Egyptian)", "EGP 6,000", "EGP 12,500"), ("Neobiotech IS-III (Korean)", "EGP 11,000", "EGP 17,500"), ("ROOTT (Swiss)", "EGP 13,000", "EGP 19,500"), ("Straumann (Swiss)", "EGP 25,000", "EGP 31,500")))
     + "<p>The implant itself is titanium. No single system is best for everyone: your bone, the position of the tooth, your bite and your budget all shape the choice. " + a("korean-vs-swiss-implants", "How the systems differ") + ".</p>"
     "<h2>The zirconia crown on your implant</h2><p>Once the bone has healed around the implant, we take impressions and choose the shade. The abutment connects the implant to the crown, and a German zirconia crown, matched to your other teeth, is fitted on top. We adjust the bite before you leave so the pressure is shared evenly. The crown is EGP 6,500, abutment included.</p>"}

BENEFITS = {
 "": "<h2>إيه اللي الزرعة بتقدمه؟</h2><ul><li>سن ثابتة بتمضغ بيها، مش بتتشال زي الطقم المتحرك.</li><li>السنان اللي جنبها مش بتتبرد.</li><li>بتساعد في الحفاظ على العظم في مكان السن المفقودة.</li><li>تنضيفها قريب من تنضيف سنانك: فرشة وتنضيف بين السنان.</li></ul>",
 "en/": "<h2>What an implant can offer</h2><ul><li>A fixed tooth to chew with, not one you take out like a denture.</li><li>The neighbouring teeth are not trimmed.</li><li>It helps maintain the bone where the tooth was lost.</li><li>Daily care close to natural teeth: brushing, and cleaning in between.</li></ul>"}

DOCTOR = {
 "": "<h2>مين بيعمل الزراعة؟</h2><p>د. محمود عاطف، جراح وجه وفكين، حاصل على ماجستير زراعة الأسنان من جامعة MSA وضمن فريق التدريس فيها. بيعمل الزراعة وترقيع العظم في عيادتنا في 6 أكتوبر. " + a("dr-mahmoud-atef", "مؤهلاته وعلاجاته") + ".</p>",
 "en/": "<h2>Who places your implant</h2><p>Dr. Mahmoud Atef is a maxillofacial surgeon with a master's in implantology from MSA University, where he is a Teaching Staff Member. He places implants and carries out bone grafting at our clinic in 6th of October. " + a("dr-mahmoud-atef", "His qualifications and treatments") + ".</p>"}

ROUTE = {
 "": "<h2>دكتور زراعة أسنان قريب من الشيخ زايد</h2><p>د. محمود عاطف بيعمل زراعة الأسنان وترقيع العظم في عيادتنا في 6 أكتوبر، وهو جراح وجه وفكين وحاصل على ماجستير زراعة الأسنان من جامعة MSA. " + a("implant-dentist-6th-of-october", "اعرف أكتر عن دكتور الزراعة") + ".</p>"
     f"<h2>الطريق من الشيخ زايد</h2><ul><li>العيادة على جنب محور 26 يوليو، في الحي الأول، جنب فاميلي مول. من وسط زايد حوالي 9 كم في خط مستقيم، والطريق بالعربية أطول شوية.</li><li>اركن في جراج ويست جيت، وادخل من المدخل الرئيسي 2، واطلع بالأسانسير للدور التاني، عيادة 317.</li><li><a href=\"{DIRECTIONS}\" target=\"_blank\" rel=\"noopener\" {GOLD}>افتح الاتجاهات على خرائط جوجل</a> وهتشوف وقت الطريق بزحمة اللحظة دي.</li></ul>",
 "en/": "<h2>An implant dentist close to Sheikh Zayed</h2><p>Dr. Mahmoud Atef places implants and carries out bone grafting at our clinic in 6th of October. He is a maxillofacial surgeon with a master's in implantology from MSA University. " + a("implant-dentist-6th-of-october", "More about the implant dentist") + ".</p>"
     f"<h2>Getting here from Sheikh Zayed</h2><ul><li>The clinic is just off the 26th of July Corridor in the 1st District, next to Family Mall. Central Sheikh Zayed is about 9 km away in a straight line; the drive is a little longer.</li><li>Park at Westgate, use Main Entrance 2, and take the elevator to the 2nd floor, Clinic 317.</li><li><a href=\"{DIRECTIONS}\" target=\"_blank\" rel=\"noopener\" {GOLD}>Open directions in Google Maps</a> to see the drive time with live traffic.</li></ul>"}

NEW_REVIEW = ("“I was a bit nervous about getting the implant, but the doctor explained each step and made me feel comfortable throughout the process. The team was welcoming, and the follow-up care was good too. My crown looks natural and feels comfortable.”", "Google review · December 2026")
QUOTE = '<blockquote style="margin:0 0 22px;padding:0;padding-inline-start:18px;border-inline-start:2px solid var(--gold)"><p>{}</p><p class="muted" style="margin:6px 0 0;font-size:.85rem">{}</p></blockquote>'
FOOT = {"": "زراعة أسنان قريبة من الشيخ زايد", "en/": "Implants near Sheikh Zayed"}
READ = {"": "زراعة أسنان لسكان الشيخ زايد: كام زيارة؟", "en/": "Dental implants for Sheikh Zayed patients: how many visits?"}
RELATED = ("bone-grafting-for-implants", "dental-implant-care", "do-dental-implants-hurt", "how-long-do-implants-last", "implant-vs-bridge-vs-denture", "korean-vs-swiss-implants",
           "dental-implant-problems", "full-mouth-dental-implants", "dentures", "dentist-near-mall-of-arabia-6th-of-october")
SOURCES = {"": "مصادر للقراءة", "en/": "Sources and further reading"}
PLAN = {"": dict(name="زراعة الأسنان في 6 أكتوبر", prep="كشف وأشعة لتقييم العظم واللثة، وأشعة مقطعية ثلاثية الأبعاد لو الحالة محتاجة، ثم خطة مكتوبة.",
                 how="تركيب الزرعة تحت تخدير موضعي، ثم فترة التئام غالبًا من 3 إلى 6 شهور، ثم تركيب التاج.", after="تنظيف يومي حول الزرعة ومتابعة دورية للثة والعظم.", svc="زراعة الأسنان لسكان الشيخ زايد", part="الزراعة"),
        "en/": dict(name="Dental Implants", prep="Examination and X-ray to assess the bone and gums, a 3D CBCT scan when the case needs it, then a written plan.",
                    how="The implant is placed under local anaesthetic, heals for usually 3 to 6 months, and is then fitted with a crown.", after="Daily cleaning around the implant and regular check-ups of the gum and bone.", svc="Dental implants for Sheikh Zayed patients", part="Implants")}

LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)


def before(s, anchor, new, what):
    if anchor.startswith("<h2>"):  # headings may carry an id
        m = re.search(anchor.replace("<h2>", "<h2[^>]*>").replace("?", r"\?"), s); anchor = m[0] if m else anchor
    r.must(s.count(anchor) == 1, f"{what}: anchor found {s.count(anchor)} times: {anchor[:60]}")
    return s.replace(anchor, new + anchor)


def hero(s, pre, path):
    """WhatsApp and price buttons under the opening paragraph; the WhatsApp text is the one already used on the page."""
    if 'class="ctas hero-ctas"' in s: return s
    wa = re.search(r'<a class="btn btn-gold" href="(https://wa\.me/[^"]+)"', s); r.must(wa, f"{path}: WhatsApp button not found")
    book, cost = CTA[pre]
    link = "#implant-estimate" if path.endswith("dental-implant-cost.html") else "dental-implant-cost.html#implant-estimate"
    buttons = (f'<div class="ctas hero-ctas" style="margin-top:34px"><a class="btn btn-gold" href="{wa[1]}" target="_blank" rel="noopener">{book}</a>'
               f'<a class="btn btn-line" href="{link}">{cost}</a></div>')
    return before(s, '</div><div class="ghost" aria-hidden="true">', buttons, path)


def dated(s, pre):
    s = r.sub1(r'<time datetime="[0-9-]+">[^<]*</time>', f'<time datetime="{r.day}">{DATE[pre]}</time>', s, "updated date")
    return re.sub(r'"dateModified": "[0-9-]+"', f'"dateModified": "{r.day}"', s)


def maps(s, pre, path):
    if 'class="section map-embed"' in s: return s
    block = re.search(r'<section class="section map-embed".*?</section>', r.read(f"{pre}dentist-sheikh-zayed.html"), re.S); r.must(block, f"{pre}: map not found")
    return before(s, '<section class="section cta">', block[0], path)


person = {}
for pre in ("", "en/"):
    for m in LD.finditer(r.read(f"{pre}dr-mahmoud-atef.html")):
        d = json.loads(m[2])
        if isinstance(d.get("mainEntity"), dict) and d["mainEntity"].get("@id") == ATEF: person[pre] = {"@context": "https://schema.org", **d["mainEntity"]}
    r.must(pre in person, f"{pre}: Dr. Atef's Person data not found")


def meta(s):
    title = html.unescape(re.search(r"<title>(.*?)</title>", s, re.S)[1]); desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s)[1])
    return title, desc


def add_ld(s, node):
    return s.replace("</head>", f'<script type="application/ld+json">{json.dumps(node, ensure_ascii=False)}</script></head>', 1)


for pre in ("", "en/"):
    # 1. booking buttons in the first screen
    for slug in (MAIN, ZAYED, "implant-dentist-6th-of-october", "dental-implant-cost", "full-mouth-dental-implants"):
        path = f"{pre}{slug}.html"; r.write(path, hero(r.read(path), pre, path))

    # 2. the implant page
    path = f"{pre}{MAIN}.html"; s = r.read(path)
    if MARK not in s:
        head = {"": ("قبل ما نبدأ", "أكتر من سنة ناقصة؟", "بعد تركيب الزرعة", "المخاطر والحدود", "بتقارن بين عيادات زراعة الأسنان في القاهرة؟"),
                "en/": ("Before we start", "Missing more than one tooth?", "After the implant is placed", "Risks and limitations", "Comparing dental implant clinics in Cairo")}[pre]
        s = r.sub1(rf"<h2>{re.escape(head[0])}</h2><ul>.*?</ul>", MARK + CONSULT[pre], s, f"{path}: consultation")
        for anchor, new in ((head[1], SINGLE), (head[2], CROWN), (head[3], BENEFITS), (head[4], DOCTOR)):
            s = before(s, f"<h2>{anchor}</h2>", new[pre], path)
        if pre:  # a second, recent implant review; the Arabic page keeps its Arabic one
            s = r.sub1(r"(?<=</blockquote>)(?=<p>Every case is different)", QUOTE.format(*NEW_REVIEW), s, f"{path}: review")
        s = dated(maps(s, pre, path), pre)
        title, desc = meta(s); p = PLAN[pre]
        src = re.search(rf"<h2>{SOURCES[pre]}</h2>.*?</ul>", s, re.S); r.must(src, f"{path}: sources not found")
        links = [html.unescape(h) for h in re.findall(r'<a href="(https?://[^"]+)"', src[0])]

        def fix(m):
            d = json.loads(m[2])
            if d.get("@type") == "MedicalWebPage":
                d.update(name=title, description=desc, citation=links)
                d["about"].update(name=p["name"], description=desc, preparation=p["prep"], howPerformed=p["how"], followup=p["after"])
            return m[1] + json.dumps(d, ensure_ascii=False) + m[3]
        r.write(path, add_ld(LD.sub(fix, s), person[pre]))

    # 3. the Sheikh Zayed implant page
    path = f"{pre}{ZAYED}.html"; s = r.read(path)
    if MARK not in s:
        anchor = {"": "كام مشوار من زايد؟", "en/": "How many trips from Zayed?"}[pre]
        s = before(s, f"<h2>{anchor}</h2>", MARK + ROUTE[pre], path)
        faq = f"<h2>{UI[pre]['faq']}</h2>"
        if pre: s = before(s, faq, "<h2>What an implant patient wrote</h2>" + QUOTE.format(*NEW_REVIEW) + "<p>Every case is different. " + a("patient-reviews", "More patient reviews") + "</p>", path)
        else:
            own = re.search(r"<h2>مريض زرع أسنانه عندنا كتب إيه؟</h2><blockquote.*?</blockquote><p>.*?</p>", r.read(f"{MAIN}.html"), re.S); r.must(own, "Arabic implant review not found")
            s = before(s, faq, own[0], path)
        s = dated(maps(s, pre, path), pre); title, desc = meta(s); url = SITE + path
        svc = {"@context": "https://schema.org", "@type": "Service", "@id": url + "#service", "name": PLAN[pre]["svc"], "serviceType": "Dental implant", "url": url, "description": desc,
               "inLanguage": UI[pre]["lang"], "provider": [{"@id": CLINIC}, {"@id": ATEF}], "areaServed": {"@type": "City", "name": "Sheikh Zayed City"},
               "offers": {"@type": "Offer", "priceCurrency": "EGP", "priceSpecification": {"@type": "PriceSpecification", "priceCurrency": "EGP", "minPrice": 12500, "maxPrice": 31500}}}
        r.write(path, add_ld(add_ld(s, svc), person[pre]))

    # 4. internal links
    r.link(pre, ZAYED, READ[pre], RELATED)
    for f in sorted((r.root / pre).glob("*.html")):
        path = pre + f.name; s = r.read(path); foot = s.rfind('<footer class="site-footer">')
        if foot < 0: continue
        m = re.search(r'<li><a href="([^"]*)implant-dentist-6th-of-october\.html">[^<]*</a></li>', s[foot:])
        if m and f"{ZAYED}.html" not in s[foot:]:
            at = foot + m.end(); r.write(path, f'{s[:at]}<li><a href="{m[1]}{ZAYED}.html">{FOOT[pre]}</a></li>{s[at:]}')
    r.must(f"{ZAYED}.html" in r.read(f"{pre}index.html").split('<footer class="site-footer">')[1], f"{pre}: footer link missing")

print("implant-lead: done")

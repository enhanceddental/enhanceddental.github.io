"""29 Dec 2026, Dr. Ahmed's whitening brief ("Scaling and polishing vs teeth whitening", "whitening for sensitive teeth", "how long does it last"):
1. New page pair (AR+EN) scaling-or-whitening: which of the two a patient needs. No new prices: it links to the two price pages.
2. Sensitivity guide: a section and a question for people whose teeth are already sensitive before whitening.
3. Whitening page: a question for 6th of October and Sheikh Zayed patients; two questions reworded the way people search them.
4. Whitening price page: 6th of October in the main heading, like the service pages.
5. Night guard pages: removes a leftover data block that told Google the page is about root canal retreatment.
Only facts already on the site, plus general guidance from the NHS and ADA pages linked as sources. Idempotent; stops the build on a missing anchor."""
import json, pathlib, re, sys, urllib.parse

sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from guide_page_lib import Release, TEL, a

DAY = "2026-12-29"
r = Release(sys.argv[1], "scaling-or-whitening", DAY)
SLUG = "scaling-or-whitening"
DATE = {"": "29 ديسمبر 2026", "en/": "29 December 2026"}
SOURCES = [("https://www.nhs.uk/tests-and-treatments/teeth-whitening/", "NHS – Teeth whitening"),
           ("https://www.ada.org/resources/ada-library/oral-health-topics/whitening", "American Dental Association – Whitening")]

AR = dict(
 title="تنظيف الأسنان ولا التبييض؟ الفرق وتختار إيه | Enhanced",
 h1="تنظيف وتلميع الأسنان ولا التبييض: محتاج إيه فيهم؟",
 parent=("teeth-whitening", "تبييض الأسنان"),
 who=("dr-ahmed-nasser", "مين بيعالجك: د. أحمد ناصر، طبيب أسنان ترميمي، وفريق العيادة"),
 desc="تنظيف الجير بيشيل الترسبات والبقع من على السطح، والتبييض بيفتّح لون السن نفسه. اعرف الفرق، وإمتى تحتاج واحد أو الاتنين، وليه التنظيف الأول.",
 lead="باختصار: تنظيف الجير والتلميع بيشيلوا الجير والبقع اللي على سطح السنان، لكن لون السن نفسه مش بيتغير. التبييض بيفتّح اللون الطبيعي للسن، لكن مش بيشيل الجير. لو سنانك عليها جير أو بقع قهوة وشاي، ابدأ بالتنظيف، وساعات بيكفي لوحده. ولو نضيفة ولسه صفرا، يبقى التبييض هو اللي ممكن يفرق.",
 glance=(("التنظيف", "بيشيل الجير وبقع السطح. غالبًا من 15 لـ 30 دقيقة"), ("التبييض", "بيفتّح لون السن الطبيعي. غالبًا جلسة واحدة أقل من ساعة"),
         ("العنوان", "ويست جيت بيزنس هب، الدور الثاني، عيادة 317، الحي الأول، 6 أكتوبر"), ("الحجز", f"واتساب أو اتصال على {TEL}، من السبت للخميس من 2 لـ 10 مساءً")),
 body='<h2 id="compare">الفرق بينهم في جدول</h2><div class="table-wrap"><table class="price-table"><thead><tr><th></th><th>تنظيف وتلميع</th><th>تبييض</th></tr></thead><tbody>'
  "<tr><td>بيعمل إيه</td><td>بيشيل الجير والبقع من على السطح</td><td>بيفتّح لون السن الطبيعي نفسه</td></tr>"
  "<tr><td>الهدف</td><td>صحة اللثة والنضافة</td><td>الشكل واللون</td></tr>"
  "<tr><td>بيغيّر اللون؟</td><td>بيرجّع لونك الطبيعي لو كان متغطي ببقع</td><td>أيوه، والدرجة بتختلف من شخص للتاني</td></tr>"
  "<tr><td>الحشو والطرابيش والفينير</td><td>بيتنضفوا، ولونهم مش بيتغير</td><td>لونهم مش بيتغير</td></tr>"
  "<tr><td>بعد الجلسة</td><td>ممكن حساسية خفيفة كام يوم</td><td>ممكن حساسية مؤقتة، غالبًا يوم أو يومين</td></tr>"
  "<tr><td>كل قد إيه</td><td>كل 6 شهور لأغلب الناس</td><td>مفيش ميعاد ثابت، الدكتور بيحدده</td></tr></tbody></table></div>"
  '<h2 id="which">إنت محتاج إيه؟</h2><ul>'
  "<li><b>لون أصفر أو بني جنب اللثة، أو ورا السنان اللي تحت:</b> غالبًا جير. ابدأ بـ" + a("scaling-and-polishing", "تنظيف الجير") + ".</li>"
  "<li><b>لثة بتنزف أو ريحة نفس:</b> تنظيف وكشف على اللثة الأول. التبييض يستنى لحد ما اللثة تبقى سليمة.</li>"
  "<li><b>بقع غامقة من القهوة أو الشاي أو التدخين:</b> جرّب التنظيف والتلميع الأول، وبعدها شوف اللون قبل ما تقرر.</li>"
  "<li><b>سنانك نضيفة، بس لونها كله مصفرّ:</b> " + a("teeth-whitening", "التبييض") + " غالبًا هو المناسب بعد الكشف.</li>"
  "<li><b>سنة واحدة أغمق من الباقي:</b> محتاجة كشف وأشعة الأول، لأن السبب ممكن يكون من جوه السن.</li>"
  "<li><b>حشو أو طربوش لونه مختلف:</b> لا التنظيف ولا التبييض بيغيّر لونه. اقرأ " + a("whitening-with-crowns-fillings", "التبييض مع الحشو والتركيبات") + ".</li></ul>"
  '<h2 id="first">ليه التنظيف قبل التبييض؟</h2><p>جل التبييض لازم يلمس سطح السن. لو فيه جير، بيغطي جزء من السطح، فالنتيجة ممكن تطلع مش متساوية. وكمان التنظيف بيبيّن لونك الحقيقي، وساعات المريض بيشوفه ويقرر إنه مش محتاج تبييض أصلًا. وده قرار كويس، وهنقولك كده بصراحة.</p>'
  '<h2 id="together">ينفع الاتنين في نفس اليوم؟</h2><p>ممكن، لو الجير بسيط واللثة سليمة. لو اللثة ملتهبة أو بتنزف كتير بعد التنظيف، الأفضل نستنى لحد ما تهدى. الدكتور بيقرر بعد ما يشوف حالتك.</p>'
  '<h2 id="price">والسعر؟</h2><p>كل خدمة ليها سعرها، وبتعرف المطلوب لحالتك بعد كشف سريع وقبل ما نبدأ. التفاصيل: ' + a("scaling-cost", "سعر تنظيف الجير") + " و" + a("whitening-cost", "سعر تبييض الأسنان") + ".</p>",
 faq=[("تنظيف الجير بيبيّض الأسنان؟", "بيشيل الجير والبقع من على السطح، فسنانك ممكن تبان أفتح وأنضف. لكنه مش بيغيّر لون السن نفسه زي التبييض."),
      ("أعمل تنظيف جير قبل التبييض ولا بعده؟", "قبله لو فيه جير، علشان جل التبييض يلمس سطح السن كله والنتيجة تطلع متساوية."),
      ("لو معنديش جير، محتاج تنظيف قبل التبييض؟", "مش شرط. الدكتور بيبص على سنانك ولثتك الأول، ولو نضيفة ممكن نبدأ التبييض على طول."),
      ("التبييض بيغني عن تنظيف الجير؟", "لا. التبييض بيغيّر اللون بس. الجير بيفضل مكانه وبيتعب اللثة، والتنظيف كل 6 شهور لأغلب الناس بيحافظ كمان على نتيجة التبييض."),
      ("فين أعمل تنظيف وتبييض أسنان في 6 أكتوبر؟", "في عيادة إنهانسد لطب الأسنان، ويست جيت بيزنس هب، الدور الثاني، عيادة 317، الحي الأول، 6 أكتوبر، قريب من الشيخ زايد. من السبت للخميس من 2 لـ 10 مساءً، وواتساب على 010 33522085.")],
 nxt=[("teeth-whitening", "تبييض الأسنان في 6 أكتوبر"), ("whitening-cost", "سعر تبييض الأسنان"), ("scaling-and-polishing", "تنظيف الأسنان والجير في 6 أكتوبر"), ("scaling-cost", "سعر تنظيف الجير"), ("sensitivity-after-teeth-whitening", "الحساسية والتبييض")],
 link="تنظيف وتلميع الأسنان ولا التبييض: محتاج إيه فيهم؟")

EN = dict(
 title="Scaling and Polishing vs Teeth Whitening: Which Do You Need?",
 h1="Scaling and Polishing or Teeth Whitening: Which Do You Need?",
 parent=("teeth-whitening", "Teeth Whitening"),
 who=("dr-ahmed-nasser", "Who treats you: Dr. Ahmed Nasser, restorative dentist, and the clinic team"),
 desc="Scaling removes tartar and surface stains; whitening lightens the tooth itself. How to tell which one you need, and why scaling comes first.",
 lead="In short: scaling and polishing removes tartar and stains from the surface, but doesn't change the colour of the tooth itself. Whitening lightens your natural tooth colour, but doesn't remove tartar. If you have tartar or coffee and tea stains, start with a clean; sometimes that is enough. If your teeth are clean and still look yellow, whitening is what may make the difference.",
 glance=(("Scaling", "Removes tartar and surface stains. Usually 15 to 30 minutes"), ("Whitening", "Lightens natural tooth colour. Usually one session, under an hour"),
         ("Where", "Westgate Business Hub, 2nd floor, Clinic 317, 1st District, 6th of October"), ("Book", f"WhatsApp or call {TEL}, open Sat–Thu 2–10 PM")),
 body='<h2 id="compare">Scaling and whitening side by side</h2><div class="table-wrap"><table class="price-table"><thead><tr><th></th><th>Scaling and polishing</th><th>Whitening</th></tr></thead><tbody>'
  "<tr><td>What it does</td><td>Removes tartar and stains from the surface</td><td>Lightens the natural tooth itself</td></tr>"
  "<tr><td>Main purpose</td><td>Healthy gums and clean teeth</td><td>Appearance and shade</td></tr>"
  "<tr><td>Does the colour change?</td><td>You get your natural colour back if stains were hiding it</td><td>Yes, and how much varies from person to person</td></tr>"
  "<tr><td>Fillings, crowns, veneers</td><td>Cleaned, but the colour stays the same</td><td>The colour stays the same</td></tr>"
  "<tr><td>Afterwards</td><td>Possible mild sensitivity for a few days</td><td>Possible temporary sensitivity, often a day or two</td></tr>"
  "<tr><td>How often</td><td>Every six months for most people</td><td>No fixed interval; your dentist advises</td></tr></tbody></table></div>"
  '<h2 id="which">Which one do you need?</h2><ul>'
  "<li><b>Yellow or brown build-up near the gums, or behind the lower front teeth:</b> usually tartar. Start with " + a("scaling-and-polishing", "scaling and polishing") + ".</li>"
  "<li><b>Bleeding gums or bad breath:</b> a clean and a gum check first. Whitening waits until your gums are healthy.</li>"
  "<li><b>Dark stains from coffee, tea or smoking:</b> try scaling and polishing first, then look at your shade before deciding.</li>"
  "<li><b>Clean teeth that look yellow all over:</b> " + a("teeth-whitening", "whitening") + " is usually the right option, after an examination.</li>"
  "<li><b>One tooth darker than the rest:</b> it needs an examination and X-ray first, because the cause may be inside the tooth.</li>"
  "<li><b>A filling or crown that doesn't match:</b> neither treatment changes its colour. Read " + a("whitening-with-crowns-fillings", "whitening with crowns, veneers or fillings") + ".</li></ul>"
  '<h2 id="first">Why does scaling come first?</h2><p>Whitening gel has to touch the tooth surface. Tartar covers part of it, so the result can come out uneven. A clean also shows your true shade, and sometimes a patient sees it and decides they don\'t need whitening at all. That is a good decision, and we will tell you so.</p>'
  '<h2 id="together">Can you have both on the same day?</h2><p>Possibly, if there is only a little tartar and your gums are healthy. If your gums are inflamed or bleed a lot after the clean, it is better to wait until they settle. The dentist decides after seeing your teeth.</p>'
  '<h2 id="price">What about the price?</h2><p>Each treatment has its own price, and after a quick check you know what your case needs before anything starts. Details: ' + a("scaling-cost", "scaling cost") + " and " + a("whitening-cost", "teeth whitening cost") + ".</p>",
 faq=[("Does scaling whiten your teeth?", "It removes tartar and surface stains, so your teeth can look brighter and cleaner. It doesn't change the colour of the tooth itself the way whitening does."),
      ("Should I have scaling before or after whitening?", "Before, if there is tartar, so the whitening gel reaches the whole tooth surface and the result is even."),
      ("I have no tartar. Do I still need scaling before whitening?", "Not necessarily. The dentist checks your teeth and gums first, and if they are clean we may be able to start whitening straight away."),
      ("Can whitening replace scaling?", "No. Whitening only changes colour. Tartar stays where it is and irritates your gums. A clean every six months, for most people, also helps the whitening result last."),
      ("Where can I have scaling and whitening in 6th of October?", "At Enhanced Dental Clinic, Westgate Business Hub, 2nd floor, Clinic 317, 1st District, 6th of October City, near Sheikh Zayed. Open Saturday to Thursday, 2 PM to 10 PM. WhatsApp 010 33522085.")],
 nxt=[("teeth-whitening", "Teeth whitening in 6th of October"), ("whitening-cost", "Teeth whitening cost"), ("scaling-and-polishing", "Scaling and polishing in 6th of October"), ("scaling-cost", "Scaling cost"), ("sensitivity-after-teeth-whitening", "Sensitivity and whitening")],
 link="Scaling and Polishing or Teeth Whitening: Which Do You Need?")

LEAD = "gtag('event','generate_lead',{method:ev.slice(6)});"
WLEAD = "{" + LEAD + "gtag('event','whitening_lead',{method:ev.slice(6)});}"
MSG = {"": "أهلاً، عايز أعرف محتاج تنظيف جير ولا تبييض أسنان", "en/": "Hello, I'd like to know whether I need scaling or teeth whitening"}
ASK = {"": "اسألنا على واتساب", "en/": "Ask us on WhatsApp"}
ALT = {"": ('alt="الحساسية بعد تبييض الأسنان: طبيعية؟ وتعمل إيه"', 'alt="تبييض الأسنان في عيادة إنهانسد"'),
       "en/": ('alt="Sensitivity After Teeth Whitening: Is It Normal and What Helps"', 'alt="Teeth whitening at Enhanced Dental Clinic"')}
HERO = {"": "ابعتلنا على واتساب ونساعدك تختار", "en/": "Ask us which one you need"}


def no_template_service(s):
    """The page template describes root canal retreatment as its service; drop that block from pages about something else."""
    return re.sub(r'<script type="application/ld\+json">(?:(?!</script>).)*?"serviceType": "Root Canal Retreatment"(?:(?!</script>).)*</script>\n?', "", s, flags=re.S)


for pre, e in (("", AR), ("en/", EN)):
    path = f"{pre}{SLUG}.html"
    r.page(pre, SLUG, dict(e, date=DATE[pre], sources=SOURCES, image="tx-whitening", aside_from="sensitivity-after-teeth-whitening"))
    s = r.read(path)
    s = re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*(")', r"\g<1>https://enhanceddentalclinic.com/assets/img/og.jpg\2", s)
    if WLEAD not in s:  # counted with the other whitening pages
        r.must(LEAD in s, f"{path}: lead event not found"); s = s.replace(LEAD, WLEAD)
    s = re.sub(r'href="book\.html(?:#[a-z-]+)?"', 'href="book.html#teeth-whitening"', s)
    s = re.sub(r'(wa\.me/201033522085\?text=)[^"]*', lambda m: m[1] + urllib.parse.quote(MSG[pre], safe=""), s)
    s = no_template_service(s)
    s = s.replace(ALT[pre][0], ALT[pre][1])
    if 'class="lead"' in s and HERO[pre] not in s:  # booking button under the introduction, as on the other whitening pages
        btn = re.search(r'(<p class="lead">[^<]*</p>)(?:<!--.*?-->)?(<div class="ctas"[^>]*>\s*<a [^>]*href="https://wa\.me/.*?</a>\s*</div>)', r.read(f"{pre}sensitivity-after-teeth-whitening.html"), re.S)
        r.must(btn, "hero button not found")
        b = re.sub(r'\?text=[^"]*', "?text=" + urllib.parse.quote(MSG[pre], safe=""), btn[2])
        b = b.replace(ASK[pre], HERO[pre]); r.must(HERO[pre] in b, "hero button text")
        s = re.sub(r'<p class="lead">.*?</p>', lambda m: m[0] + b, s, count=1, flags=re.S)
    r.write(path, s)
    r.link(pre, SLUG, e["link"], ["teeth-whitening", "whitening-cost", "teeth-whitening-what-to-expect", "scaling-and-polishing", "scaling-cost", "how-often-scaling"])
r.register(SLUG, "sensitivity-after-teeth-whitening", [("en/", EN["h1"], EN["desc"]), ("", AR["h1"], AR["desc"])])


def edit(path, swaps=(), faq=(), section=None):
    """swaps: exact text -> new text. faq: questions added at the end of the page's list and its FAQPage data. section: (heading it goes before, html)."""
    s = r.read(path)
    for old, new in swaps:
        if new not in s:
            r.must(old in s, f"{path}: not found: {old[:50]}"); s = s.replace(old, new)
    if section and section[1] not in s:
        r.must(s.count(section[0]) == 1, f"{path}: section anchor"); s = s.replace(section[0], section[1] + section[0])
    for q, t in faq:
        if f"<summary>{q}</summary>" in s: continue
        i = s.find('<div class="faq">'); j = s.find("</div>", i); r.must(0 < i < j, f"{path}: question list")
        s = s[:j] + f"<details><summary>{q}</summary><p>{t}</p></details>" + s[j:]
        done = False
        for m in re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S):
            d = json.loads(m[2])
            if d.get("@type") == "FAQPage":
                d["mainEntity"].append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}})
                s = s.replace(m[0], m[1] + json.dumps(d, ensure_ascii=False) + m[3]); done = True; break
        r.must(done, f"{path}: FAQ data")
    s = re.sub(r'("dateModified": ")2026-\d\d-\d\d"', rf'\g<1>{DAY}"', s)
    shown = ("Last updated: " if path.startswith("en/") else "آخر تحديث: ") + DATE["en/" if path.startswith("en/") else ""]
    s = re.sub(r'<time datetime="2026-\d\d-\d\d">(?:Last updated|آخر تحديث):[^<]*</time>', f'<time datetime="{DAY}">{shown}</time>', s)
    r.write(path, s)


edit("whitening-cost.html", [('<h1 class="display h1">سعر تبييض الأسنان</h1>', '<h1 class="display h1">سعر تبييض الأسنان في 6 أكتوبر</h1>')])
edit("en/whitening-cost.html", [('<h1 class="display h1">Teeth Whitening Cost</h1>', '<h1 class="display h1">Teeth Whitening Cost in 6th of October</h1>')])
edit("teeth-whitening.html",
     [("النتيجة بتفضل قد إيه؟", "نتيجة تبييض الأسنان بتفضل قد إيه؟"), ("التبييض آمن على المينا؟", "تبييض الأسنان آمن على المينا؟")],
     [("فين أعمل تبييض أسنان في 6 أكتوبر أو الشيخ زايد؟", "في عيادة إنهانسد لطب الأسنان، ويست جيت بيزنس هب، الدور الثاني، عيادة 317، الحي الأول، مدينة 6 أكتوبر، وقريبة من الشيخ زايد. بنكشف على سنانك ولثتك الأول، ود. أحمد ناصر وفريق العيادة بيتابعوا الجلسة. من السبت للخميس من 2 لـ 10 مساءً، والحجز على واتساب 010 33522085.")])
edit("en/teeth-whitening.html",
     [("How long does it last?", "How long does professional teeth whitening last?"), ("Is it safe for enamel?", "Is teeth whitening safe for enamel?")],
     [("Where can I get teeth whitening in 6th of October or Sheikh Zayed?", "At Enhanced Dental Clinic, Westgate Business Hub, 2nd floor, Clinic 317, 1st District, 6th of October City, close to Sheikh Zayed. We check your teeth and gums first, and Dr. Ahmed Nasser and the clinic team supervise the session. Open Saturday to Thursday, 2 PM to 10 PM. Book on WhatsApp at 010 33522085.")])
edit("sensitivity-after-teeth-whitening.html",
     faq=[("سناني حساسة أصلًا، ينفع أعمل تبييض؟", "ممكن، بعد كشف نعرف منه سبب الحساسية. لو السبب تسوس أو شرخ أو مشكلة لثة، بنعالجه الأول. ولو الحساسية بسيطة، الدكتور بيقولك إذا كان التبييض مناسب وإزاي تستعد له.")],
     section=("<h2>إمتى تكلم الدكتور فورًا؟</h2>", '<h2 id="already-sensitive">سنانك حساسة أصلًا وعايز تبيّض؟</h2><ul><li>قول للدكتور قبل الجلسة: إيه اللي بيوجعك، وفي أنهي سنة، ومن إمتى.</li><li>بنكشف على السبب الأول. التسوس والشرخ والحشو المكسور والتهاب اللثة بيتعالجوا قبل التبييض.</li><li>لو الحساسية بسيطة ومفيش مشكلة محتاجة علاج، الدكتور ممكن ينصحك بمعجون للسنان الحساسة قبل الجلسة بفترة.</li><li>ولو التبييض مش مناسب ليك دلوقتي، هنقولك كده ونشرحلك البدائل.</li></ul>'))
edit("en/sensitivity-after-teeth-whitening.html",
     faq=[("My teeth are already sensitive. Can I have them whitened?", "Possibly, after an examination to find out why they are sensitive. If the cause is decay, a crack or a gum problem, we treat that first. If the sensitivity is mild, the dentist tells you whether whitening suits you and how to prepare.")],
     section=("<h2>When to call the dentist straight away</h2>", '<h2 id="already-sensitive">Already have sensitive teeth and want to whiten?</h2><ul><li>Tell the dentist before the session what sets it off, which tooth it is and when it started.</li><li>We look for the cause first. Decay, cracks, broken fillings and gum inflammation are treated before whitening.</li><li>If the sensitivity is mild and nothing needs treatment, the dentist may suggest a toothpaste for sensitive teeth for a while before the session.</li><li>If whitening isn\'t right for you now, we will say so and explain the alternatives.</li></ul>'))
for path in ("night-guard-bruxism-6-october.html", "en/night-guard-bruxism-6-october.html"):  # same leftover on the 28 Dec page
    r.write(path, no_template_service(r.read(path)))
print("scaling-or-whitening: page pair live; whitening, price and sensitivity pages extended (AR/EN)")

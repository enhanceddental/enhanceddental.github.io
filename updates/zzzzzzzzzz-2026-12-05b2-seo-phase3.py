#!/usr/bin/env python3
"""SEO phase 3 (approved by the owner, 5 Dec 2026). Idempotent.

1. Invisalign removed everywhere (owner: not offered as a brand). "Clear aligners" stays.
2. 18 meta descriptions trimmed to <= 160 characters (they were cut off in Google).
3. Location added to the H1 of 16 core treatment pages, AR + EN.
4. New AR + EN pages: patient reviews, whitening cost, wisdom tooth removal,
   dental bridges, dentures (Dr. Salah El Din, per owner).
Runs after the whitening-price script (05a) and before the case-photos script (05c)."""
import html, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import artgen_lib as L

root = sys.argv[1] if len(sys.argv) > 1 else "public"


def rd(p):
    return open(p, encoding="utf-8").read()


def wr(p, s):
    open(p, "w", encoding="utf-8").write(s)


def all_files():
    for d, _, fs in os.walk(root):
        for f in fs:
            if f.endswith(".html") or f == "llms.txt":
                yield os.path.join(d, f)


# ------------------------------------------------------------------ 1. Invisalign
INV = [
    ("Invisalign is one brand of clear aligners. We offer Invisalign and other clear aligner systems; the orthodontist explains which suits your case and why.",
     "No. There are different clear aligner systems, and the orthodontist explains which one suits your case and why."),
    ("Is Invisalign the same as clear aligners?", "Are all clear aligners the same?"),
    (" We offer Invisalign and other clear aligner systems, planned and supervised by our orthodontists.",
     " They are planned and supervised by our orthodontists."),
    (", including Invisalign,", ""), (" (like Invisalign)", ""), (" (such as Invisalign)", ""),
    ("Invisalign &amp; Clear Aligners", "Clear Aligners"), ("Invisalign & Clear Aligners", "Clear Aligners"),
    ("Clear Aligners &amp; Invisalign", "Clear Aligners"), ("Clear Aligners & Invisalign", "Clear Aligners"),
    ("Invisalign and clear aligners", "Clear aligners"),
    ("إنفزلاين علامة تجارية من أنواع التقويم الشفاف. بنقدّم إنفزلاين وأنظمة تقويم شفاف تانية، وأخصائي التقويم بيشرحلك الأنسب لحالتك وليه.",
     "لا، فيه أنظمة تقويم شفاف مختلفة، وأخصائي التقويم بيشرحلك الأنسب لحالتك وليه."),
    ("إنفزلاين هو هو التقويم الشفاف؟", "هل كل أنواع التقويم الشفاف زي بعض؟"),
    (". ونقدم إنفزلاين وأنظمة تقويم شفاف أخرى، بخطة", "، بخطة"),
    ("، ومنه إنفزلاين،", "،"), (" (مثل إنفزلاين)", ""),
    ("إنفزلاين والتقويم الشفاف", "التقويم الشفاف"), ("التقويم الشفاف وإنفزلاين", "التقويم الشفاف"),
]
ENC = [(urllib.parse.quote(" & Invisalign", safe=""), ""), (urllib.parse.quote(" وإنفزلاين", safe=""), ""),
       (urllib.parse.quote("وإنفزلاين", safe=""), "")]
for p in all_files():
    s = t = rd(p)
    for a, b in INV:
        t = t.replace(a, b)
    for a, b in ENC:
        t = t.replace(a, b)
    if t != s:
        wr(p, t)

# ------------------------------------------------------------------ 2. meta descriptions
DESC = {
    "is-it-a-dental-emergency.html": "سن سقطت أو انكسرت، تورم، نزيف بعد الخلع، أو حشو سقط؟ ما يحتاج إلى طبيب فورًا وما يمكنه الانتظار، والإسعاف الأولي. خط طوارئ 24 ساعة في 6 أكتوبر.",
    "do-dental-implants-hurt.html": "هل زراعة الأسنان مؤلمة؟ ما تشعر به أثناء الزراعة بالتخدير الموضعي وفي الأيام الأولى بعدها، وكيف تخفف الإحساس، ومتى تتصل بالطبيب. إنهانسد، 6 أكتوبر.",
    "general-dentistry.html": "طب الأسنان العام في إنهانسد، 6 أكتوبر: كشف وأشعة، وتنظيف جير، وحشو، وعلاج ألم الأسنان واللثة لكل الأسرة. من السبت إلى الخميس، 2–10 مساءً.",
    "replace-old-crown.html": "متى يحتاج التلبيس القديم إلى تغيير؟ خط داكن عند اللثة، أو فراغ، أو تسوس عند الحافة، أو كسر أو ألم، وماذا يحدث عند تغييره في إنهانسد، 6 أكتوبر.",
    "teeth-whitening.html": "تبييض الأسنان بالليزر في العيادة تحت إشراف الطبيب، يبدأ من 3,000 جنيه. ويست جيت بيزنس هب، 6 أكتوبر، قرب الشيخ زايد. شاهد حالة قبل وبعد واحجز عبر واتساب.",
    "book.html": "احجز موعدك في عيادة إنهانسد لطب الأسنان، ويست جيت بيزنس هب، 6 أكتوبر، عبر واتساب وستؤكد العيادة الموعد. من السبت إلى الخميس، 2–10 مساءً.",
    "en/root-canal-cost.html": "Root canal treatment at Enhanced, 6th of October, from EGP 3,000. What changes the price: the tooth, number of canals, retreatment and a crown afterwards.",
    "en/signs-you-need-a-filling.html": "Sensitivity to sweets, a dark spot, food getting stuck or a rough edge? Signs of decay that may need a filling, and how we treat it in 6th of October.",
    "en/how-long-do-implants-last.html": "How long do dental implants last? What affects their lifespan, why the crown may need replacing first, and how to protect yours. Enhanced, 6th of October.",
    "en/teeth-whitening-what-to-expect.html": "What happens at a professional whitening visit: who it suits, how long results last, sensitivity, and what whitening can't change. Enhanced, 6th of October.",
    "en/general-dentistry.html": "General dentistry at Enhanced, 6th of October: check-ups, X-rays, scaling, fillings, toothache and gum care for the whole family. Open Sat–Thu, 2–10 PM.",
    "en/treatments.html": "Every dental treatment in 6th of October, each with a specialist: whitening, E.max veneers, implants, root canal, scaling, braces, kids. Written price first.",
    "en/dental-implant-care.html": "How to care for dental implants: the first days after surgery, daily cleaning, check-ups and warning signs to watch for, from our 6th of October clinic.",
    "en/teeth-whitening.html": "In-clinic laser teeth whitening from EGP 3,000, supervised by the dentist. Westgate Business Hub, 6th of October, near Sheikh Zayed. See a real before & after.",
    "en/how-often-scaling.html": "How often should you have scaling and polishing? Why it differs between people, signs you're due, and what happens at a cleaning in 6th of October.",
    "en/book.html": "Book at Enhanced Dental Clinic, Westgate Business Hub, 6th of October. Send your request on WhatsApp and we confirm your time. Open Sat–Thu, 2–10 PM.",
}
for rel, new in DESC.items():
    assert len(new) <= 160, (rel, len(new))
    p = os.path.join(root, rel)
    if not os.path.exists(p):
        continue
    s = rd(p)
    m = re.search(r'<meta name="description" content="([^"]*)"', s)
    if not m:
        continue
    old_esc = m.group(1)
    old = html.unescape(old_esc)
    if old == new:
        continue
    new_esc = html.escape(new, quote=True)
    s = s.replace('content="%s"' % old_esc, 'content="%s"' % new_esc)  # meta, og:, twitter:
    s = s.replace(json_old := '"description": "%s"' % old.replace('"', '\\"'), '"description": "%s"' % new)
    wr(p, s)

# ------------------------------------------------------------------ 3. H1 with location
H1 = {
    "teeth-whitening": ("تبييض الأسنان في 6 أكتوبر", "Teeth Whitening in 6th of October"),
    "veneers": ("الفينير وتصميم الابتسامة في 6 أكتوبر", "Veneers &amp; Smile Design in 6th of October"),
    "dental-implants": ("زراعة الأسنان في 6 أكتوبر", "Dental Implants in 6th of October"),
    "root-canal-treatment": ("حشو العصب في 6 أكتوبر", "Root Canal Treatment in 6th of October"),
    "scaling-and-polishing": ("تنظيف الجير في 6 أكتوبر", "Scaling &amp; Polishing in 6th of October"),
    "cosmetic-fillings": ("الحشوات التجميلية في 6 أكتوبر", "Cosmetic Fillings in 6th of October"),
    "extractions-wisdom-teeth": ("خلع الأسنان وضروس العقل في 6 أكتوبر", "Extractions &amp; Wisdom Teeth in 6th of October"),
    "kids-dentistry": ("أسنان الأطفال في 6 أكتوبر", "Children&#x27;s Dentistry in 6th of October"),
    "orthodontics": ("تقويم الأسنان في 6 أكتوبر", "Orthodontics (Braces) in 6th of October"),
    "emergency-dental-care": ("طوارئ الأسنان في 6 أكتوبر", "Emergency Dental Care in 6th of October"),
    "dental-crowns": ("تلبيس الأسنان (التيجان) في 6 أكتوبر", "Dental Crowns in 6th of October"),
    "hollywood-smile": ("ابتسامة هوليود في 6 أكتوبر", "Hollywood Smile in 6th of October"),
    "cosmetic-dentistry": ("تجميل الأسنان في 6 أكتوبر", "Cosmetic Dentistry in 6th of October"),
    "clear-aligners": ("التقويم الشفاف في 6 أكتوبر", "Clear Aligners in 6th of October"),
    "gum-treatment": ("علاج اللثة في 6 أكتوبر", "Gum Treatment in 6th of October"),
    "general-dentistry": ("طب الأسنان العام في 6 أكتوبر", "General Dentistry in 6th of October"),
}
for slug, (ar, en) in H1.items():
    for sub, new in (("", ar), ("en", en)):
        p = os.path.join(root, sub, slug + ".html")
        if not os.path.exists(p):
            continue
        s = rd(p)
        if '<h1 class="display h1">%s</h1>' % new in s:
            continue
        s2 = re.sub(r'<h1 class="display h1">[^<]*</h1>', '<h1 class="display h1">%s</h1>' % new, s, count=1)
        if s2 != s:
            wr(p, s2)

# ------------------------------------------------------------------ 4. new pages
L.DATE = "2026-12-05"
L.UI["en"]["updated"] = "Last updated: 5 December 2026"
L.UI["ar"]["updated"] = "آخر تحديث: 5 ديسمبر 2026"
L.UI["en"]["wa"] = "Hello, I'd like to book an appointment – "
L.UI["ar"]["wa"] = "أهلاً، عايز أحجز ميعاد – "
TEL = '<a href="tel:+201033522085" style="color:var(--gold)"><span class="ltr">010 33522085</span></a>'
GMAPS = "https://maps.google.com/?cid=12606563790575655761"
NHS_W = ("https://www.nhs.uk/conditions/teeth-whitening/", "NHS – Teeth whitening")
NHS_WT = ("https://www.nhs.uk/conditions/wisdom-tooth-removal/", "NHS – Wisdom tooth removal")
NHS_BR = ("https://www.nhs.uk/conditions/dental-bridges/", "NHS – Bridges")
NHS_DE = ("https://www.nhs.uk/conditions/dentures/", "NHS – Dentures")
GOOGLE = (GMAPS, "Enhanced Dental Clinic on Google Maps – all reviews")


def who(en, ar):
    return ('<p><a href="doctors.html" style="color:var(--gold)">Who treats you: %s</a></p>' % en,
            '<p><a href="doctors.html" style="color:var(--gold)">مين بيعالجك: %s</a></p>' % ar)


AHMED = who("Dr. Ahmed Nasser and the clinic team", "د. أحمد ناصر وفريق العيادة")
ATEF = who("Dr. Mahmoud Atef, oral surgeon &amp; implantologist", "د. محمود عاطف، جراح فم وأخصائي زراعة الأسنان")
SHADA = who("our prosthodontist, Dr. Shada Gamal", "أخصائية التركيبات د. شذى جمال")
SALAH = who("Dr. Salah El Din", "د. صلاح الدين")

# Real Google reviews, quoted as written (ellipsis = shortened), no names (public data, minimal personal info).
REV_EN = [
    ("April 2025", "An absolute amazing experience. I came here for scaling and whitening. The clinic is very clean and sterilization is on the highest standards, I'm impressed!"),
    ("August 2025", "I had my wisdom tooth removed at this clinic and the experience was excellent. The doctors were professional, the procedure was quick and almost painless, and the clinic was very clean. Highly recommended."),
    ("June 2025", "Had a few issues with my teeth, went to see Dr. Ahmed and he guided me through the whole procedures and options with 100% transparency. Cleaned my teeth with 0 pain and excellent service and hygiene."),
    ("September 2025", "I went in for a scaling, a quick check up on my teeth, and eventually I needed some restoration done. I barely waited as the doctor's timings were on the dot. … I would highly recommend this clinic due to their punctuality, professionalism and general vibe."),
    ("June 2025", "My treatment was super gentle, every appointment started exactly on time, the service was quick, and the doctor was excellent. Highly recommend!"),
    ("August 2025", "The experience at the clinic was very smooth and comfortable. Everything was explained clearly, and the procedure went without any pain or discomfort. I really appreciated the focus on patient comfort and being checked on throughout the session."),
    ("October 2025", "Excellent performance from Dr. Ahmed Nasser. Well maintained infection control. Not the last time for sure!"),
    ("November 2026", "Great experience, had a whitening session. Friendly staff. The doctor is really professional and competent. I highly recommend!"),
]
REV_AR = [
    ("مارس 2025", "دكتور أحمد ناصر فعلاً متميز، وشغله دقيق ومتقن دون أي ألم؛ العيادة راقية ومريحة للعين والنفس، وتعامل الدكتور في قمة الذوق والاحترافية.. تجربة فعلاً أكتر من رائعة!"),
    ("أغسطس 2025", "العيادة ما شاء الله مريحة ونضيفة، والدكاترة بيستقبلوا كل الأسئلة برحابة صدر وبيجاوبوا عليها بكل صبر، وبيشرحوا كل خطوة قبل ما يبلشوا. … عملت حشو عصب وقلع وزراعة، والحمد لله كل شي صار بسهولة وبدون ألم"),
    ("نوفمبر 2025", "أفضل عياده اسنان والله كان عندي حاله طوارئ الدكتور نزل مخصوص لينا في يوم اجازه وفي وقت مفهوش حد شغال. المكان نضيف فوق الوصف التعقيم ممتاز والشغل رائع"),
    ("مايو 2025", "الدكتور محترم وشاطر جدا وايده خفيفة محستش بأي الم ونتيجة التبييض والتنضيف تحفة والعيادة جميلة ونضيفة ومريحة"),
    ("أكتوبر 2025", "من احسن عيادات الأسنان الي رحتها المكان نضيف جدا ماشاءالله والدكتور شاطر اوي عملت عنده زراعة اسنان بالكامل ومحستش بي اي حاجه وكان فيه متابعه يوميا مع الدكتور"),
    ("نوفمبر 2026", "دكتور احمد ناصر من احسن دكاترة الاسنان في اكتوبر حرفيا و شغلة بروفيشنال جدا والعيادة نضيفة والاستقبال اكتر من رائع"),
    ("يناير 2026", "الصراحه احسن عيادة اتعاملت معاها وتعامل حلو جدا من اول الاستقبال لحد بعد ما بتخلص كمان وكواليتي وتعقيم واهتمام بكل تفاصيل الصراحه تحفة"),
    ("أغسطس 2025", "اول مرة اروح لدكتور أسنان و متوجعش نهائي"),
]


def quotes(items, label):
    return "".join('<blockquote style="margin:0 0 22px;padding:0 0 0 18px;border-inline-start:2px solid var(--gold)"><p>“%s”</p>'
                   '<p class="muted" style="margin:6px 0 0;font-size:.85rem">%s · %s</p></blockquote>' % (html.escape(t), label, d)
                   for d, t in items)


ARTICLES = {
 "patient-reviews": {"parent": "about",
  "en": {"title": "Patient Reviews of Enhanced Dental Clinic",
   "seo_title": "Patient Reviews | Enhanced Dental Clinic, 6th of October",
   "desc": "What patients say about Enhanced Dental Clinic, 6th of October: rated 5.0 on Google from 300+ reviews. Real reviews quoted as written, with a link to all.",
   "parent_name": "About the Clinic", "more": "About the clinic",
   "lead": "In short: Enhanced Dental Clinic is rated 5.0 on Google from more than 300 patient reviews, and every review gets a reply. Below are some of them, quoted as patients wrote them on Google. You can read every review, good or bad, on our Google Maps page.",
   "img": "clinic-reception",
   "body": """<h2>What patients mention most</h2><ul><li>Cleanliness and sterilisation (mentioned in about 100 reviews).</li><li>Treatment explained step by step before starting.</li><li>Little or no pain during treatment.</li><li>Appointments that start on time.</li></ul>
<h2>Reviews from Google</h2>""" + quotes(REV_EN, "Google review") + """<p><a href="%s" target="_blank" rel="noopener" style="color:var(--gold)">Read all reviews on Google Maps</a></p>
<h2>Been to Enhanced?</h2><p>If you were treated at Enhanced, a short, honest review helps other patients choose. Whatever your experience, you can also message us directly on WhatsApp on %s; we read every message.</p>""" % (GMAPS, TEL),
   "faqs": [("What is Enhanced Dental Clinic's Google rating?", "Enhanced Dental Clinic in Westgate Business Hub, 6th of October, is rated 5.0 on Google from more than 300 patient reviews."),
            ("Are these reviews edited?", "No. They are quoted as written on Google; where a review was long, part of it is shortened with an ellipsis (…). Patient names are not shown."),
            ("Where can I read all the reviews?", "On the clinic's Google Maps page, which shows every review, including the critical ones, with our replies.")],
   "read_next": [("doctors.html", "Our dentists"), ("gallery.html", "Smile gallery: real before and after cases"), ("how-to-choose-a-dentist-6th-of-october.html", "How to choose a dentist in 6th of October")],
   "sources": [GOOGLE]},
  "ar": {"title": "آراء المرضى في عيادة إنهانسد",
   "seo_title": "آراء المرضى | عيادة إنهانسد لطب الأسنان، 6 أكتوبر",
   "desc": "آراء المرضى في عيادة إنهانسد لطب الأسنان في 6 أكتوبر: تقييم 5.0 على جوجل من أكتر من 300 مريض. تقييمات حقيقية زي ما اتكتبت، ورابط لكل التقييمات.",
   "parent_name": "عن العيادة", "more": "عن العيادة",
   "lead": "باختصار: عيادة إنهانسد تقييمها 5.0 على جوجل من أكتر من 300 مريض، وبنرد على كل تقييم. تحت هتلاقي بعض التقييمات زي ما المرضى كتبوها على جوجل، وتقدر تقرا كل التقييمات من صفحتنا على خرائط جوجل.",
   "img": "clinic-reception",
   "body": """<h2>أكتر حاجات المرضى بيتكلموا عنها</h2><ul><li>النضافة والتعقيم (اتذكرت في حوالي 100 تقييم).</li><li>شرح العلاج خطوة بخطوة قبل البدء.</li><li>ألم قليل أو مفيش ألم أثناء العلاج.</li><li>المواعيد بتبدأ في وقتها.</li></ul>
<h2>تقييمات من جوجل</h2>""" + quotes(REV_AR, "تقييم على جوجل") + """<p><a href="%s" target="_blank" rel="noopener" style="color:var(--gold)">اقرأ كل التقييمات على خرائط جوجل</a></p>
<h2>اتعالجت عندنا؟</h2><p>لو اتعالجت في إنهانسد، تقييم قصير وصادق بيساعد مرضى تانيين يختاروا. وأيًا كانت تجربتك، تقدر تبعتلنا على واتساب %s، وبنقرا كل رسالة.</p>""" % (GMAPS, TEL),
   "faqs": [("تقييم عيادة إنهانسد على جوجل كام؟", "عيادة إنهانسد لطب الأسنان في ويست جيت بيزنس هب، 6 أكتوبر، تقييمها 5.0 على جوجل من أكتر من 300 مريض."),
            ("التقييمات دي متعدلة؟", "لا، منقولة زي ما اتكتبت على جوجل، ولو التقييم طويل بنختصر جزء منه بعلامة (…). ومش بنعرض أسامي المرضى."),
            ("أقرا كل التقييمات فين؟", "على صفحة العيادة على خرائط جوجل، وفيها كل التقييمات حتى النقدية، مع ردودنا.")],
   "read_next": [("doctors.html", "دكاترة العيادة"), ("gallery.html", "معرض الابتسامات: حالات قبل وبعد حقيقية"), ("how-to-choose-a-dentist-6th-of-october.html", "إزاي تختار دكتور أسنان في 6 أكتوبر")],
   "sources": [GOOGLE]}},

 "whitening-cost": {"parent": "teeth-whitening",
  "en": {"title": "Teeth Whitening Cost in 6th of October: From EGP 3,000",
   "seo_title": "Teeth Whitening Price in 6th of October (2026) | Enhanced",
   "desc": "In-clinic teeth whitening at Enhanced, 6th of October, starts from EGP 3,000. What the price includes, when you need scaling first, and how long results last.",
   "parent_name": "Teeth Whitening", "more": "More about teeth whitening",
   "lead": "In short: in-clinic laser teeth whitening at Enhanced Dental Clinic starts from EGP 3,000 (December 2026). The final price is confirmed after a quick check of your teeth and gums. If tartar is present, scaling and polishing (EGP 700–1,000) is done first so the whitening gel works evenly.",
   "img": "tx-whitening",
   "body": AHMED[0] + """<h2>What the price includes</h2><ul><li>A quick check of your teeth and gums before starting.</li><li>Gum protection with a barrier during the session.</li><li>Professional whitening gel applied in cycles and activated with a laser, while the dentist monitors.</li><li>A shade comparison before and after, and aftercare instructions.</li></ul>
<h2>What can change the total</h2><ul><li><strong>Scaling first:</strong> if there is tartar, scaling and polishing costs EGP 700–1,000.</li><li><strong>Fillings or crowns on front teeth:</strong> they don't change colour with whitening, so some patients later replace them to match. We explain this before you decide.</li><li><strong>Deep or internal stains:</strong> some stains respond less to whitening; the dentist tells you what to expect for your teeth.</li></ul>
<h2>At a glance</h2><ul><li>In-clinic whitening: from EGP 3,000.</li><li>Usually one session in the clinic.</li><li>Temporary sensitivity for a few days is common and usually settles on its own (<a href="sensitivity-after-teeth-whitening.html">what helps</a>).</li><li>Results vary from person to person, and depend on your habits afterwards (coffee, tea, smoking).</li><li>Open Saturday to Thursday, 2 PM to 10 PM. Book on WhatsApp or call %s.</li></ul>""" % TEL,
   "faqs": [("How much is teeth whitening in 6th of October?", "At Enhanced Dental Clinic, in-clinic laser whitening starts from EGP 3,000 (December 2026). The final price is confirmed after a quick check."),
            ("Do I need scaling before whitening?", "If there is tartar, yes. Scaling and polishing (EGP 700–1,000) is done first so the whitening works evenly."),
            ("How long does the whitening session take?", "Usually under an hour in the clinic."),
            ("Will my fillings or crowns whiten too?", "No. Fillings, crowns and veneers keep their colour, so the dentist explains this before you start."),
            ("How long do results last?", "It varies. Avoiding heavy staining from coffee, tea and smoking and following the aftercare helps the result last longer.")],
   "read_next": [("teeth-whitening.html", "Teeth whitening"), ("teeth-whitening-what-to-expect.html", "What to expect at a whitening visit"), ("sensitivity-after-teeth-whitening.html", "Sensitivity after whitening"), ("scaling-cost.html", "Scaling cost"), ("dental-prices.html", "All prices")],
   "sources": [NHS_W]},
  "ar": {"title": "سعر تبييض الأسنان في 6 أكتوبر: من 3,000 جنيه",
   "seo_title": "سعر تبييض الأسنان في 6 أكتوبر 2026 | إنهانسد",
   "desc": "تبييض الأسنان في العيادة في إنهانسد، 6 أكتوبر، يبدأ من 3,000 جنيه. السعر بيشمل إيه، وإمتى تحتاج تنظيف جير الأول، والنتيجة بتدوم قد إيه.",
   "parent_name": "تبييض الأسنان", "more": "اعرف أكتر عن تبييض الأسنان",
   "lead": "باختصار: تبييض الأسنان بالليزر في العيادة في إنهانسد بيبدأ من 3,000 جنيه (ديسمبر 2026)، والسعر النهائي بيتأكد بعد كشف سريع على الأسنان واللثة. ولو فيه جير، بنعمل تنظيف جير وتلميع (700–1,000 جنيه) الأول علشان التبييض يطلع متساوي.",
   "img": "tx-whitening",
   "body": AHMED[1] + """<h2>السعر بيشمل إيه؟</h2><ul><li>كشف سريع على الأسنان واللثة قبل البدء.</li><li>حماية اللثة بعازل أثناء الجلسة.</li><li>جل تبييض احترافي على مراحل بيتنشّط بالليزر تحت إشراف الدكتور.</li><li>مقارنة اللون قبل وبعد، وتعليمات بعد الجلسة.</li></ul>
<h2>إيه اللي ممكن يغيّر التكلفة؟</h2><ul><li><strong>تنظيف الجير الأول:</strong> لو فيه جير، التنظيف والتلميع من 700 لـ 1,000 جنيه.</li><li><strong>حشوات أو طرابيش في السنان الأمامية:</strong> لونها مش بيتغير بالتبييض، وبعض المرضى بيغيروها بعدين علشان تطابق. بنشرحلك ده قبل ما تقرر.</li><li><strong>تصبغات عميقة أو داخلية:</strong> بعض التصبغات بتستجيب أقل، والدكتور بيقولك المتوقع لسنانك.</li></ul>
<h2>باختصار</h2><ul><li>التبييض في العيادة: من 3,000 جنيه.</li><li>غالبًا جلسة واحدة في العيادة.</li><li>حساسية مؤقتة لكام يوم شيء شائع وغالبًا بتروح لوحدها (<a href="sensitivity-after-teeth-whitening.html">إيه اللي بيساعد</a>).</li><li>النتيجة بتختلف من شخص للتاني، وبتعتمد على عاداتك بعدها (القهوة والشاي والتدخين).</li><li>مفتوحين من السبت للخميس من 2 لـ 10 مساءً. احجز على واتساب أو اتصل %s.</li></ul>""" % TEL,
   "faqs": [("تبييض الأسنان بكام في 6 أكتوبر؟", "في عيادة إنهانسد، تبييض الأسنان بالليزر في العيادة بيبدأ من 3,000 جنيه (ديسمبر 2026)، والسعر النهائي بيتأكد بعد كشف سريع."),
            ("محتاج تنظيف جير قبل التبييض؟", "لو فيه جير، أيوه. التنظيف والتلميع (700–1,000 جنيه) بيتعمل الأول علشان التبييض يطلع متساوي."),
            ("جلسة التبييض بتاخد قد إيه؟", "غالبًا أقل من ساعة في العيادة."),
            ("الحشو والطرابيش هيبيضوا كمان؟", "لا، الحشو والطرابيش والفينير لونهم بيفضل زي ما هو، والدكتور بيشرحلك ده قبل ما تبدأ."),
            ("النتيجة بتدوم قد إيه؟", "بتختلف. التقليل من القهوة والشاي والتدخين واتباع التعليمات بيخلي النتيجة تدوم أطول.")],
   "read_next": [("teeth-whitening.html", "تبييض الأسنان"), ("teeth-whitening-what-to-expect.html", "إيه اللي بيحصل في جلسة التبييض"), ("sensitivity-after-teeth-whitening.html", "الحساسية بعد التبييض"), ("scaling-cost.html", "سعر تنظيف الجير"), ("dental-prices.html", "كل الأسعار")],
   "sources": [NHS_W]}},

 "wisdom-tooth-removal": {"parent": "extractions-wisdom-teeth",
  "en": {"title": "Wisdom Tooth Removal in 6th of October",
   "seo_title": "Wisdom Tooth Extraction in 6th of October | Enhanced",
   "desc": "Wisdom tooth removal in 6th of October with oral surgeon Dr. Mahmoud Atef: X-ray first, simple or surgical extraction, local anaesthetic, written aftercare.",
   "parent_name": "Extractions & Wisdom Teeth", "more": "More about extractions",
   "lead": "In short: at Enhanced Dental Clinic in 6th of October, wisdom teeth are removed by our oral surgeon, Dr. Mahmoud Atef. An X-ray comes first, to see the tooth's position and roots and decide whether a simple or a surgical extraction is needed. It's done under local anaesthetic, and you go home with written aftercare instructions. The price is given after the examination and X-ray.",
   "img": "tx-extractions",
   "body": ATEF[0] + """<h2>When does a wisdom tooth need to come out?</h2><ul><li>Repeated pain or swelling of the gum around a partly erupted wisdom tooth.</li><li>Decay in the wisdom tooth, or in the tooth next to it, that can't be cleaned or treated well.</li><li>A wisdom tooth that is pushing against or damaging the neighbouring tooth.</li><li>Infection or a cyst around the tooth seen on the X-ray.</li></ul><p>A wisdom tooth that is healthy, fully erupted and easy to clean often doesn't need removing. The X-ray and examination decide.</p>
<h2>Simple or surgical extraction</h2><ul><li><strong>Simple:</strong> the tooth is fully out of the gum and can be removed directly.</li><li><strong>Surgical:</strong> the tooth is partly or fully under the gum or bone (impacted), so a small opening in the gum is needed, and sometimes the tooth is removed in parts.</li></ul>
<h2>How it's done at Enhanced</h2><ol><li>Examination and X-ray.</li><li>The plan and price explained before starting.</li><li>Local anaesthetic, so you feel pressure but not pain.</li><li>Removal, and stitches if needed.</li><li>Written aftercare instructions, and a follow-up if needed (<a href="after-wisdom-tooth-removal.html">what to do after wisdom tooth removal</a>).</li></ol>
<h2>At a glance</h2><ul><li>Price: given after the examination and X-ray, because it depends on whether the extraction is simple or surgical.</li><li>Swelling and soreness for a few days afterwards are common.</li><li>Open Saturday to Thursday, 2 PM to 10 PM, with a 24/7 emergency line on %s.</li></ul>""" % TEL,
   "faqs": [("Who removes wisdom teeth at Enhanced?", "Our oral surgeon and implantologist, Dr. Mahmoud Atef."),
            ("How much does wisdom tooth removal cost?", "The price is given after the examination and X-ray, because it depends on whether the extraction is simple or surgical."),
            ("Does wisdom tooth removal hurt?", "It's done under local anaesthetic, so you feel pressure but not pain. Some swelling and soreness for a few days afterwards are common."),
            ("Do all wisdom teeth need to be removed?", "No. A healthy, fully erupted wisdom tooth that you can clean well often stays. The X-ray and examination decide."),
            ("What should I do after the extraction?", "Follow the written aftercare: bite on the gauze, avoid rinsing hard and smoking for the first day, eat soft food, and call us if bleeding or swelling gets worse.")],
   "read_next": [("after-wisdom-tooth-removal.html", "After wisdom tooth removal"), ("extractions-wisdom-teeth.html", "Extractions & wisdom teeth"), ("emergency-dental-care.html", "Emergency dental care"), ("doctors.html", "Our dentists")],
   "sources": [NHS_WT]},
  "ar": {"title": "خلع ضرس العقل في 6 أكتوبر",
   "seo_title": "خلع ضرس العقل العادي والجراحي في 6 أكتوبر | إنهانسد",
   "desc": "خلع ضرس العقل في 6 أكتوبر مع جراح الفم د. محمود عاطف: أشعة الأول، خلع عادي أو جراحي، بنج موضعي، وتعليمات مكتوبة بعد الخلع.",
   "parent_name": "خلع الأسنان وضروس العقل", "more": "اعرف أكتر عن خلع الأسنان",
   "lead": "باختصار: في عيادة إنهانسد في 6 أكتوبر، ضروس العقل بيخلعها جراح الفم د. محمود عاطف. الأول أشعة علشان نشوف مكان الضرس وجذوره ونحدد الخلع عادي ولا جراحي. الخلع بيتعمل ببنج موضعي، وبتروّح بتعليمات مكتوبة، والسعر بيتحدد بعد الكشف والأشعة.",
   "img": "tx-extractions",
   "body": ATEF[1] + """<h2>إمتى ضرس العقل محتاج يتخلع؟</h2><ul><li>ألم أو ورم متكرر في اللثة حوالين ضرس عقل طالع جزء منه.</li><li>تسوس في ضرس العقل أو في الضرس اللي جنبه ومش سهل يتنضف أو يتعالج كويس.</li><li>ضرس عقل بيزق أو بيأذي الضرس اللي جنبه.</li><li>التهاب أو كيس حوالين الضرس باين في الأشعة.</li></ul><p>ضرس العقل السليم الطالع كامل وسهل تنضيفه غالبًا مش محتاج يتخلع، والأشعة والكشف هما اللي بيحددوا.</p>
<h2>خلع عادي ولا جراحي؟</h2><ul><li><strong>عادي:</strong> الضرس طالع كامل من اللثة وبيتخلع مباشرة.</li><li><strong>جراحي:</strong> الضرس تحت اللثة أو العظم كله أو جزء منه (مدفون)، فبنعمل فتحة صغيرة في اللثة، وأحيانًا بيتشال على أجزاء.</li></ul>
<h2>إزاي بنعمله في إنهانسد</h2><ol><li>كشف وأشعة.</li><li>شرح الخطة والسعر قبل البدء.</li><li>بنج موضعي، فبتحس بضغط من غير ألم.</li><li>الخلع، وغرز لو محتاج.</li><li>تعليمات مكتوبة بعد الخلع، ومتابعة لو محتاج (<a href="after-wisdom-tooth-removal.html">تعمل إيه بعد خلع ضرس العقل</a>).</li></ol>
<h2>باختصار</h2><ul><li>السعر: بيتحدد بعد الكشف والأشعة، لأنه بيعتمد على الخلع عادي ولا جراحي.</li><li>ورم وألم خفيف لكام يوم بعد الخلع شيء طبيعي.</li><li>مفتوحين من السبت للخميس من 2 لـ 10 مساءً، وخط طوارئ 24 ساعة على %s.</li></ul>""" % TEL,
   "faqs": [("مين بيخلع ضروس العقل في إنهانسد؟", "جراح الفم وأخصائي الزراعة د. محمود عاطف."),
            ("خلع ضرس العقل بكام؟", "السعر بيتحدد بعد الكشف والأشعة، لأنه بيعتمد على الخلع عادي ولا جراحي."),
            ("خلع ضرس العقل بيوجع؟", "بيتعمل ببنج موضعي، فبتحس بضغط من غير ألم، وشوية ورم وألم لكام يوم بعدها شيء طبيعي."),
            ("كل ضروس العقل لازم تتخلع؟", "لا، ضرس العقل السليم الطالع كامل وسهل تنضيفه غالبًا بيفضل، والأشعة والكشف بيحددوا."),
            ("أعمل إيه بعد الخلع؟", "اتبع التعليمات المكتوبة: عض على القطنة، ما تمضمضش جامد وما تدخنش أول يوم، كُل أكل طري، وكلمنا لو النزيف أو الورم زاد.")],
   "read_next": [("after-wisdom-tooth-removal.html", "بعد خلع ضرس العقل"), ("extractions-wisdom-teeth.html", "خلع الأسنان وضروس العقل"), ("emergency-dental-care.html", "طوارئ الأسنان"), ("doctors.html", "دكاترة العيادة")],
   "sources": [NHS_WT]}},

 "dental-bridges": {"parent": "dental-crowns",
  "en": {"title": "Dental Bridges in 6th of October",
   "seo_title": "Dental Bridge in 6th of October | Enhanced Dental Clinic",
   "desc": "A dental bridge replaces a missing tooth with a false tooth fixed to crowns on the teeth beside it. Who it suits and bridge vs implant, in 6th of October.",
   "parent_name": "Dental Crowns", "more": "More about crowns",
   "lead": "In short: a dental bridge replaces one or more missing teeth with a false tooth held by crowns on the teeth on either side of the gap. It is fixed, so you don't take it out. At Enhanced Dental Clinic in 6th of October, bridges are planned by our prosthodontist after an examination and X-ray, and the price is given after the examination.",
   "img": "clinic-treatment",
   "body": SHADA[0] + """<h2>Who a bridge suits</h2><ul><li>One or a few missing teeth, with healthy, strong teeth on both sides of the gap.</li><li>Patients who prefer a fixed option and don't want, or can't have, an implant.</li><li>The neighbouring teeth already need crowns, so preparing them is less of a trade-off.</li></ul>
<h2>Bridge or implant?</h2><p>A bridge needs the teeth on both sides to be filed down for crowns, while an implant replaces the missing root without touching the neighbours. A bridge is usually faster to finish, with no surgery. The right choice depends on the neighbouring teeth, the bone and your preference; see <a href="implant-vs-bridge-vs-denture.html">implant vs bridge vs denture</a>.</p>
<h2>How a bridge is made</h2><ol><li>Examination and X-ray of the gap and the supporting teeth.</li><li>The supporting teeth are shaped under local anaesthetic, and impressions or a scan are taken.</li><li>A temporary bridge protects the teeth while the final bridge is made.</li><li>The final bridge is checked for fit, bite and colour, then fixed in place.</li></ol>
<h2>Looking after a bridge</h2><ul><li>Clean under the false tooth every day with floss threaders or an interdental brush.</li><li>Regular check-ups and scaling to protect the supporting teeth and gums.</li></ul>
<h2>At a glance</h2><ul><li>Price: given after the examination, because it depends on the number of teeth and the material.</li><li>Usually two or more visits.</li><li>Open Saturday to Thursday, 2 PM to 10 PM. Book on WhatsApp or call %s.</li></ul>""" % TEL,
   "faqs": [("What is a dental bridge?", "A fixed replacement for one or more missing teeth: a false tooth held by crowns on the teeth either side of the gap."),
            ("How much is a dental bridge at Enhanced?", "The price is given after the examination, because it depends on how many teeth are involved and the material."),
            ("Is a bridge better than an implant?", "Neither is better for everyone. A bridge is faster with no surgery but needs the neighbouring teeth shaped; an implant leaves them untouched. The dentist explains which suits you."),
            ("How many visits does a bridge take?", "Usually two or more: one to prepare the teeth and take impressions, and one to fit the final bridge."),
            ("How do I clean under a bridge?", "With floss threaders or a small interdental brush every day, plus regular check-ups.")],
   "read_next": [("implant-vs-bridge-vs-denture.html", "Implant vs bridge vs denture"), ("dental-crowns.html", "Dental crowns"), ("dental-implants.html", "Dental implants"), ("dentures.html", "Dentures")],
   "sources": [NHS_BR]},
  "ar": {"title": "كوبري الأسنان في 6 أكتوبر",
   "seo_title": "كوبري الأسنان في 6 أكتوبر | تعويض السنة المفقودة – إنهانسد",
   "desc": "كوبري الأسنان بيعوض السنة المفقودة بسنة صناعية مثبتة على طرابيش على السنتين اللي جنبها. بيتعمل إزاي، يناسب مين، والفرق بينه وبين الزرعة، في 6 أكتوبر.",
   "parent_name": "تلبيس الأسنان", "more": "اعرف أكتر عن التلبيس",
   "lead": "باختصار: الكوبري بيعوض سنة أو أكتر مفقودة بسنة صناعية مثبتة على طرابيش على السنان اللي على جانبي الفراغ، وهو ثابت ومش بيتشال. في عيادة إنهانسد في 6 أكتوبر، الكوبري بتخطط له أخصائية التركيبات بعد كشف وأشعة، والسعر بيتحدد بعد الكشف.",
   "img": "clinic-treatment",
   "body": SHADA[1] + """<h2>الكوبري يناسب مين؟</h2><ul><li>سنة أو كام سنة مفقودة، والسنان اللي على الجانبين سليمة وقوية.</li><li>اللي بيفضّل حل ثابت ومش عايز أو مش مناسب له زراعة.</li><li>لو السنان اللي جنب الفراغ محتاجة طرابيش أصلًا.</li></ul>
<h2>كوبري ولا زرعة؟</h2><p>الكوبري محتاج برد السنتين اللي على الجانبين علشان الطرابيش، أما الزرعة فبتعوض الجذر المفقود من غير ما تلمس السنان اللي جنبها. الكوبري غالبًا بيخلص أسرع ومن غير جراحة. الاختيار بيعتمد على السنان المجاورة والعظم ورغبتك؛ شوف <a href="implant-vs-bridge-vs-denture.html">زرعة ولا كوبري ولا طقم</a>.</p>
<h2>الكوبري بيتعمل إزاي؟</h2><ol><li>كشف وأشعة على الفراغ والسنان الحاملة.</li><li>برد السنان الحاملة ببنج موضعي، وأخد مقاسات.</li><li>كوبري مؤقت بيحمي السنان لحد ما الكوبري النهائي يجهز.</li><li>تجربة الكوبري النهائي للمقاس والعضة واللون، وبعدين تثبيته.</li></ol>
<h2>العناية بالكوبري</h2><ul><li>نضّف تحت السنة الصناعية كل يوم بخيط مخصوص أو فرشاة بين الأسنان.</li><li>كشف وتنظيف جير بانتظام لحماية السنان الحاملة واللثة.</li></ul>
<h2>باختصار</h2><ul><li>السعر: بيتحدد بعد الكشف، لأنه بيعتمد على عدد السنان والخامة.</li><li>غالبًا زيارتين أو أكتر.</li><li>مفتوحين من السبت للخميس من 2 لـ 10 مساءً. احجز على واتساب أو اتصل %s.</li></ul>""" % TEL,
   "faqs": [("يعني إيه كوبري أسنان؟", "تعويض ثابت لسنة أو أكتر مفقودة: سنة صناعية مثبتة على طرابيش على السنان اللي على جانبي الفراغ."),
            ("الكوبري بكام في إنهانسد؟", "السعر بيتحدد بعد الكشف، لأنه بيعتمد على عدد السنان والخامة."),
            ("الكوبري أحسن ولا الزرعة؟", "مفيش واحد أحسن للكل. الكوبري أسرع ومن غير جراحة بس محتاج برد السنان المجاورة، والزرعة مش بتلمسها. الدكتور بيشرحلك الأنسب ليك."),
            ("الكوبري بياخد كام زيارة؟", "غالبًا زيارتين أو أكتر: واحدة لتجهيز السنان والمقاسات، وواحدة لتركيب الكوبري النهائي."),
            ("أنضف تحت الكوبري إزاي؟", "بخيط مخصوص أو فرشاة صغيرة بين الأسنان كل يوم، مع كشف دوري.")],
   "read_next": [("implant-vs-bridge-vs-denture.html", "زرعة ولا كوبري ولا طقم؟"), ("dental-crowns.html", "تلبيس الأسنان"), ("dental-implants.html", "زراعة الأسنان"), ("dentures.html", "طقم الأسنان")],
   "sources": [NHS_BR]}},

 "dentures": {"parent": "treatments",
  "en": {"title": "Dentures in 6th of October: Full and Partial",
   "seo_title": "Dentures in 6th of October | Full & Partial – Enhanced",
   "desc": "Full and partial dentures in 6th of October with Dr. Salah El Din: how dentures are made, getting used to them, care, and dentures vs implants or bridges.",
   "parent_name": "Treatments", "more": "All treatments",
   "lead": "In short: dentures are removable replacements for missing teeth. A full denture replaces all the teeth in a jaw; a partial denture replaces some and clips onto your remaining teeth. At Enhanced Dental Clinic in 6th of October, dentures are made by Dr. Salah El Din after an examination, and the price is given after the examination.",
   "img": "clinic-treatment",
   "body": SALAH[0] + """<h2>Full or partial denture?</h2><ul><li><strong>Full (complete) denture:</strong> when all the teeth in the upper or lower jaw are missing. It rests on the gums.</li><li><strong>Partial denture:</strong> when some teeth remain. It fills the gaps and is held by clasps on the natural teeth.</li></ul>
<h2>How dentures are made</h2><ol><li>Examination, and treatment of any remaining teeth or gums first.</li><li>Impressions and bite records.</li><li>A try-in, so you see the shape, colour and fit before the final denture is made.</li><li>Fitting, with adjustments in the following visits for comfort.</li></ol>
<h2>Getting used to a denture</h2><ul><li>It can feel bulky at first, and speech and chewing take some practice.</li><li>Start with soft food cut into small pieces.</li><li>Sore spots are common in the first weeks; adjustments at the clinic help.</li></ul>
<h2>Looking after dentures</h2><ul><li>Take them out and clean them every day, and rinse after eating.</li><li>Brush your gums and any remaining teeth.</li><li>Regular check-ups, because the gums and bone change over time and the fit may need adjusting.</li></ul>
<h2>Denture, bridge or implant?</h2><p>Dentures are usually the most affordable way to replace many teeth. Bridges and implants are fixed. The choice depends on how many teeth are missing, your gums and bone, and your budget; see <a href="implant-vs-bridge-vs-denture.html">implant vs bridge vs denture</a>.</p>
<h2>At a glance</h2><ul><li>Price: given after the examination.</li><li>Several visits, from impressions to fitting and adjustments.</li><li>Open Saturday to Thursday, 2 PM to 10 PM. Book on WhatsApp or call %s.</li></ul>""" % TEL,
   "faqs": [("Who makes dentures at Enhanced?", "Dentures at Enhanced Dental Clinic are made by Dr. Salah El Din."),
            ("How much do dentures cost?", "The price is given after the examination, because it depends on whether you need a full or partial denture and the type."),
            ("How long does it take to get used to dentures?", "Usually a few weeks. Speech and chewing improve with practice, and adjustments help with sore spots."),
            ("Should I sleep with my dentures in?", "Your dentist will advise you, but taking them out at night usually gives the gums a rest; clean them before storing."),
            ("Is a denture or an implant better?", "It depends on how many teeth are missing, your gums and bone, and your budget. The dentist explains the options.")],
   "read_next": [("implant-vs-bridge-vs-denture.html", "Implant vs bridge vs denture"), ("dental-bridges.html", "Dental bridges"), ("dental-implants.html", "Dental implants"), ("dental-implant-cost.html", "Implant cost")],
   "sources": [NHS_DE]},
  "ar": {"title": "طقم الأسنان في 6 أكتوبر: كامل وجزئي",
   "seo_title": "طقم أسنان في 6 أكتوبر | كامل وجزئي – إنهانسد",
   "desc": "طقم أسنان كامل وجزئي في 6 أكتوبر مع د. صلاح الدين: الطقم بيتعمل إزاي، التعود عليه، العناية بيه، والفرق بينه وبين الزرعة والكوبري.",
   "parent_name": "العلاجات", "more": "كل العلاجات",
   "lead": "باختصار: طقم الأسنان تعويض متحرك للسنان المفقودة. الطقم الكامل بيعوض كل سنان الفك، والجزئي بيعوض بعضها وبيتثبت على السنان الطبيعية. في عيادة إنهانسد في 6 أكتوبر، الأطقم بيعملها د. صلاح الدين بعد الكشف، والسعر بيتحدد بعد الكشف.",
   "img": "clinic-treatment",
   "body": SALAH[1] + """<h2>طقم كامل ولا جزئي؟</h2><ul><li><strong>طقم كامل:</strong> لما كل سنان الفك العلوي أو السفلي مفقودة، وبيرتكز على اللثة.</li><li><strong>طقم جزئي:</strong> لما فيه سنان باقية، بيملا الفراغات وبيتثبت بمشابك على السنان الطبيعية.</li></ul>
<h2>الطقم بيتعمل إزاي؟</h2><ol><li>كشف، وعلاج أي سنان أو لثة محتاجة علاج الأول.</li><li>أخد مقاسات وتسجيل العضة.</li><li>تجربة الطقم علشان تشوف الشكل واللون والمقاس قبل النهائي.</li><li>التركيب، وتظبيطات في الزيارات اللي بعدها علشان يبقى مريح.</li></ol>
<h2>التعود على الطقم</h2><ul><li>ممكن تحسه كبير في الأول، والكلام والمضغ محتاجين شوية تمرين.</li><li>ابدأ بأكل طري ومقطع حتت صغيرة.</li><li>أماكن ملتهبة في أول أسابيع شيء شائع، والتظبيط في العيادة بيحلها.</li></ul>
<h2>العناية بالطقم</h2><ul><li>اقلعه ونضفه كل يوم، واشطفه بعد الأكل.</li><li>نضّف اللثة وأي سنان باقية بالفرشاة.</li><li>كشف دوري، لأن اللثة والعظم بيتغيروا مع الوقت والطقم ممكن يحتاج تظبيط.</li></ul>
<h2>طقم ولا كوبري ولا زرعة؟</h2><p>الطقم غالبًا أوفر طريقة لتعويض سنان كتير، والكوبري والزرعة ثابتين. الاختيار بيعتمد على عدد السنان المفقودة واللثة والعظم والميزانية؛ شوف <a href="implant-vs-bridge-vs-denture.html">زرعة ولا كوبري ولا طقم</a>.</p>
<h2>باختصار</h2><ul><li>السعر: بيتحدد بعد الكشف.</li><li>كذا زيارة من المقاسات للتركيب والتظبيط.</li><li>مفتوحين من السبت للخميس من 2 لـ 10 مساءً. احجز على واتساب أو اتصل %s.</li></ul>""" % TEL,
   "faqs": [("مين بيعمل أطقم الأسنان في إنهانسد؟", "أطقم الأسنان في عيادة إنهانسد بيعملها د. صلاح الدين."),
            ("طقم الأسنان بكام؟", "السعر بيتحدد بعد الكشف، لأنه بيعتمد على الطقم كامل ولا جزئي ونوعه."),
            ("التعود على الطقم بياخد قد إيه؟", "غالبًا كام أسبوع، والكلام والمضغ بيتحسنوا بالتمرين، والتظبيط بيساعد في الأماكن الملتهبة."),
            ("أنام بالطقم؟", "الدكتور هيقولك، بس غالبًا قلعه بالليل بيريّح اللثة، ونضفه قبل ما تحفظه."),
            ("الطقم أحسن ولا الزرعة؟", "بيعتمد على عدد السنان المفقودة واللثة والعظم والميزانية، والدكتور بيشرحلك الاختيارات.")],
   "read_next": [("implant-vs-bridge-vs-denture.html", "زرعة ولا كوبري ولا طقم؟"), ("dental-bridges.html", "كوبري الأسنان"), ("dental-implants.html", "زراعة الأسنان"), ("dental-implant-cost.html", "سعر زراعة الأسنان")],
   "sources": [NHS_DE]}},
}

LINKS = [
    ("teeth-whitening", "whitening-cost"), ("dental-prices", "whitening-cost"), ("teeth-whitening-what-to-expect", "whitening-cost"),
    ("extractions-wisdom-teeth", "wisdom-tooth-removal"), ("after-wisdom-tooth-removal", "wisdom-tooth-removal"),
    ("dental-crowns", "dental-bridges"), ("implant-vs-bridge-vs-denture", "dental-bridges"), ("implant-vs-bridge-vs-denture", "dentures"),
    ("dental-implants", "dentures"), ("dental-implant-cost", "dentures"),
    ("about", "patient-reviews"), ("how-to-choose-a-dentist-6th-of-october", "patient-reviews"), ("doctors", "patient-reviews"),
]
L.run(root, ARTICLES, LINKS)
print("seo phase 3 done")

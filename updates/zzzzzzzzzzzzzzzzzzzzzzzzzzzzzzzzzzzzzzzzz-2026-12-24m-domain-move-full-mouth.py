"""24 Dec 2026: search authority round.
1. sitemap-moved.xml lists the 75 addresses that lived on enhanceddental.github.io before the 1 Dec move, so Google
   recrawls them and sees the 301s (nine priority pages are still held under the old address in its index).
2. ProfilePage dates get a time and zone: Search Console flags date-only values as invalid.
3. New page pair: full-mouth rehabilitation, the one offered service without a page. Published prices only.
4. Small fixes: first gallery photo no longer lazy-loaded, one vague link text, one broken Arabic phrase.
Idempotent; stops the build on a missing anchor."""
import sys, re, json, pathlib, html, urllib.parse

root = pathlib.Path(sys.argv[1])
SITE, OLD_SITE = "https://enhanceddentalclinic.com/", "https://enhanceddental.github.io/"
TPL, NEW, DAY = "dental-bridges", "full-mouth-rehabilitation", "2026-12-24"
GOLD = 'style="color:var(--gold)"'
SOURCE = ("https://gotoapro.org/full-mouth-reconstruction", "American College of Prosthodontists – Full mouth reconstruction")
OLD_PATHS = """
.
treatments.html
gallery.html
about.html
doctors.html
contact.html
book.html
teeth-whitening.html
veneers.html
dental-implants.html
root-canal-treatment.html
scaling-and-polishing.html
cosmetic-fillings.html
extractions-wisdom-teeth.html
kids-dentistry.html
orthodontics.html
emergency-dental-care.html
dental-crowns.html
hollywood-smile.html
cosmetic-dentistry.html
clear-aligners.html
sensitivity-after-teeth-whitening.html
after-wisdom-tooth-removal.html
veneers-vs-lumineers.html
do-dental-implants-hurt.html
does-scaling-damage-enamel.html
clear-aligners-vs-braces.html
fixed-vs-removable-hollywood-smile.html
toothache-at-night.html
root-canal-cost.html
is-it-a-dental-emergency.html
tooth-nerve-inflammation.html
dentist-6th-of-october.html
dentist-sheikh-zayed.html
en/
en/treatments.html
en/gallery.html
en/about.html
en/doctors.html
en/contact.html
en/book.html
en/teeth-whitening.html
en/veneers.html
en/dental-implants.html
en/root-canal-treatment.html
en/scaling-and-polishing.html
en/cosmetic-fillings.html
en/extractions-wisdom-teeth.html
en/kids-dentistry.html
en/orthodontics.html
en/emergency-dental-care.html
en/dental-crowns.html
en/hollywood-smile.html
en/cosmetic-dentistry.html
en/clear-aligners.html
en/sensitivity-after-teeth-whitening.html
en/after-wisdom-tooth-removal.html
en/veneers-vs-lumineers.html
en/do-dental-implants-hurt.html
en/does-scaling-damage-enamel.html
en/clear-aligners-vs-braces.html
en/fixed-vs-removable-hollywood-smile.html
en/toothache-at-night.html
en/root-canal-cost.html
en/is-it-a-dental-emergency.html
en/tooth-nerve-inflammation.html
en/dentist-6th-of-october.html
en/dentist-sheikh-zayed.html
privacy.html
dental-implant-cost.html
en/dental-implant-cost.html
gum-treatment.html
en/gum-treatment.html
veneers-cost.html
en/veneers-cost.html
""".split()
changed = set()


def must(ok, msg):
    if not ok: raise SystemExit("full-mouth: " + msg)


def read(path): return (root / path).read_text(encoding="utf-8")


def write(path, s):
    p = root / path
    if not p.exists() or p.read_text(encoding="utf-8") != s:
        p.write_text(s, encoding="utf-8"); changed.add(path)


def esc(t): return html.escape(t, quote=False).replace("'", "&#x27;")
def attr(t): return html.escape(t, quote=True)
def ldjson(d): return f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>'


def once(s, old, new, what):
    if new in s: return s
    must(s.count(old) == 1, f"{what}: expected 1 match, got {s.count(old)}: {old[:60]!r}")
    return s.replace(old, new)


def sub1(pat, rep, s, what):
    s, n = re.subn(pat, lambda m: rep, s, count=1, flags=re.S)
    must(n == 1, f"{what} not found"); return s


# 1. Old-address sitemap
must(len(OLD_PATHS) == 75, f"expected 75 old addresses, got {len(OLD_PATHS)}")
write("sitemap-moved.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + "".join(f"<url><loc>{OLD_SITE}{'' if p == '.' else p}</loc><lastmod>2026-12-01</lastmod></url>\n" for p in OLD_PATHS) + "</urlset>\n")
line = f"Sitemap: {SITE}sitemap.xml"
write("robots.txt", once(read("robots.txt"), line, f"{line}\nSitemap: {SITE}sitemap-moved.xml", "robots.txt"))

# 2. ProfilePage dates
for p in root.rglob("*.html"):
    s = p.read_text(encoding="utf-8")
    if '"ProfilePage"' in s:
        write(str(p.relative_to(root)), re.sub(
            r'<script type="application/ld\+json">(?:(?!</script>).)*"ProfilePage".*?</script>',
            lambda m: re.sub(r'("date(?:Created|Modified)": ?"\d{4}-\d\d-\d\d)"', r'\1T12:00:00+02:00"', m[0]), s, flags=re.S))

# 3. Full-mouth rehabilitation pages
def table(head, rows):
    return ('<div class="table-wrap"><table class="price-table"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")


def case(pre, alt, cap, note, link):
    i = f"{pre}assets/img/case-3"
    return (f'<figure class="rv" style="margin:8px 0 12px;max-width:440px"><div class="frame"><picture><source type="image/webp" srcset="{i}-480.webp 480w, {i}.webp 1080w" '
            f'sizes="(max-width: 700px) 100vw, 440px"><img src="{i}.jpg" alt="{alt}" loading="lazy" decoding="async" width="1080" height="1350"></picture></div>'
            f'<figcaption class="cap">{cap}</figcaption></figure><p class="muted" style="margin:0 0 28px">{note} <a href="gallery.html" {GOLD}>{link}</a></p>')


def a(page, text): return f'<a href="{page}.html" {GOLD}>{text}</a>'


PAGES = {
 "": dict(
  lang="ar", title="إعادة تأهيل الفم بالكامل في مصر | عيادة إنهانسد",
  desc="إعادة تأهيل الفم بالكامل في 6 أكتوبر: خطة واحدة تجمع التركيبات والزراعة وعلاج الجذور، بأسعار منشورة لكل جزء ومدة واضحة للمقيمين والقادمين من الخارج.",
  h1="إعادة تأهيل الفم بالكامل", crumb="إعادة تأهيل الفم بالكامل", parent="العلاجات", home="الرئيسية", ghost="Full Mouth",
  lead="باختصار: إعادة تأهيل الفم بالكامل هي ترميم أو تعويض معظم الأسنان أو جميعها ضمن خطة واحدة، لاستعادة المضغ والإطباق والمظهر معًا. في عيادة إنهانسد في 6 أكتوبر يشترك في الخطة أطباء التركيبات والزراعة وعلاج الجذور، وتتسلّم الخطوات والتكلفة مكتوبة قبل أن تبدأ.",
  body=f'''<p>{a("dr-shada-gamal", "طبيبة التركيبات: د. شذى جمال")}</p>
<h2>من يحتاج إلى إعادة تأهيل كاملة؟</h2><ul><li>من فقد عددًا من أسنانه ولم يعد يمضغ براحة.</li><li>من لديه حشوات كبيرة أو تيجان قديمة تتلف واحدة بعد أخرى.</li><li>من تآكلت أسنانه أو قصرت أو تشققت بسبب الجزّ عليها.</li><li>من وُلد بمشكلة في تكوّن المينا أو العاج.</li></ul><p>وإذا كانت المشكلة في سنّ أو اثنتين، أو في لون الأسنان الأمامية فقط، فغالبًا يكفيك علاج أصغر مثل {a("dental-crowns", "التاج")} أو {a("veneers", "الفينير")}، وسنخبرك بذلك.</p>
<h2>ما الفرق بينها وبين ابتسامة هوليوود؟</h2><p>{a("hollywood-smile", "ابتسامة هوليوود")} علاج تجميلي يركّز على الأسنان الظاهرة عند الابتسام. أما إعادة التأهيل الكاملة فتبدأ من الوظيفة: صحة اللثة والجذور، وطريقة إطباق الفكين، ثم الشكل. ولهذا تشمل الأسنان الخلفية أيضًا، وتستغرق وقتًا أطول.</p>
<h2>من يتولى حالتك؟</h2><ul><li><b>د. شذى جمال، التركيبات:</b> الإطباق والتيجان والجسور والشكل النهائي.</li><li><b>د. محمود عاطف، زراعة الأسنان:</b> {a("dental-implants", "تعويض الأسنان المفقودة بالزرعات")}، وتقييم العظم.</li><li><b>د. مؤمن جبر، علاج الجذور:</b> {a("root-canal-treatment", "علاج عصب الأسنان")} التي يمكن الحفاظ عليها.</li></ul><p>يشترك في كل خطة من تحتاج إليه حالتك فقط.</p>
<h2>حالة من عيادتنا</h2>{case("", "قبل وبعد: إعادة تأهيل الفم بالكامل في عيادة إنهانسد", "إعادة تأهيل الفم بالكامل: د. أحمد ناصر ود. شذى جمال", "منشورة بموافقة المريض. كل حالة مختلفة، وتختلف النتيجة من شخص إلى آخر.", "شاهد حالات أخرى")}
<h2>مراحل العلاج</h2><ol><li><b>الكشف والأشعة:</b> فحص كل سنّ واللثة والإطباق، ثم مناقشة ما يزعجك وما تتوقعه.</li><li><b>خطة مكتوبة:</b> ما يمكن الحفاظ عليه، وما يحتاج إلى تعويض، والترتيب والمدة والتكلفة.</li><li><b>علاج الأساس:</b> تنظيف الجير وعلاج اللثة والتسوس والجذور قبل أي تركيبات.</li><li><b>الزراعة عند الحاجة:</b> توضع الزرعات ثم تُترك لتلتئم مع العظم.</li><li><b>التركيبات المؤقتة:</b> تجرّب بها الشكل والنطق والمضغ، ونعدّل قبل التركيبات النهائية.</li><li><b>التركيبات النهائية:</b> تُجرّب ويُضبط الإطباق ثم تُثبّت.</li><li><b>المتابعة:</b> كشف دوري، وواقٍ ليلي إذا كنت تجزّ على أسنانك.</li></ol>
<h2 id="time">كم تستغرق؟</h2><p>تعتمد المدة على عدد الأسنان وعلى الحاجة إلى الزراعة. الحالات التي تعتمد على التيجان فقط تحتاج إلى عدة زيارات. أما الحالات التي فيها زرعات فتحتاج غالبًا إلى 3 إلى 6 أشهر من الالتئام قبل التركيبات النهائية. ونكتب لك المدة المتوقعة في الخطة.</p>
<h2 id="cost">كيف تُحسب التكلفة؟</h2><p>لا يوجد سعر واحد لإعادة التأهيل الكاملة، لأن كل فم يحتاج إلى مزيج مختلف. وهذه أسعارنا المنشورة للأجزاء التي قد تتكوّن منها خطتك:</p>{table(("الجزء", "السعر"), (("الكشف مع الأشعة", "500 جنيه"), ("علاج الجذور", "من 3,000 جنيه للسن"), ("تاج زيركون كوري / ألماني على سنّ طبيعية", "3,400 / 5,400 جنيه"), ("فينير إيماكس", "5,000 جنيه للسن"), ("زرعة مع تاج زيركون ألماني", "من 12,500 إلى 31,500 جنيه حسب نوع الزرعة"), ("الجسور والأطقم وترقيع العظم", "تُحدد بعد الكشف")))}<p>أسعار ديسمبر 2026. تتسلّم السعر النهائي لحالتك مكتوبًا بعد الكشف والأشعة وقبل بدء العلاج. {a("dental-prices", "قائمة الأسعار كاملة")}</p>
<h2 id="abroad">إذا كنت قادمًا من الخارج</h2><ul><li>أرسل إلينا على واتساب أشعة حديثة إن وُجدت، وصورًا لأسنانك، وقائمة أدويتك، ومواعيد سفرك.</li><li>نوضح لك ما يمكن توقعه، أما الخطة النهائية فتحتاج إلى كشف في العيادة، فلا تحجز رحلة العودة قبل أن تعرف عدد الأيام المطلوبة.</li><li>إذا كانت الخطة تشمل زرعات، فخطّط لزيارتين إلى مصر على الأقل.</li><li>الأسعار واحدة للمرضى المصريين والقادمين من الخارج.</li></ul><p>{a("dental-implants-egypt-international-patients", "زراعة الأسنان للقادمين من الخارج")} · {a("dental-treatment-egypt-gulf-faq", "أسئلة المرضى من دول الخليج")}</p>
<h2>المخاطر وما ينبغي أن تعرفه</h2><ul><li>تحضير الأسنان للتيجان يزيل جزءًا منها ولا يمكن التراجع عنه.</li><li>قد تشعر بحساسية أو بتغيّر في الإطباق في البداية، وقد تحتاج إلى جلسات ضبط.</li><li>قد تحتاج سنّ محضّرة إلى علاج جذور لاحقًا، وقد لا تلتحم زرعة بالعظم.</li><li>قد تنكسر التركيبات أو تحتاج إلى تغيير بعد سنوات، والعناية اليومية والمتابعة تطيلان عمرها.</li></ul>''',
  faq_h="أسئلة شائعة", faq=[
   ("ما المقصود بإعادة تأهيل الفم بالكامل؟", "ترميم أو تعويض معظم الأسنان أو جميعها ضمن خطة واحدة، لتحسين صحة الفم ووظيفته ومظهره. وقد تجمع بين التيجان والجسور والفينير والزراعة وعلاج الجذور."),
   ("كم تكلفة إعادة تأهيل الفم بالكامل في مصر؟", "تعتمد على ما تحتاج إليه كل سنّ. في عيادة إنهانسد، تاج الزيركون من 3,400 جنيه، وعلاج الجذور من 3,000 جنيه، والزرعة مع التاج من 12,500 جنيه (ديسمبر 2026). وتتسلّم السعر الكامل مكتوبًا بعد الكشف والأشعة."),
   ("هل يمكن إنهاء العلاج في زيارة واحدة إلى مصر؟", "أحيانًا، إذا كانت الخطة تعتمد على التيجان والفينير فقط وكانت مدة إقامتك كافية. أما إذا شملت زرعات، فتحتاج عادةً إلى زيارتين على الأقل، بينهما 3 إلى 6 أشهر للالتئام."),
   ("هل يجب خلع أسناني؟", "ليس بالضرورة. نبدأ بتحديد الأسنان التي يمكن الحفاظ عليها بعلاج الجذور أو الحشو أو التاج، ولا نوصي بالخلع إلا إذا تعذّر إنقاذ السن."),
   ("هل يكون العلاج مؤلمًا؟", "تُجرى الخطوات التي قد تسبب ألمًا تحت تخدير موضعي. ومن الطبيعي أن تشعر ببعض الحساسية أو الألم بعد بعض الجلسات، ونشرح لك كيف تتعامل معه."),
   ("هل يمكن تقسيم العلاج على مراحل؟", "نعم، في كثير من الحالات. نبدأ بما هو عاجل، مثل الألم والالتهاب، ثم ننتقل إلى التركيبات وفق خطة متفق عليها.")],
  note="هذه الصفحة معلومات عامة ولا تغني عن الكشف. يحدد الطبيب ما يناسب حالتك.",
  next_h="اقرأ أيضًا", nxt=[("implant-vs-bridge-vs-denture", "الفرق بين الزرعة والجسر والطقم"), ("replace-old-crown", "متى تُستبدل التيجان القديمة؟"), ("bone-grafting-for-implants", "ترقيع العظم قبل الزراعة"), ("dental-care-for-visitors-to-egypt", "علاج الأسنان لزوار مصر"), ("dentist-6th-of-october", "عيادة أسنان في 6 أكتوبر")],
  date="آخر تحديث: 24 ديسمبر 2026", src_h="مصادر للقراءة", src_p="مصدر مستقل (بالإنجليزية) لمعلومات عامة، ولا يغني عن الكشف.",
  wa="أهلًا، أرغب في حجز كشف لإعادة تأهيل الفم بالكامل", link="إعادة تأهيل الفم بالكامل", service="إعادة تأهيل الفم بالكامل",
  card='<h3>إعادة تأهيل الفم بالكامل<small lang="en">Full-Mouth Rehabilitation</small></h3><p>خطة واحدة تجمع التركيبات والزراعة وعلاج الجذور عندما تحتاج معظم الأسنان إلى علاج.</p>'),
 "en/": dict(
  lang="en", title="Full-Mouth Rehabilitation in Egypt | Enhanced Dental Clinic",
  desc="Full-mouth rehabilitation in 6th of October, Egypt: one plan for crowns, implants and root canals, with published prices and clear timing for visitors.",
  h1="Full-Mouth Rehabilitation", crumb="Full-Mouth Rehabilitation", parent="Treatments", home="Home", ghost="Full Mouth",
  lead="In short: full-mouth rehabilitation restores or replaces most or all of your teeth under one plan, so chewing, bite and appearance are rebuilt together. At Enhanced Dental Clinic in 6th of October, our prosthodontist, implant dentist and endodontist plan it as a team, and you get the steps and cost in writing before you start.",
  body=f'''<p>{a("dr-shada-gamal", "Our prosthodontist: Dr. Shada Gamal")}</p>
<h2>Who needs a full-mouth rehabilitation?</h2><ul><li>Several teeth are missing and chewing is no longer comfortable.</li><li>Large fillings or old crowns are failing one after another.</li><li>Teeth are worn, shortened or cracked from grinding.</li><li>Enamel or dentine did not form normally from birth.</li></ul><p>If the problem is one or two teeth, or only the colour of your front teeth, something smaller such as a {a("dental-crowns", "crown")} or {a("veneers", "veneers")} is usually enough, and we will tell you so.</p>
<h2>How is it different from a Hollywood smile?</h2><p>A {a("hollywood-smile", "Hollywood smile")} is cosmetic and focuses on the teeth that show when you smile. A full-mouth rehabilitation starts with function: healthy gums and roots, and how your jaws meet. Appearance comes after that. It includes the back teeth and takes longer.</p>
<h2>Who looks after your case</h2><ul><li><b>Dr. Shada Gamal, prosthodontist:</b> bite, crowns, bridges and the final look.</li><li><b>Dr. Mahmoud Atef, implant dentist:</b> {a("dental-implants", "replacing missing teeth with implants")} and assessing the bone.</li><li><b>Dr. Momen Gabr, endodontist:</b> {a("root-canal-treatment", "root canal treatment")} for teeth that can be saved.</li></ul><p>Only the dentists your case needs are involved.</p>
<h2>A case from our clinic</h2>{case("../", "Before and after: full-mouth rehabilitation at Enhanced Dental Clinic", "Full-mouth rehabilitation: Dr. Ahmed Nasser and Dr. Shada Gamal", "Shared with the patient&#x27;s permission. Every case is different, and results vary.", "See more cases")}
<h2>The stages</h2><ol><li><b>Examination and X-rays:</b> every tooth, your gums and your bite, then a talk about what bothers you and what you expect.</li><li><b>A written plan:</b> what can be kept, what needs replacing, the order, the timing and the cost.</li><li><b>Foundations first:</b> scaling, gum treatment, decay and root canals before any crowns.</li><li><b>Implants, if you need them:</b> placed, then left to heal with the bone.</li><li><b>Temporary teeth:</b> you test the look, speech and chewing, and we adjust before the final work.</li><li><b>Final teeth:</b> tried in, bite adjusted, then fixed in place.</li><li><b>Aftercare:</b> regular check-ups, and a night guard if you grind.</li></ol>
<h2 id="time">How long does it take?</h2><p>It depends on how many teeth are treated and whether you need implants. Crown-only cases take several visits. Cases with implants usually need 3 to 6 months of healing before the final teeth. Your written plan includes the expected timing.</p>
<h2 id="cost">How is the cost worked out?</h2><p>There is no single price for a full-mouth rehabilitation, because every mouth needs a different mix. These are our published prices for the parts your plan may include:</p>{table(("Part", "Price"), (("Check-up with X-ray", "EGP 500"), ("Root canal treatment", "From EGP 3,000 per tooth"), ("Zirconia crown on a natural tooth, Korean / German", "EGP 3,400 / 5,400"), ("E.max veneer", "EGP 5,000 per tooth"), ("Implant with a German zirconia crown", "EGP 12,500 to 31,500, by implant system"), ("Bridges, dentures and bone grafts", "Priced after the examination")))}<p>December 2026 prices. You get the final price for your case in writing after the examination and X-ray, before treatment starts. {a("dental-prices", "Full price list, with pounds, euros and dollars")}</p>
<h2 id="abroad">If you are travelling to Egypt for treatment</h2><ul><li>Send us a recent X-ray if you have one, photos of your teeth, a list of your medicines and your travel dates on WhatsApp.</li><li>We tell you what to expect, but the final plan needs an examination in the clinic. Ask how many days to allow before you book flights.</li><li>If the plan includes implants, allow at least two trips.</li><li>Visitors pay the same prices as Egyptian patients.</li></ul><p>{a("dental-implants-egypt-international-patients", "Dental implants for international patients")} · {a("dental-treatment-egypt-gulf-faq", "Questions from Gulf patients")}</p>
<h2>Risks and what to know first</h2><ul><li>Preparing teeth for crowns removes some tooth structure, and this can&#x27;t be undone.</li><li>Sensitivity or a bite that feels different is common at first, and may need adjustment visits.</li><li>A prepared tooth may need a root canal later, and an implant may fail to join with the bone.</li><li>Crowns can chip or need replacing after some years. Daily care and check-ups help them last.</li></ul>''',
  faq_h="Common questions", faq=[
   ("What is full-mouth rehabilitation?", "Restoring or replacing most or all of the teeth under one plan, to improve health, function and appearance. It can combine crowns, bridges, veneers, implants and root canal treatment. It is also called full-mouth reconstruction."),
   ("How much does full-mouth rehabilitation cost in Egypt?", "It depends on what each tooth needs. At Enhanced Dental Clinic a zirconia crown starts from EGP 3,400, root canal treatment from EGP 3,000, and an implant with its crown from EGP 12,500 (December 2026). You get the full price in writing after the examination and X-ray."),
   ("Can it be finished in one trip to Egypt?", "Sometimes, if the plan is only crowns and veneers and you can stay long enough. If it includes implants, you usually need at least two trips, with 3 to 6 months of healing between them."),
   ("Will my teeth have to be removed?", "Not necessarily. We first work out which teeth can be kept with a root canal, a filling or a crown, and advise removal only when a tooth can't be saved."),
   ("Does it hurt?", "Steps that could be painful are done under local anaesthetic. Some sensitivity or soreness after certain visits is normal, and we explain how to manage it."),
   ("Can treatment be done in stages?", "Yes, in many cases. We start with what is urgent, such as pain or infection, then move on to the final teeth following an agreed plan.")],
  note="This page is general information and not a substitute for an examination. Your dentist confirms what suits your case.",
  next_h="Read next", nxt=[("implant-vs-bridge-vs-denture", "Implant vs bridge vs denture"), ("replace-old-crown", "When to replace an old crown"), ("bone-grafting-for-implants", "Bone grafting before implants"), ("dental-care-for-visitors-to-egypt", "Dental care for visitors to Egypt"), ("dentist-6th-of-october", "Dental clinic in 6th of October")],
  date="Last updated: 24 December 2026", src_h="Sources and further reading", src_p="An independent source with general information about this treatment. Not a substitute for an examination.",
  wa="Hello, I'd like to book an examination for full-mouth rehabilitation", link="Full-mouth rehabilitation", service="Full-mouth rehabilitation",
  card='<h3>Full-Mouth Rehabilitation<small lang="ar">إعادة تأهيل الفم بالكامل</small></h3><p>One plan for crowns, implants and root canals when most of your teeth need treatment.</p>'),
}
for pre, e in PAGES.items():
    path, url = f"{pre}{NEW}.html", f"{SITE}{pre}{NEW}.html"
    for page, _ in e["nxt"]: must((root / f"{pre}{page}.html").exists(), f"linked page missing: {pre}{page}")
    s = read(f"{pre}{TPL}.html").replace(f"{TPL}.html", f"{NEW}.html")
    s = sub1(r"<title>.*?</title>", f"<title>{esc(e['title'])}</title>", s, "title")
    for k, v in (('name="description"', e["desc"]), ('property="og:title"', e["title"]), ('property="og:description"', e["desc"])):
        s = sub1(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{attr(v)}">', s, k)
    clinic = {"@id": SITE + "#clinic"}
    ld = [
     {"@context": "https://schema.org", "@type": "Service", "@id": url + "#service", "name": e["service"], "serviceType": "Full-mouth rehabilitation",
      "description": e["desc"], "url": url, "inLanguage": e["lang"], "image": SITE + "assets/img/case-3.jpg",
      "provider": [clinic] + [{"@id": f"{SITE}#dr-{d}"} for d in ("shada-gamal", "mahmoud-atef", "momen-gabr")],
      "areaServed": [{"@type": "City", "name": "6th of October City"}, {"@type": "City", "name": "Sheikh Zayed City"}, {"@type": "Country", "name": "Egypt"}],
      "availableChannel": {"@type": "ServiceChannel", "servicePhone": {"@type": "ContactPoint", "telephone": "+201033522085"}, "serviceUrl": f"{SITE}{pre}book.html"}},
     {"@context": "https://schema.org", "@type": "Article", "headline": e["title"], "description": e["desc"], "inLanguage": e["lang"], "datePublished": DAY, "dateModified": DAY,
      "mainEntityOfPage": url, "image": SITE + "assets/img/case-3.jpg", "about": {"@id": url + "#service"}, "citation": [SOURCE[0]],
      **{k: {"@type": "Organization", "name": "Enhanced Dental Clinic", "url": SITE, "logo": {"@type": "ImageObject", "url": SITE + "assets/img/logo-square.png", "width": 600, "height": 600}, **clinic} for k in ("author", "publisher")}},
     {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in e["faq"]]},
     {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": SITE + pre + u} for i, (n, u) in
      enumerate(((e["home"], ""), (e["parent"], "treatments.html"), (e["crumb"], f"{NEW}.html")), 1)]}]
    s = sub1(r'<script type="application/ld\+json">.*</script>(?=\n<!-- Meta Pixel)', "\n".join(map(ldjson, ld)), s, "structured data")
    s = sub1(r'<a href="dental-crowns\.html">[^<]*</a> <span>/</span> <span aria-current="page">[^<]*</span>',
             f'<a href="treatments.html">{e["parent"]}</a> <span>/</span> <span aria-current="page">{e["crumb"]}</span>', s, "breadcrumb")
    s = sub1(r'<h1 class="display h1">.*?</h1><p class="lead">.*?</p>', f'<h1 class="display h1">{e["h1"]}</h1><p class="lead">{esc(e["lead"])}</p>', s, "hero")
    s = sub1(r'<div class="ghost" aria-hidden="true">.*?</div>', f'<div class="ghost" aria-hidden="true">{e["ghost"]}</div>', s, "ghost")
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(t)}</p></details>" for q, t in e["faq"])
    nxt = "".join(f'<li><a href="{p}.html">{esc(t)}</a></li>' for p, t in e["nxt"])
    s = sub1(r'(?<=<div class="prose rv">).*?(?=</div>\s*<aside)', f'{e["body"]}\n<h2>{e["faq_h"]}</h2><div class="faq">{faq}</div><p class="note">{e["note"]}</p>\n'
             f'<h2>{e["next_h"]}</h2><ul>{nxt}</ul><p class="muted" style="margin-top:28px"><time datetime="{DAY}">{e["date"]}</time></p>'
             f'<h2>{e["src_h"]}</h2><p class="muted">{e["src_p"]}</p><ul><li><a href="{SOURCE[0]}" target="_blank" rel="noopener">{SOURCE[1]}</a></li></ul>', s, "article")
    s = sub1(r'(?<=<aside).*?</aside>', re.sub(r'\?text=[^"]*', "?text=" + urllib.parse.quote(e["wa"], safe=""),
             re.sub(r'(<img [^>]*alt=")[^"]*', lambda m: m[1] + ("Treatment room at Enhanced Dental Clinic" if pre else "غرفة العلاج في عيادة إنهانسد"),
                    re.search(r'(?<=<aside).*?</aside>', s, re.S)[0])), s, "aside")
    write(path, s)

    # treatments card, booking option, links from related pages
    t = read(f"{pre}treatments.html")
    if f'href="{NEW}.html"' not in t:
        m = re.search(r'<a class="tx-row rv" href="clear-aligners\.html"><span class="n">14</span>.*?</a>', t, re.S); must(m, "treatments: last card not found")
        row = m[0].replace("clear-aligners.html", f"{NEW}.html").replace('<span class="n">14<', '<span class="n">15<')
        row = sub1(r"<h3>.*?</p>", e["card"], row, "card text")
        row = sub1(r'<picture>.*?</picture>', re.search(r"<picture>.*?</picture>", e["body"], re.S)[0], row, "card photo")
        t = t.replace(m[0], m[0] + "\n" + row)
        lists = re.findall(r'<script type="application/ld\+json">((?:(?!</script>).)*"ItemList".*?)</script>', t, re.S); must(len(lists) == 1, "treatments: ItemList not found")
        d = json.loads(lists[0])
        for node in d.get("@graph", [d]) if isinstance(d, dict) else d:
            node = node if node.get("@type") == "ItemList" else node.get("mainEntity", {})
            if node.get("@type") == "ItemList":
                items = node["itemListElement"]; items.append({"@type": "ListItem", "position": len(items) + 1, "url": url, "name": e["service"]})
                if "numberOfItems" in node: node["numberOfItems"] = len(items)
        must(url in json.dumps(d), "treatments: ItemList not updated")
        write(f"{pre}treatments.html", t.replace(lists[0], json.dumps(d, ensure_ascii=False)))
    b = read(f"{pre}book.html")
    if f'value="{NEW}"' not in b:
        m = re.search(r'<option value="hollywood-smile">[^<]*</option>', b); must(m, "book: option anchor not found")
        write(f"{pre}book.html", b.replace(m[0], f'{m[0]}<option value="{NEW}">{e["service"]}</option>'))
    for page in ("dental-crowns", "dental-implants", "hollywood-smile", "dentures", "dr-shada-gamal", "implant-vs-bridge-vs-denture", "veneers",
                 "dental-implants-egypt-international-patients", "dental-treatment-egypt-gulf-faq", "dental-care-for-visitors-to-egypt", "replace-old-crown"):
        p = f"{pre}{page}.html"; h = f'<h2>{e["next_h"]}</h2><ul>'; t = read(p)
        if f'href="{NEW}.html"' not in t: write(p, once(t, h, f'{h}<li><a href="{NEW}.html">{e["link"]}</a></li>', p))
    g = read(f"{pre}gallery.html")
    cap = PAGES[pre]["crumb"] if not pre else "Full-mouth rehabilitation"
    g = once(g, f'<figcaption class="cap">{cap}</figcaption>', f'<figcaption class="cap"><a href="{NEW}.html">{cap}</a></figcaption>', "gallery caption")
    # 4. First gallery photo is the largest thing on screen: load it at once
    m = re.search(r'<img src="[^"]*case-1\.jpg"[^>]*>', g); must(m, "gallery: first photo not found")
    write(f"{pre}gallery.html", g.replace(m[0], m[0].replace('loading="lazy"', 'fetchpriority="high"'), 1))

s = read("sitemap.xml")
if NEW not in s:
    rows = re.findall(rf"<url><loc>[^<]*/{TPL}\.html</loc>.*?</url>", s, re.S); must(len(rows) == 2, "sitemap: template rows not found")
    new = [re.sub(r"<lastmod>.*?</lastmod>", f"<lastmod>{DAY}</lastmod>", r.replace(TPL, NEW)) for r in rows]
    write("sitemap.xml", s.replace(rows[1], rows[1] + "\n" + "\n".join(new)))
s = read("llms.txt")
if NEW not in s:
    line = next((l for l in s.splitlines() if f"/en/{TPL}.html" in l), None); must(line, "llms.txt: bridge line not found")
    en, ar = PAGES["en/"], PAGES[""]
    write("llms.txt", s.replace(line, f"{line}\n- [{en['service']}]({SITE}en/{NEW}.html): {en['desc']}\n- [{ar['service']}]({SITE}{NEW}.html): {ar['desc']}", 1))

s = read("en/index.html")
write("en/index.html", once(s, 'href="gallery.html">Learn more</a>', 'href="gallery.html">See before and after cases</a>', "en home link"))
write("hollywood-smile.html", read("hollywood-smile.html").replace("تقع نستقبلك في", "نستقبلك في"))

print(f"domain move + full-mouth rehabilitation: {len(changed)} files changed")

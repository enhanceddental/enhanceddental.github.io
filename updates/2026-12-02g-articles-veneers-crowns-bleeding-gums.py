#!/usr/bin/env python3
"""Add two patient guides (Arabic + English), built from the existing
toothache-at-night article template so design, nav, footer, tracking and
schema conventions stay identical:
  - veneers-vs-crowns.html      (parent: veneers)
  - bleeding-gums.html          (parent: gum-treatment)
Also links them from their parent pages and adds them to sitemap.xml.
Idempotent: pages are regenerated each build; links/sitemap are added once.
"""
import html, json, os, re, sys, urllib.parse

root = sys.argv[1] if len(sys.argv) > 1 else "public"
BASE = "https://enhanceddentalclinic.com/"
TPL = "toothache-at-night"
DATE = "2026-12-02"

def esc(s):
    return html.escape(s, quote=True)

ARTICLES = {
 "veneers-vs-crowns": {
  "parent": "veneers",
  "en": {
   "title": "Veneers vs Crowns: Which Do You Need?",
   "seo_title": "Veneers vs Crowns: Which Do You Need? | Enhanced Dental",
   "desc": "Veneers or a crown? How they differ, which teeth each one suits, how much tooth is removed, and how our prosthodontist decides, in 6th of October.",
   "parent_name": "Veneers & Smile Design",
   "more": "More about veneers",
   "lead": "In short: a veneer is a thin shell bonded to the front of a healthy tooth to change its colour or shape. A crown covers the whole tooth to protect it when it is weak, broken or root-canal treated. The right choice depends on how much healthy tooth is left, not only on how you want it to look.",
   "body": """<p><a href="doctors.html" style="color:var(--gold)">Who treats you: Dr. Shada Gamal, prosthodontist &amp; aesthetic specialist</a></p>
<h2>The main difference</h2><ul><li><strong>Veneer:</strong> covers the front surface of the tooth only. It is mainly cosmetic: colour, shape, small chips or gaps.</li><li><strong>Crown:</strong> covers the whole visible tooth, all the way round. It is mainly protective: it holds a weak tooth together and restores its shape and bite.</li></ul>
<h2>When a veneer usually makes sense</h2><ul><li>Front teeth that are healthy and strong, with little or no old filling.</li><li>Stains that whitening can't lift.</li><li>Chipped, worn or uneven edges, small gaps, or small or irregular teeth.</li></ul>
<h2>When a crown is usually the better choice</h2><ul><li>A back tooth after root canal treatment, which can become brittle.</li><li>A tooth with a very large filling or a big fracture.</li><li>A cracked tooth that hurts when you bite.</li><li>On top of a dental implant, or to support a bridge.</li></ul>
<h2>How much tooth is removed?</h2><ul><li>A veneer usually needs a thin layer of enamel removed from the front only; composite veneers sometimes need little or none.</li><li>A crown needs the tooth shaped on all sides, so more tooth structure is removed.</li><li>Both are permanent decisions for the prepared tooth, which is why we only choose a crown when it protects the tooth better than a veneer or filling would.</li></ul>
<h2>Looks and durability</h2><ul><li>Both can be made in tooth-coloured ceramic (such as E.max, or zirconia for crowns) and matched to your other teeth.</li><li>Both can chip, come off or need replacing after some years. Grinding, nail biting and biting hard objects raise the risk.</li><li>Decay can still start at the edges, so brushing, flossing and check-ups still matter.</li></ul>
<h2>Can I have both?</h2><ul><li>Yes. In a smile makeover it is common to use veneers on healthy front teeth and crowns on teeth that are already heavily filled or root-canal treated, with the shade matched across all of them.</li></ul>
<h2>How we decide with you</h2><ul><li>Examination, photos and X-rays to check the tooth, root and gums.</li><li>We look at how much healthy tooth is left, your bite, and any grinding.</li><li>You get a written plan and the cost before any step, and you decide.</li></ul>""",
   "faqs": [
    ("Is a veneer cheaper than a crown?", "It depends on the material and the case. You get a written cost after the examination, before any treatment. See our veneer price guide for the current veneer price."),
    ("Can a veneer go on a root-canal-treated tooth?", "Sometimes on a front tooth with enough healthy structure left. A back tooth after a root canal usually needs a crown, because it is more likely to fracture under biting forces."),
    ("Which lasts longer, a veneer or a crown?", "Both can last many years with good care and regular check-ups. How long depends on the material, your bite, grinding and how well you clean around them."),
    ("Can you tell a crown from a veneer when I smile?", "Ceramic crowns and veneers can both look natural when the shade and shape are planned well. The difference is in how much of the tooth is covered, not in how it looks from the front."),
   ],
   "read_next": [("veneers.html", "Veneers & Smile Design"), ("dental-crowns.html", "Dental Crowns"), ("veneers-cost.html", "Veneer prices")],
   "sources": [("https://www.nhs.uk/conditions/dental-treatments/", "NHS – Dental treatments (crowns and veneers)"), ("https://www.mouthhealthy.org/all-topics-a-z/veneers", "ADA MouthHealthy – Veneers"), ("https://www.mouthhealthy.org/all-topics-a-z/crowns", "ADA MouthHealthy – Crowns")],
   "img": "clinic-treatment",
  },
  "ar": {
   "title": "فينير ولا تلبيس (طربوش)؟ أنهي يناسب سنّك",
   "seo_title": "فينير ولا تلبيس؟ الفرق وأنهي يناسبك | إنهانسد لطب الأسنان",
   "desc": "فينير ولا تلبيس طربوش؟ الفرق بينهم، أنهي سنان يناسبها كل واحد، قد إيه بيتبرد من السن، وإزاي أخصائي التركيبات بيقرر معاك في 6 أكتوبر.",
   "parent_name": "الفينير وتصميم الابتسامة",
   "more": "اعرف أكتر عن الفينير",
   "lead": "باختصار: الفينير قشرة رفيعة بتتلزق على وش السن السليم عشان تغيّر لونه أو شكله. التلبيس (الطربوش) بيغطي السن كله عشان يحميه لو ضعيف أو مكسور أو متعالج عصب. الاختيار الصح بيعتمد على قد إيه السن سليم، مش على الشكل بس.",
   "body": """<p><a href="doctors.html" style="color:var(--gold)">مين بيعالجك: د. شذى جمال، أخصائية التركيبات وتجميل الأسنان</a></p>
<h2>الفرق الأساسي</h2><ul><li><strong>الفينير:</strong> بيغطي الوش الأمامي للسن بس. غرضه أساساً تجميلي: اللون، الشكل، كسر صغير أو فراغ.</li><li><strong>التلبيس (الطربوش):</strong> بيغطي السن كله من كل الجهات. غرضه أساساً حماية: بيمسك السن الضعيف ويرجّع شكله وقفلته.</li></ul>
<h2>إمتى الفينير غالباً يكون مناسب</h2><ul><li>سنان أمامية سليمة وقوية، مفيهاش حشو كبير.</li><li>تصبغات التبييض مش بيشيلها.</li><li>أطراف مكسورة أو متآكلة أو مش متساوية، فراغات صغيرة، أو سنان صغيرة أو شكلها مش منتظم.</li></ul>
<h2>إمتى التلبيس غالباً يكون الأفضل</h2><ul><li>ضرس خلفي بعد علاج عصب، لأنه بيبقى أضعف وممكن يتكسر.</li><li>سن فيه حشو كبير جداً أو كسر كبير.</li><li>سن مشروخ بيوجع لما تعض.</li><li>فوق زرعة أسنان، أو عشان يشيل كوبري.</li></ul>
<h2>قد إيه بيتبرد من السن؟</h2><ul><li>الفينير غالباً محتاج طبقة رفيعة من المينا من الوش بس، وفينير الكومبوزيت أحياناً محتاج برد قليل جداً أو من غير برد.</li><li>التلبيس محتاج تجهيز السن من كل الجهات، فبيتشال جزء أكبر من السن.</li><li>الاتنين قرار دائم للسن اللي اتجهز، عشان كده مش بنختار التلبيس غير لما يحمي السن أكتر من الفينير أو الحشو.</li></ul>
<h2>الشكل والعمر الافتراضي</h2><ul><li>الاتنين ممكن يتعملوا سيراميك بلون السنان (زي الإي ماكس، أو الزيركون في التلبيس) ويتظبطوا على لون باقي سنانك.</li><li>الاتنين ممكن يتكسروا أو يقعوا أو يحتاجوا تغيير بعد سنين. الجز على السنان وقضم الضوافر والعض على حاجات ناشفة بيزوّدوا الاحتمال.</li><li>التسوس ممكن يبدأ عند الأطراف، فالتفريش والخيط والمتابعة لسه مهمين.</li></ul>
<h2>ينفع الاتنين مع بعض؟</h2><ul><li>أيوه. في تصميم الابتسامة بيتعمل كتير فينير للسنان الأمامية السليمة وتلبيس للسنان اللي فيها حشو كبير أو متعالجة عصب، واللون بيتظبط على الكل.</li></ul>
<h2>بنقرر معاك إزاي</h2><ul><li>كشف وصور وأشعة نطمن بيها على السن والجذر واللثة.</li><li>بنشوف قد إيه السن سليم، وقفلة سنانك، ولو فيه جز على السنان.</li><li>بتاخد خطة مكتوبة بالتكلفة قبل أي خطوة، والقرار قرارك.</li></ul>""",
   "faqs": [
    ("الفينير أرخص من التلبيس؟", "بيعتمد على الخامة والحالة. بتاخد التكلفة مكتوبة بعد الكشف وقبل أي علاج. شوف صفحة سعر الفينير للسعر الحالي."),
    ("ينفع فينير على سن متعالج عصب؟", "أحياناً في سن أمامي فيه جزء سليم كفاية. الضرس الخلفي بعد علاج العصب غالباً محتاج تلبيس، لأنه أكتر عرضة للكسر مع ضغط المضغ."),
    ("مين يعيش أكتر، الفينير ولا التلبيس؟", "الاتنين ممكن يعيشوا سنين طويلة مع العناية والمتابعة. المدة بتعتمد على الخامة، القفلة، الجز على السنان، ونضافة الأطراف."),
    ("هيبان الفرق بين التلبيس والفينير لما أضحك؟", "التلبيس والفينير السيراميك الاتنين ممكن يبانوا طبيعيين لما اللون والشكل يتخططوا كويس. الفرق في قد إيه من السن متغطي، مش في الشكل من قدام."),
   ],
   "read_next": [("veneers.html", "الفينير وتصميم الابتسامة"), ("dental-crowns.html", "تلبيس الأسنان"), ("veneers-cost.html", "سعر الفينير")],
   "sources": [("https://www.nhs.uk/conditions/dental-treatments/", "NHS – Dental treatments (crowns and veneers)"), ("https://www.mouthhealthy.org/all-topics-a-z/veneers", "ADA MouthHealthy – Veneers"), ("https://www.mouthhealthy.org/all-topics-a-z/crowns", "ADA MouthHealthy – Crowns")],
   "img": "clinic-treatment",
  },
 },
 "bleeding-gums": {
  "parent": "gum-treatment",
  "en": {
   "title": "Why Do My Gums Bleed When I Brush?",
   "seo_title": "Why Do My Gums Bleed When I Brush? | Enhanced Dental",
   "desc": "Gums bleeding when you brush or floss? The common causes, what you can do at home, when to see a dentist, and how gum treatment works in 6th of October.",
   "parent_name": "Gum Treatment",
   "more": "More about gum treatment",
   "lead": "In short: the most common cause of gums that bleed when you brush is gingivitis, early gum inflammation caused by plaque along the gum line. It is usually reversible with a professional clean and better daily cleaning. Bleeding that lasts more than a week or two, or comes with swelling, bad breath or loose teeth, needs a dental check.",
   "body": """<h2>Common causes</h2><ul><li><strong>Gingivitis:</strong> plaque and tartar at the gum line irritate the gums, which become red, puffy and bleed easily.</li><li><strong>Periodontitis:</strong> if gingivitis is left, the inflammation can reach the bone that holds the teeth. Gums may recede and teeth can loosen.</li><li><strong>Brushing too hard</strong> or using a hard brush.</li><li><strong>Starting to floss</strong> after a long break; mild bleeding often settles within a week or two of regular flossing.</li><li><strong>Hormonal changes</strong>, for example in pregnancy, can make gums more sensitive.</li><li><strong>Some medicines and medical conditions</strong>, such as blood thinners or uncontrolled diabetes.</li></ul>
<h2>What you can do at home</h2><ul><li>Keep brushing twice a day with a soft brush and fluoride toothpaste. Don't stop brushing the areas that bleed.</li><li>Clean between your teeth once a day with floss or interdental brushes.</li><li>Don't smoke; smoking hides bleeding and makes gum disease worse.</li><li>If you take blood thinners, don't stop them on your own. Tell your dentist and doctor.</li></ul>
<h2>When to see a dentist</h2><ul><li>Bleeding that continues for more than a week or two despite good cleaning.</li><li>Swollen, red or tender gums, or a bad taste or bad breath that doesn't go away.</li><li>Gums pulling back from the teeth, or teeth that feel loose or have moved.</li><li>Pus around a tooth, or swelling of the gum or face.</li></ul>
<h2>What happens at the clinic</h2><ul><li>A gum examination, and X-rays if needed, to see whether it is gingivitis or periodontitis.</li><li>Professional scaling and polishing to remove plaque and tartar above and below the gum line.</li><li>Deeper cleaning of the roots if there are gum pockets, then a follow-up to check healing.</li><li>Practical advice on brushing and cleaning between your teeth.</li></ul>
<h2>Get help urgently if</h2><ul><li>Your gums bleed heavily and won't stop with pressure.</li><li>You notice unusual bruising, nosebleeds or bleeding elsewhere; see a doctor as well, as this can have a medical cause.</li><li>Swelling is spreading to your face, eye or neck, or you have trouble swallowing or breathing: go to a hospital emergency department.</li></ul>""",
   "faqs": [
    ("Should I stop brushing if my gums bleed?", "No. Keep brushing gently with a soft brush. Plaque left on the gums makes the inflammation and the bleeding worse."),
    ("Will scaling make my gums bleed more?", "There may be a little bleeding during and just after the cleaning. As the gums heal over the following days, bleeding usually reduces."),
    ("Is bleeding gums in pregnancy normal?", "It is common, because hormones make gums react more to plaque. It still needs good cleaning, and a dental check is safe and recommended during pregnancy."),
    ("Can bleeding gums be cured?", "Gingivitis is usually reversible with a professional clean and good daily cleaning. Periodontitis can be controlled with treatment and regular follow-up, but bone that has been lost does not fully grow back."),
   ],
   "read_next": [("gum-treatment.html", "Gum Treatment"), ("scaling-and-polishing.html", "Teeth Scaling & Polishing"), ("does-scaling-damage-enamel.html", "Does Teeth Scaling Damage Enamel?")],
   "sources": [("https://www.nhs.uk/conditions/gum-disease/", "NHS – Gum disease"), ("https://www.mouthhealthy.org/all-topics-a-z/gum-disease", "ADA MouthHealthy – Gum disease"), ("https://www.nidcr.nih.gov/health-info/gum-disease", "NIDCR – Periodontal (gum) disease")],
   "img": "clinic-treatment",
  },
  "ar": {
   "title": "ليه لثتي بتنزل دم وأنا بفرّش؟",
   "seo_title": "اللثة بتنزل دم وقت التفريش؟ الأسباب والعلاج | إنهانسد",
   "desc": "اللثة بتنزل دم مع التفريش أو الخيط؟ الأسباب الشائعة، تعمل إيه في البيت، إمتى لازم تكشف، وعلاج اللثة بيمشي إزاي في عيادة إنهانسد في 6 أكتوبر.",
   "parent_name": "علاج اللثة",
   "more": "اعرف أكتر عن علاج اللثة",
   "lead": "باختصار: أشهر سبب لنزول دم من اللثة مع التفريش هو التهاب اللثة البسيط، بسبب البلاك المتجمع عند حافة اللثة. غالباً بيروح بتنظيف جير عند الدكتور وتنضيف يومي أحسن. لو الدم مستمر أكتر من أسبوع أو اتنين، أو معاه ورم أو ريحة فم أو سنان بتتحرك، لازم كشف.",
   "body": """<h2>الأسباب الشائعة</h2><ul><li><strong>التهاب اللثة:</strong> البلاك والجير عند حافة اللثة بيهيجوها، فتبقى حمرا ومنفوخة وتنزل دم بسهولة.</li><li><strong>التهاب دواعم السن:</strong> لو التهاب اللثة اتساب، ممكن يوصل للعضم اللي ماسك السنان. اللثة ممكن تنحسر والسنان تبدأ تتحرك.</li><li><strong>التفريش بعنف</strong> أو فرشة ناشفة.</li><li><strong>إنك تبدأ تستخدم الخيط</strong> بعد فترة طويلة؛ الدم الخفيف غالباً بيقف خلال أسبوع أو اتنين من الاستخدام المنتظم.</li><li><strong>تغيرات هرمونية</strong> زي الحمل بتخلي اللثة أحسّ.</li><li><strong>بعض الأدوية والأمراض</strong> زي أدوية السيولة أو السكر غير المنتظم.</li></ul>
<h2>تعمل إيه في البيت</h2><ul><li>كمّل تفريش مرتين في اليوم بفرشة ناعمة ومعجون فيه فلورايد. متبطلش تفرّش الأماكن اللي بتنزل دم.</li><li>نضّف بين السنان مرة في اليوم بالخيط أو فرشة بين الأسنان.</li><li>بلاش تدخين؛ التدخين بيخبي الدم وبيزوّد أمراض اللثة.</li><li>لو بتاخد أدوية سيولة، متوقفهاش من نفسك. قول لدكتور الأسنان ودكتورك.</li></ul>
<h2>إمتى لازم تكشف</h2><ul><li>دم مستمر أكتر من أسبوع أو اتنين رغم التنضيف الكويس.</li><li>لثة وارمة أو حمرا أو بتوجع، أو طعم وحش أو ريحة فم مش بتروح.</li><li>لثة بتنحسر عن السنان، أو سنان حاسس إنها بتتحرك أو اتغير مكانها.</li><li>صديد حوالين سن، أو ورم في اللثة أو الوش.</li></ul>
<h2>بيحصل إيه في العيادة</h2><ul><li>كشف على اللثة، وأشعة لو محتاجين، عشان نعرف هو التهاب لثة ولا التهاب دواعم.</li><li>تنظيف جير وتلميع عشان نشيل البلاك والجير فوق وتحت حافة اللثة.</li><li>تنظيف أعمق للجذور لو فيه جيوب لثوية، وبعدين متابعة نطمن فيها على التحسن.</li><li>نصايح عملية للتفريش والتنضيف بين السنان.</li></ul>
<h2>اطلب مساعدة فوراً لو</h2><ul><li>اللثة بتنزل دم كتير ومش بيقف مع الضغط.</li><li>لاحظت كدمات غريبة أو نزيف من الأنف أو أماكن تانية؛ اكشف عند دكتور باطنة كمان، لأن ده ممكن يكون له سبب طبي.</li><li>الورم بيمتد للوش أو العين أو الرقبة، أو عندك صعوبة في البلع أو النفس: روح طوارئ مستشفى فوراً.</li></ul>""",
   "faqs": [
    ("أبطّل أفرّش لو لثتي بتنزل دم؟", "لأ. كمّل تفريش بهدوء بفرشة ناعمة. البلاك اللي بيفضل على اللثة بيزوّد الالتهاب والدم."),
    ("تنظيف الجير هيخلي اللثة تنزل دم أكتر؟", "ممكن ينزل دم بسيط أثناء التنظيف وبعده على طول. ومع تحسن اللثة في الأيام اللي بعدها، الدم غالباً بيقل."),
    ("دم اللثة في الحمل طبيعي؟", "منتشر، لأن الهرمونات بتخلي اللثة تتأثر أكتر بالبلاك. لسه محتاج تنضيف كويس، وكشف الأسنان آمن ومنصوح بيه أثناء الحمل."),
    ("دم اللثة بيتعالج نهائي؟", "التهاب اللثة البسيط غالباً بيروح بتنظيف عند الدكتور وتنضيف يومي كويس. التهاب الدواعم بيتسيطر عليه بالعلاج والمتابعة المنتظمة، لكن العضم اللي راح مش بيرجع كله."),
   ],
   "read_next": [("gum-treatment.html", "علاج اللثة"), ("scaling-and-polishing.html", "تنظيف الجير وتلميع الأسنان"), ("does-scaling-damage-enamel.html", "تنظيف الجير بيضر المينا؟")],
   "sources": [("https://www.nhs.uk/conditions/gum-disease/", "NHS – Gum disease"), ("https://www.mouthhealthy.org/all-topics-a-z/gum-disease", "ADA MouthHealthy – Gum disease"), ("https://www.nidcr.nih.gov/health-info/gum-disease", "NIDCR – Periodontal (gum) disease")],
   "img": "clinic-treatment",
  },
 },
}

UI = {
 "en": {"home": "Home", "faq": "Common questions", "updated": "Last updated: 2 December 2026", "read_next": "Read next",
        "note": "This article is general information and not a substitute for an examination. If unsure, contact us.",
        "wa": "Hello, I'd like to book an appointment (via website) – ",
        "src_h": "Sources and further reading", "lang": "en", "prefix": "en/"},
 "ar": {"home": "الرئيسية", "faq": "أسئلة شائعة", "updated": "آخر تحديث: 2 ديسمبر 2026", "read_next": "اقرأ كمان",
        "note": "الصفحة دي معلومات عامة ومش بديل عن الكشف. لو مش متأكد، كلّمنا.",
        "wa": "أهلاً، عايز أحجز ميعاد (من الموقع) – ",
        "src_h": "مصادر للقراءة", "lang": "ar", "prefix": ""},
}

def build(slug, lang, a, parent):
    u = UI[lang]
    tpl_path = os.path.join(root, u["prefix"], TPL + ".html")
    s = open(tpl_path, encoding="utf-8").read()
    url = BASE + u["prefix"] + slug + ".html"
    parent_url = BASE + u["prefix"] + parent + ".html"
    home_url = BASE + ("en/" if lang == "en" else "")
    # old values from template
    old_title = re.search(r"<title>(.*?)</title>", s, re.S).group(1)
    old_desc = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
    old_h1 = re.search(r'<h1 class="display h1">(.*?)</h1>', s, re.S).group(1)
    s = s.replace(old_title, esc(a["seo_title"]))
    s = s.replace('content="' + old_desc + '"', 'content="' + esc(a["desc"]) + '"')
    # all slug references (canonical, hreflang, og:url, lang switch, schema urls)
    s = s.replace(TPL + ".html", slug + ".html")
    # breadcrumb nav
    s = re.sub(r'<nav class="crumbs".*?</nav>',
        '<nav class="crumbs" aria-label="Breadcrumb" style="margin-bottom:28px"><a href="index.html">%s</a> <span>/</span> <a href="%s.html">%s</a> <span>/</span> <span aria-current="page">%s</span></nav>'
        % (u["home"], parent, esc(a["parent_name"]), esc(a["title"])), s, count=1, flags=re.S)
    s = re.sub(r'<h1 class="display h1">.*?</h1>', '<h1 class="display h1">%s</h1>' % esc(a["title"]), s, count=1, flags=re.S)
    s = re.sub(r'<p class="lead">.*?</p>', '<p class="lead">%s</p>' % esc(a["lead"]), s, count=1, flags=re.S)
    # prose body
    faq_html = "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(ans)) for q, ans in a["faqs"])
    rn = "".join('<li><a href="%s">%s</a></li>' % (h, esc(t)) for h, t in a["read_next"])
    src = "".join('<li><a href="%s" target="_blank" rel="noopener">%s</a></li>' % (h, esc(t)) for h, t in a["sources"])
    src_note = re.search(r'<h2>[^<]*</h2><p class="muted">([^<]*)</p><ul><li><a href="https://www.nhs', s).group(1)
    prose = ('<div class="prose rv">' + a["body"] +
             '<h2>%s</h2><div class="faq">%s</div><p class="note">%s</p>\n' % (u["faq"], faq_html, esc(u["note"])) +
             '<h2>%s</h2><ul>%s</ul>' % (u["read_next"], rn) +
             '<p><a href="%s.html" style="color:var(--gold)">%s</a></p>' % (parent, esc(a["more"])) +
             '<p class="muted" style="margin-top:28px"><time datetime="%s">%s</time></p>' % (DATE, u["updated"]) +
             '<h2>%s</h2><p class="muted">%s</p><ul>%s</ul></div>' % (u["src_h"], src_note, src))
    s = re.sub(r'<div class="prose rv">.*?</ul></div>\s*(?=<aside)', lambda m: prose + "\n", s, count=1, flags=re.S)
    # image alt + whatsapp prefill
    s = re.sub(r'alt="%s"' % re.escape(old_h1), 'alt="%s"' % esc(a["title"]), s)
    s = re.sub(r'(wa\.me/201033522085\?text=)[^"]*(" target="_blank" rel="noopener"><svg[^>]*>.*?</svg>[^<]*</a><p>)',
               lambda m: m.group(1) + urllib.parse.quote(u["wa"] + a["title"], safe="") + m.group(2), s, count=1, flags=re.S)
    # JSON-LD: replace Article, FAQPage, BreadcrumbList blocks
    def ld(obj):
        return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"
    org = {"@type": "Organization", "name": "Enhanced Dental Clinic", "url": BASE}
    article = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["desc"],
               "inLanguage": lang, "datePublished": DATE, "dateModified": DATE, "mainEntityOfPage": url,
               "image": BASE + "assets/img/%s.jpg" % a["img"],
               "publisher": dict(org, logo={"@type": "ImageObject", "url": BASE + "assets/img/logo-square.png", "width": 600, "height": 600}),
               "author": org, "citation": [h for h, _ in a["sources"]]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in a["faqs"]]}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": u["home"], "item": home_url},
        {"@type": "ListItem", "position": 2, "name": a["parent_name"], "item": parent_url},
        {"@type": "ListItem", "position": 3, "name": a["title"], "item": url}]}
    blocks = {"Article": ld(article), "FAQPage": ld(faq), "BreadcrumbList": ld(bc)}
    def repl(m):
        body = m.group(1)
        t = re.search(r'"@type":\s*"(\w+)"', body).group(1)
        return blocks.get(t, m.group(0))
    s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', repl, s, flags=re.S)
    assert slug + ".html" in s and esc(a["title"]) in s
    open(os.path.join(root, u["prefix"], slug + ".html"), "w", encoding="utf-8").write(s)

for slug, art in ARTICLES.items():
    for lang in ("ar", "en"):
        build(slug, lang, art[lang], art["parent"])

# Link from parent pages ("Read next" lists) and crowns page
LINKS = [
    ("veneers.html", "veneers-vs-crowns.html", ARTICLES["veneers-vs-crowns"]["ar"]["title"]),
    ("en/veneers.html", "veneers-vs-crowns.html", ARTICLES["veneers-vs-crowns"]["en"]["title"]),
    ("gum-treatment.html", "bleeding-gums.html", ARTICLES["bleeding-gums"]["ar"]["title"]),
    ("en/gum-treatment.html", "bleeding-gums.html", ARTICLES["bleeding-gums"]["en"]["title"]),
    ("scaling-and-polishing.html", "bleeding-gums.html", ARTICLES["bleeding-gums"]["ar"]["title"]),
    ("en/scaling-and-polishing.html", "bleeding-gums.html", ARTICLES["bleeding-gums"]["en"]["title"]),
]
for page, href, title in LINKS:
    p = os.path.join(root, page)
    s = open(p, encoding="utf-8").read()
    if 'href="%s"' % href in s:
        continue
    new, n = re.subn(r'(<h2>(?:Read next|اقرأ كمان)</h2><ul>)', r'\1<li><a href="%s">%s</a></li>' % (href, esc(title)), s, count=1)
    if n:
        open(p, "w", encoding="utf-8").write(new)

# Crowns page: add a link inside its "Crown, veneer or filling?" section end
for page, title in (("dental-crowns.html", ARTICLES["veneers-vs-crowns"]["ar"]["title"]), ("en/dental-crowns.html", ARTICLES["veneers-vs-crowns"]["en"]["title"])):
    p = os.path.join(root, page)
    s = open(p, encoding="utf-8").read()
    if 'href="veneers-vs-crowns.html"' in s:
        continue
    m = re.search(r'<h2>(?:Crown, veneer or filling\?|[^<]*فينير[^<]*)</h2><ul>.*?</ul>', s, re.S)
    if m:
        s = s[:m.end()] + '<p><a href="veneers-vs-crowns.html" style="color:var(--gold)">%s</a></p>' % esc(title) + s[m.end():]
        open(p, "w", encoding="utf-8").write(s)

# Sitemap
sm_path = os.path.join(root, "sitemap.xml")
sm = open(sm_path, encoding="utf-8").read()
add = ""
for slug in ARTICLES:
    for loc in (BASE + slug + ".html", BASE + "en/" + slug + ".html"):
        if "<loc>%s</loc>" % loc in sm:
            continue
        add += ('<url><loc>%s</loc><lastmod>%s</lastmod><xhtml:link rel="alternate" hreflang="ar" href="%s%s.html"/>'
                '<xhtml:link rel="alternate" hreflang="en" href="%sen/%s.html"/></url>\n') % (loc, DATE, BASE, slug, BASE, slug)
if add:
    sm = sm.replace("</urlset>", add + "</urlset>")
    open(sm_path, "w", encoding="utf-8").write(sm)

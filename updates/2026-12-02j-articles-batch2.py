#!/usr/bin/env python3
"""Five patient guides (AR + EN): replacing an old crown, whitening what to
expect, signs you need a filling, broken tooth, caring for implants."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import artgen_lib as L

def who(en, ar):
    return ('<p><a href="doctors.html" style="color:var(--gold)">Who treats you: %s</a></p>' % en,
            '<p><a href="doctors.html" style="color:var(--gold)">مين بيعالجك: %s</a></p>' % ar)
SHADA = who("Dr. Shada Gamal, prosthodontist &amp; aesthetic specialist", "د. شذى جمال، أخصائية التركيبات وتجميل الأسنان")
AHMED = who("Dr. Ahmed Nasser and the clinic team", "د. أحمد ناصر وفريق العيادة")
AHMED_R = who("Dr. Ahmed Nasser, restorative dentist", "د. أحمد ناصر، طبيب أسنان ترميمي")
IMP = who("Dr. Mahmoud Atef, oral surgeon &amp; implantologist", "د. محمود عاطف، جراح فم وأخصائي زراعة الأسنان")

NHS_TREAT = ("https://www.nhs.uk/conditions/dental-treatments/", "NHS – Dental treatments")
ADA_CROWN = ("https://www.mouthhealthy.org/all-topics-a-z/crowns", "ADA MouthHealthy – Crowns")
NHS_WHITE = ("https://www.nhs.uk/conditions/teeth-whitening/", "NHS – Teeth whitening")
ADA_WHITE = ("https://www.mouthhealthy.org/all-topics-a-z/whitening", "ADA MouthHealthy – Whitening")
NHS_DECAY = ("https://www.nhs.uk/conditions/tooth-decay/", "NHS – Tooth decay")
ADA_FILL = ("https://www.mouthhealthy.org/all-topics-a-z/fillings", "ADA MouthHealthy – Fillings")
NHS_ABSC = ("https://www.nhs.uk/conditions/dental-abscess/", "NHS – Dental abscess")
ADA_EMERG = ("https://www.mouthhealthy.org/all-topics-a-z/dental-emergencies", "ADA MouthHealthy – Dental emergencies")
NHS_IMP = ("https://www.nhs.uk/conditions/dental-implants/", "NHS – Dental implants")
ADA_IMP = ("https://www.mouthhealthy.org/all-topics-a-z/dental-implants", "ADA MouthHealthy – Dental implants")

ARTICLES = {
 "replace-old-crown": {"parent": "dental-crowns",
  "en": {"title": "When Should an Old Dental Crown Be Replaced?",
   "seo_title": "When Should an Old Crown Be Replaced? | Enhanced Dental",
   "desc": "Signs an old dental crown needs replacing: dark gum line, gaps, decay at the edge, chips or pain. What happens when we replace one at our 6th of October clinic.",
   "parent_name": "Dental Crowns", "more": "More about dental crowns",
   "lead": "In short: a crown doesn't need replacing just because it's old. It needs replacing when it is chipped, loose, leaking at the edge, has decay underneath, no longer fits your bite, or looks wrong next to your other teeth. An examination and X-ray tell us whether it can stay.",
   "body": SHADA[0] + """<h2>Signs a crown may need replacing</h2><ul><li>A chip, crack or worn-through area.</li><li>The crown feels loose or comes off.</li><li>A dark line at the gum, often from an older metal-ceramic crown or gum recession.</li><li>Food trapping, a gap at the edge, or a bad taste around it.</li><li>Pain when biting, or sensitivity to cold.</li><li>Decay at the edge, seen on X-ray.</li></ul>
<h2>Signs it can usually stay</h2><ul><li>It fits well, with no gap at the edge on examination.</li><li>No decay underneath on X-ray.</li><li>The gum around it is healthy.</li><li>You are happy with how it looks.</li></ul>
<h2>What happens when we replace it</h2><ul><li>The old crown is removed carefully under local anaesthetic.</li><li>Any decay is cleaned, and the tooth is rebuilt if needed.</li><li>A new impression or scan is taken, with the shade matched to your teeth.</li><li>A temporary crown protects the tooth until the new one is fitted and the bite checked.</li></ul>
<h2>Making the new crown last</h2><ul><li>Brush along the gum line and clean between the teeth every day.</li><li>Wear a night guard if you grind your teeth.</li><li>Avoid biting ice, nut shells or hard objects.</li><li>Keep regular check-ups so problems at the edge are found early.</li></ul>""",
   "faqs": [("How long does a crown usually last?", "Many crowns last 10 years or more with good care. It depends on the material, your bite, grinding and how well the edges are cleaned."),
            ("Can a dark line at the gum be fixed without a new crown?", "Sometimes it's gum recession rather than the crown. If it's the crown's metal showing, replacing it with an all-ceramic crown is usually the fix."),
            ("Does replacing a crown hurt?", "It's done under local anaesthetic. You may have some sensitivity for a few days afterwards."),
            ("Will I need a root canal when replacing a crown?", "Only if the nerve is inflamed or infected, or decay has reached it. The X-ray and tests show this before we start.")],
   "read_next": [("dental-crowns.html", "Dental Crowns"), ("veneers-vs-crowns.html", "Veneers vs crowns")],
   "sources": [NHS_TREAT, ADA_CROWN], "img": "clinic-treatment"},
  "ar": {"title": "إمتى التلبيس القديم محتاج يتغير؟",
   "seo_title": "تغيير التلبيس القديم: إمتى ولازم ليه | إنهانسد لطب الأسنان",
   "desc": "علامات إن التلبيس القديم محتاج يتغير: خط غامق عند اللثة، فراغ، تسوس عند الحافة، كسر أو وجع. وبيحصل إيه لما نغيره في عيادة إنهانسد بـ 6 أكتوبر.",
   "parent_name": "تلبيس الأسنان", "more": "اعرف أكتر عن تلبيس الأسنان",
   "lead": "باختصار: التلبيس مش محتاج يتغير عشان قديم وبس. بيتغير لو مكسور، أو بيتحرك، أو فيه تسريب عند الحافة، أو تسوس تحته، أو مش مظبوط على القفلة، أو شكله مش راكب مع باقي سنانك. الكشف والأشعة بيقولولنا ينفع يفضل ولا لأ.",
   "body": SHADA[1] + """<h2>علامات إن التلبيس محتاج يتغير</h2><ul><li>كسر أو شرخ أو مكان متآكل.</li><li>التلبيس بيتحرك أو بيقع.</li><li>خط غامق عند اللثة، غالباً من تلبيس معدن وبورسلين قديم أو انحسار لثة.</li><li>أكل بيتحشر، فراغ عند الحافة، أو طعم وحش حواليه.</li><li>وجع لما تعض، أو حساسية من الساقع.</li><li>تسوس عند الحافة باين في الأشعة.</li></ul>
<h2>علامات إنه غالباً ينفع يفضل</h2><ul><li>مظبوط ومفيش فراغ عند الحافة في الكشف.</li><li>مفيش تسوس تحته في الأشعة.</li><li>اللثة حواليه سليمة.</li><li>إنت مبسوط من شكله.</li></ul>
<h2>بيحصل إيه لما نغيره</h2><ul><li>بنشيل التلبيس القديم بحرص تحت بنج موضعي.</li><li>بننضف أي تسوس، ونبني السن لو محتاج.</li><li>بناخد مقاس أو سكان جديد، واللون بيتظبط على سنانك.</li><li>تلبيس مؤقت بيحمي السن لحد ما الجديد يتركب والقفلة تتظبط.</li></ul>
<h2>عشان التلبيس الجديد يعيش</h2><ul><li>فرّش عند حافة اللثة ونضّف بين السنان كل يوم.</li><li>البس واقي ليلي لو بتجز على سنانك.</li><li>بلاش تعض على تلج أو قشر مكسرات أو حاجات ناشفة.</li><li>تابع بانتظام عشان أي مشكلة عند الحافة تتلقط بدري.</li></ul>""",
   "faqs": [("التلبيس بيعيش قد إيه عادة؟", "تلبيسات كتير بتعيش 10 سنين أو أكتر مع العناية. بيعتمد على الخامة، والقفلة، والجز على السنان، ونضافة الأطراف."),
            ("الخط الغامق عند اللثة ينفع يتصلح من غير تغيير التلبيس؟", "أحياناً بيكون انحسار لثة مش التلبيس. لو المعدن هو اللي باين، تغييره لتلبيس سيراميك كامل غالباً هو الحل."),
            ("تغيير التلبيس بيوجع؟", "بيتعمل ببنج موضعي. ممكن تحس بحساسية بسيطة لكام يوم بعدها."),
            ("هحتاج حشو عصب لما أغير التلبيس؟", "بس لو العصب ملتهب أو التسوس وصله. الأشعة والاختبارات بتوضح ده قبل ما نبدأ.")],
   "read_next": [("dental-crowns.html", "تلبيس الأسنان"), ("veneers-vs-crowns.html", "فينير ولا تلبيس؟")],
   "sources": [NHS_TREAT, ADA_CROWN], "img": "clinic-treatment"}},

 "teeth-whitening-what-to-expect": {"parent": "teeth-whitening",
  "en": {"title": "Professional Teeth Whitening: What to Expect",
   "seo_title": "Professional Teeth Whitening: What to Expect | Enhanced",
   "desc": "What happens at a professional teeth whitening visit, who it suits, how long results last, sensitivity, and what whitening can't change, at our 6th of October clinic.",
   "parent_name": "Teeth Whitening", "more": "More about teeth whitening",
   "lead": "In short: professional whitening lightens the natural colour of your teeth using a whitening gel applied safely by the dental team. It starts with a check-up and usually a clean. Some sensitivity for a day or two is common. It doesn't change the colour of fillings, crowns or veneers.",
   "body": AHMED[0] + """<h2>Who it suits</h2><ul><li>Yellowing or staining from tea, coffee, smoking or age.</li><li>Healthy teeth and gums; decay and gum problems are treated first.</li><li>Not usually advised during pregnancy or breastfeeding.</li><li>Some deep or grey stains respond less well; we tell you honestly before starting.</li></ul>
<h2>What happens at the visit</h2><ul><li>Examination, and a scale and polish if there is tartar or surface stain.</li><li>We record your starting shade.</li><li>The gums are protected, then the whitening gel is applied in timed rounds.</li><li>We check the new shade and give you aftercare advice.</li></ul>
<h2>After whitening</h2><ul><li>Some sensitivity for 24 to 48 hours is common and usually settles on its own.</li><li>For the first 48 hours, avoid strongly coloured food and drinks such as tea, coffee, cola and tomato sauce.</li><li>Don't smoke, as it re-stains teeth quickly.</li><li>Results usually last months to a few years, depending on your habits.</li></ul>
<h2>What whitening can't do</h2><ul><li>It doesn't whiten fillings, crowns, veneers or bonding; they may need replacing to match.</li><li>It doesn't change tooth shape, gaps or chips; that's bonding or veneers.</li></ul>""",
   "faqs": [("Does whitening damage enamel?", "Professional whitening under dental supervision is considered safe for enamel when used as directed. Sensitivity is the most common side effect and is usually temporary."),
            ("How white will my teeth get?", "It depends on your natural shade and the type of staining. We record the starting shade and tell you what's realistic before we start."),
            ("Why do I need a check-up first?", "Whitening on decayed teeth or inflamed gums can be painful and won't give an even result. We treat these first."),
            ("Can I whiten if I have veneers or crowns?", "Your natural teeth will lighten but the veneers or crowns won't. We plan the shade together so everything matches.")],
   "read_next": [("teeth-whitening.html", "Teeth Whitening"), ("sensitivity-after-teeth-whitening.html", "Sensitivity after teeth whitening"), ("tooth-sensitivity.html", "What causes tooth sensitivity?")],
   "sources": [NHS_WHITE, ADA_WHITE], "img": "clinic-treatment"},
  "ar": {"title": "تبييض الأسنان عند الدكتور: هتتوقع إيه؟",
   "seo_title": "تبييض الأسنان في العيادة: هتتوقع إيه؟ | إنهانسد",
   "desc": "بيحصل إيه في جلسة تبييض الأسنان، مين يناسبه، النتيجة بتعيش قد إيه، الحساسية، وإيه اللي التبييض مش بيغيره، في عيادة إنهانسد بـ 6 أكتوبر.",
   "parent_name": "تبييض الأسنان", "more": "اعرف أكتر عن تبييض الأسنان",
   "lead": "باختصار: التبييض عند الدكتور بيفتّح اللون الطبيعي لسنانك بچل تبييض بيتحط بأمان على إيد فريق العيادة. بيبدأ بكشف وغالباً تنظيف جير. حساسية بسيطة ليوم أو اتنين طبيعية. التبييض مش بيغير لون الحشو أو التلبيس أو الفينير.",
   "body": AHMED[1] + """<h2>مين يناسبه</h2><ul><li>اصفرار أو تصبغات من الشاي أو القهوة أو التدخين أو السن.</li><li>سنان ولثة سليمة؛ التسوس ومشاكل اللثة بتتعالج الأول.</li><li>غالباً مش منصوح بيه أثناء الحمل أو الرضاعة.</li><li>بعض التصبغات العميقة أو الرمادي بتستجيب أقل؛ بنقولك بصراحة قبل ما نبدأ.</li></ul>
<h2>بيحصل إيه في الجلسة</h2><ul><li>كشف، وتنظيف جير وتلميع لو فيه جير أو تصبغات سطحية.</li><li>بنسجل لون سنانك قبل البداية.</li><li>بنحمي اللثة، وبعدين بنحط چل التبييض على مراحل محسوبة.</li><li>بنشوف اللون الجديد ونديك نصايح بعد الجلسة.</li></ul>
<h2>بعد التبييض</h2><ul><li>حساسية لمدة 24 لـ 48 ساعة طبيعية وغالباً بتروح لوحدها.</li><li>أول 48 ساعة، بلاش أكل ومشروبات لونها غامق زي الشاي والقهوة والكولا وصوص الطماطم.</li><li>بلاش تدخين، لأنه بيرجّع التصبغات بسرعة.</li><li>النتيجة غالباً بتعيش من شهور لكام سنة، حسب عاداتك.</li></ul>
<h2>إيه اللي التبييض مش بيعمله</h2><ul><li>مش بيبيّض الحشو أو التلبيس أو الفينير؛ ممكن يحتاجوا تغيير عشان اللون يبقى واحد.</li><li>مش بيغير شكل السنان أو الفراغات أو الكسور؛ ده حشو تجميلي أو فينير.</li></ul>""",
   "faqs": [("التبييض بيضر المينا؟", "التبييض عند الدكتور وتحت إشرافه بيعتبر آمن على المينا لما يتعمل صح. الحساسية أشهر عرض جانبي وغالباً مؤقتة."),
            ("سناني هتبيض قد إيه؟", "بيعتمد على لونك الطبيعي ونوع التصبغات. بنسجل اللون قبل البداية ونقولك المتوقع بصراحة."),
            ("ليه محتاج كشف الأول؟", "التبييض على سنان فيها تسوس أو لثة ملتهبة ممكن يوجع وما يديش نتيجة متساوية. بنعالج ده الأول."),
            ("ينفع أبيّض وعندي فينير أو تلبيس؟", "سنانك الطبيعية هتفتح لكن الفينير أو التلبيس لأ. بنخطط اللون مع بعض عشان كله يبقى راكب.")],
   "read_next": [("teeth-whitening.html", "تبييض الأسنان"), ("sensitivity-after-teeth-whitening.html", "حساسية بعد تبييض الأسنان"), ("tooth-sensitivity.html", "ليه سناني حساسة؟")],
   "sources": [NHS_WHITE, ADA_WHITE], "img": "clinic-treatment"}},

 "signs-you-need-a-filling": {"parent": "cosmetic-fillings",
  "en": {"title": "Signs You May Need a Dental Filling",
   "seo_title": "Signs You May Need a Dental Filling | Enhanced Dental",
   "desc": "Sensitivity to sweets, a hole or dark spot, food getting stuck, or a rough edge? Signs of tooth decay that may need a filling, and how we treat it in 6th of October.",
   "parent_name": "Tooth-Coloured Fillings", "more": "More about tooth-coloured fillings",
   "lead": "In short: early decay often causes no pain at all, which is why check-ups and X-rays matter. Signs include sensitivity to sweet or cold, a visible hole or dark spot, food catching between teeth, or a rough or broken edge. Treated early, decay usually needs a small filling; left, it can reach the nerve.",
   "body": AHMED_R[0] + """<h2>Common signs</h2><ul><li>A short sharp twinge with sweet, cold or hot food and drinks.</li><li>A hole, pit, or brown or black spot on a tooth.</li><li>Food catching in the same place between two teeth.</li><li>A rough, sharp or chipped edge your tongue keeps finding.</li><li>An old filling that's cracked, dark at the edge, or has fallen out.</li></ul>
<h2>Why no pain doesn't mean no decay</h2><ul><li>Decay between teeth often can't be seen in a mirror and only shows on X-ray.</li><li>By the time it hurts constantly, it may be close to the nerve.</li><li>Small fillings are quicker, cheaper and keep more of your tooth than root canal treatment.</li></ul>
<h2>What happens</h2><ul><li>Examination, and X-rays where needed.</li><li>The area is numbed if needed, the decay removed, and the tooth cleaned.</li><li>A tooth-coloured composite filling is bonded and shaped to your bite.</li><li>It's polished so it blends in and feels smooth.</li></ul>
<h2>See us soon if</h2><ul><li>Pain lingers after the cold or sweet is gone, or wakes you at night.</li><li>There's swelling or a bad taste near a tooth.</li></ul>""",
   "faqs": [("Can a small cavity heal by itself?", "Very early enamel changes can sometimes be stopped with fluoride and better cleaning. Once there is a hole, it needs a filling."),
            ("Do fillings hurt?", "Small fillings sometimes need no anaesthetic. For deeper ones we numb the tooth first, so you feel pressure rather than pain."),
            ("How long does a tooth-coloured filling last?", "Often many years with good care. Size, position, grinding and diet all affect how long it lasts."),
            ("Can I eat after a composite filling?", "Yes. Composite sets immediately with a light. Wait until the numbness wears off so you don't bite your lip or cheek.")],
   "read_next": [("cosmetic-fillings.html", "Tooth-Coloured Fillings"), ("tooth-sensitivity.html", "What causes tooth sensitivity?"), ("tooth-nerve-inflammation.html", "Tooth nerve inflammation")],
   "sources": [NHS_DECAY, ADA_FILL], "img": "clinic-treatment"},
  "ar": {"title": "علامات إنك محتاج حشو",
   "seo_title": "علامات إنك محتاج حشو أسنان | إنهانسد لطب الأسنان",
   "desc": "حساسية من الحلو، خرم أو بقعة سودا، أكل بيتحشر، أو حافة خشنة؟ علامات التسوس اللي ممكن تحتاج حشو، وإزاي بنعالجه في عيادة إنهانسد بـ 6 أكتوبر.",
   "parent_name": "الحشو التجميلي", "more": "اعرف أكتر عن الحشو التجميلي",
   "lead": "باختصار: التسوس في أوله غالباً مش بيوجع خالص، وعشان كده الكشف والأشعة مهمين. العلامات: حساسية من الحلو أو الساقع، خرم أو بقعة غامقة، أكل بيتحشر بين السنان، أو حافة خشنة أو مكسورة. لو اتعالج بدري، غالباً حشو صغير؛ لو اتساب، ممكن يوصل للعصب.",
   "body": AHMED_R[1] + """<h2>العلامات الشائعة</h2><ul><li>وجع حاد وقصير مع الحلو أو الساقع أو السخن.</li><li>خرم أو حفرة أو بقعة بني أو سودا على السن.</li><li>أكل بيتحشر في نفس المكان بين سنتين.</li><li>حافة خشنة أو حادة أو مكسورة لسانك بيلاقيها على طول.</li><li>حشو قديم مشروخ، أو غامق عند الحافة، أو وقع.</li></ul>
<h2>ليه مفيش وجع مش معناه مفيش تسوس</h2><ul><li>التسوس بين السنان غالباً مش بيبان في المراية وبيظهر بس في الأشعة.</li><li>لما يبقى بيوجع على طول، ممكن يكون قرّب من العصب.</li><li>الحشو الصغير أسرع وأرخص وبيحافظ على سنك أكتر من حشو العصب.</li></ul>
<h2>بيحصل إيه</h2><ul><li>كشف، وأشعة لو محتاجين.</li><li>بنبنّج المكان لو محتاج، نشيل التسوس، وننضف السن.</li><li>حشو كومبوزيت بلون السن بيتلزق ويتشكل على قفلتك.</li><li>بيتلمّع عشان يبان طبيعي ويبقى ناعم.</li></ul>
<h2>تعالالنا قريب لو</h2><ul><li>الوجع بيفضل بعد ما الساقع أو الحلو يروح، أو بيصحيك بالليل.</li><li>فيه ورم أو طعم وحش جنب سن.</li></ul>""",
   "faqs": [("التسوس الصغير ممكن يخف لوحده؟", "التغيرات البدرية جداً في المينا أحياناً بتقف بالفلورايد والتنضيف الأحسن. لما يبقى فيه خرم، لازم حشو."),
            ("الحشو بيوجع؟", "الحشو الصغير أحياناً مش محتاج بنج. للحشو الأعمق بنبنّج السن الأول، فبتحس بضغط مش وجع."),
            ("الحشو التجميلي بيعيش قد إيه؟", "غالباً سنين كتير مع العناية. الحجم والمكان والجز على السنان والأكل كلهم بيأثروا."),
            ("ينفع آكل بعد الحشو الكومبوزيت؟", "أيوه. الكومبوزيت بيتصلب على طول بالضوء. استنى البنج يروح عشان متعضش شفايفك أو خدك.")],
   "read_next": [("cosmetic-fillings.html", "الحشو التجميلي"), ("tooth-sensitivity.html", "ليه سناني حساسة؟"), ("tooth-nerve-inflammation.html", "التهاب عصب السن")],
   "sources": [NHS_DECAY, ADA_FILL], "img": "clinic-treatment"}},

 "broken-tooth": {"parent": "emergency-dental-care",
  "en": {"title": "Broken or Chipped Tooth: What to Do",
   "seo_title": "Broken or Chipped Tooth: What to Do Now | Enhanced Dental",
   "desc": "Broke or chipped a tooth? What to do right now, what to avoid, how urgent it is, and how it can be repaired. 24/7 dental emergency line in 6th of October.",
   "parent_name": "Emergency Dental Care", "more": "More about emergency dental care",
   "lead": "In short: rinse your mouth with warm water, keep any broken piece in milk or a clean container, and call or WhatsApp us. A small chip with no pain can usually wait a day or two. A large break, a break with pain or bleeding, or a pink or red spot in the broken tooth needs seeing quickly.",
   "body": AHMED[0] + """<h2>Right now</h2><ul><li>Rinse gently with warm water.</li><li>If there's bleeding, press a clean gauze on the area for 10 minutes.</li><li>Keep any broken piece in milk or a clean container and bring it with you.</li><li>For pain, take a painkiller you normally use safely, at the dose on the leaflet.</li><li>Cover a sharp edge with sugar-free gum or dental wax to protect your tongue and cheek.</li></ul>
<h2>Don't</h2><ul><li>Don't chew on that side.</li><li>Don't put aspirin on the gum.</li><li>Don't try to glue the piece back yourself.</li></ul>
<h2>How urgent is it?</h2><ul><li><strong>Can usually wait a day or two:</strong> a small chip with no pain or sensitivity.</li><li><strong>See us the same day:</strong> a large break, pain, sensitivity to air or cold, or a pink or red spot in the tooth (the nerve may be exposed).</li><li><strong>Go to a hospital emergency department:</strong> a facial injury with heavy bleeding, a possible broken jaw, or difficulty breathing or swallowing.</li></ul>
<h2>How it can be repaired</h2><ul><li>A small chip: smoothing, or a tooth-coloured filling (bonding).</li><li>A larger break: a bigger filling or a crown.</li><li>If the nerve is exposed or damaged: root canal treatment, then a crown.</li><li>If the tooth is split down to the root, it may not be saveable; we discuss the options with you.</li></ul>""",
   "faqs": [("Is a chipped tooth an emergency?", "A small painless chip usually isn't. A large break, pain, or a pink spot in the tooth should be seen the same day."),
            ("Can the broken piece be stuck back on?", "Sometimes, if it's a clean break and the piece is kept moist. Bring it with you in milk and we'll check."),
            ("Do you see emergencies at night?", "Our emergency line is open 24/7 on 010 33522085 by call or WhatsApp. Outside clinic hours (2–10 PM), a dentist arranges to open the clinic for you."),
            ("My child broke a baby tooth. What should I do?", "Rinse, keep the piece, and call us. Baby teeth injuries should be checked to protect the adult tooth underneath.")],
   "read_next": [("emergency-dental-care.html", "Emergency Dental Care"), ("is-it-a-dental-emergency.html", "Is it a dental emergency?"), ("cosmetic-fillings.html", "Tooth-Coloured Fillings")],
   "sources": [NHS_ABSC, ADA_EMERG], "img": "clinic-treatment"},
  "ar": {"title": "سنتي اتكسرت أو اتشطفت: أعمل إيه؟",
   "seo_title": "سنة مكسورة أو متشطفة: تعمل إيه دلوقتي؟ | إنهانسد",
   "desc": "سنتك اتكسرت أو اتشطفت؟ تعمل إيه دلوقتي، إيه اللي متعملوش، الموضوع مستعجل قد إيه، وإزاي بتتصلح. خط طوارئ أسنان 24 ساعة في 6 أكتوبر.",
   "parent_name": "طوارئ الأسنان", "more": "اعرف أكتر عن طوارئ الأسنان",
   "lead": "باختصار: اتمضمض بمية دافية، احتفظ بالحتة المكسورة في لبن أو علبة نضيفة، وكلّمنا أو ابعت واتساب. الشطفة الصغيرة من غير وجع غالباً تستنى يوم أو اتنين. الكسر الكبير، أو الكسر مع وجع أو دم، أو نقطة بمبي أو حمرا في السنة، لازم تتشاف بسرعة.",
   "body": AHMED[1] + """<h2>دلوقتي حالاً</h2><ul><li>اتمضمض بهدوء بمية دافية.</li><li>لو فيه دم، اضغط بشاش نضيف على المكان 10 دقايق.</li><li>احتفظ بأي حتة مكسورة في لبن أو علبة نضيفة وهاتها معاك.</li><li>للوجع، خد مسكن بتاخده عادة بأمان، بالجرعة اللي في النشرة.</li><li>غطّي الحافة الحادة بلبانة من غير سكر أو شمع أسنان عشان تحمي لسانك وخدك.</li></ul>
<h2>متعملش</h2><ul><li>متمضغش على الناحية دي.</li><li>متحطش أسبرين على اللثة.</li><li>متحاولش تلزق الحتة بنفسك.</li></ul>
<h2>الموضوع مستعجل قد إيه؟</h2><ul><li><strong>غالباً يستنى يوم أو اتنين:</strong> شطفة صغيرة من غير وجع أو حساسية.</li><li><strong>تعالالنا نفس اليوم:</strong> كسر كبير، وجع، حساسية من الهوا أو الساقع، أو نقطة بمبي أو حمرا في السنة (ممكن العصب يكون مكشوف).</li><li><strong>روح طوارئ مستشفى:</strong> إصابة في الوش مع نزيف شديد، احتمال كسر في الفك، أو صعوبة في النفس أو البلع.</li></ul>
<h2>بتتصلح إزاي</h2><ul><li>شطفة صغيرة: تنعيم، أو حشو تجميلي بلون السن.</li><li>كسر أكبر: حشو أكبر أو تلبيس.</li><li>لو العصب مكشوف أو اتأذى: حشو عصب وبعدين تلبيس.</li><li>لو السنة مشروخة لحد الجذر، ممكن ما ينفعش ننقذها؛ بنتكلم معاك في الاختيارات.</li></ul>""",
   "faqs": [("السنة المتشطفة طوارئ؟", "الشطفة الصغيرة من غير وجع غالباً لأ. الكسر الكبير أو الوجع أو النقطة البمبي في السنة لازم تتشاف نفس اليوم."),
            ("الحتة المكسورة ممكن تتلزق تاني؟", "أحياناً، لو الكسر نضيف والحتة فضلت مبلولة. هاتها في لبن ونشوف."),
            ("بتستقبلوا طوارئ بالليل؟", "خط الطوارئ شغال 24 ساعة على 010 33522085 مكالمة أو واتساب. بره مواعيد العيادة (2–10 مساءً) دكتور بيرتب ويفتحلك العيادة."),
            ("ابني كسر سنة لبني. أعمل إيه؟", "مضمضة، احتفظ بالحتة، وكلّمنا. إصابات السنان اللبني لازم تتكشف عشان نحمي السنة الدايمة اللي تحتها.")],
   "read_next": [("emergency-dental-care.html", "طوارئ الأسنان"), ("is-it-a-dental-emergency.html", "هل دي طوارئ أسنان؟"), ("cosmetic-fillings.html", "الحشو التجميلي")],
   "sources": [NHS_ABSC, ADA_EMERG], "img": "clinic-treatment"}},

 "dental-implant-care": {"parent": "dental-implants",
  "en": {"title": "How to Look After Your Dental Implants",
   "seo_title": "How to Look After Your Dental Implants | Enhanced Dental",
   "desc": "How to clean and care for dental implants: the first days after surgery, daily cleaning, check-ups, and warning signs to watch for, from our 6th of October clinic.",
   "parent_name": "Dental Implants", "more": "More about dental implants",
   "lead": "In short: clean an implant as carefully as a natural tooth, with extra attention to the gum line around it. In the first days after surgery, follow your aftercare sheet and keep the area clean. Long term, daily brushing, cleaning between teeth, no smoking and regular check-ups protect the bone that holds the implant.",
   "body": IMP[0] + """<h2>The first days after surgery</h2><ul><li>Some swelling and discomfort for a few days is normal; a cold compress on the cheek helps in the first 24 hours.</li><li>Eat soft, lukewarm food and chew on the other side.</li><li>Don't smoke, and avoid rinsing hard or spitting forcefully on the first day.</li><li>Take any medicines exactly as prescribed, and keep the follow-up appointment.</li></ul>
<h2>Daily care once healed</h2><ul><li>Brush twice a day with a soft brush, angling it toward the gum line around the implant.</li><li>Clean between teeth and around the implant once a day with interdental brushes or floss.</li><li>A water flosser can help around implant bridges, if your dentist recommends one.</li></ul>
<h2>Check-ups</h2><ul><li>Regular check-ups and professional cleaning, usually every 6 months or as advised.</li><li>X-rays from time to time to check the bone level around the implant.</li><li>Wear a night guard if you grind your teeth.</li></ul>
<h2>Warning signs: contact us if</h2><ul><li>The gum around the implant bleeds, swells, or has pus.</li><li>The crown feels loose or the bite changes.</li><li>Pain when chewing on the implant.</li><li>After surgery: bleeding that won't stop with pressure, fever, or swelling that worsens after day 3.</li></ul>""",
   "faqs": [("Can an implant get decay?", "The implant itself can't decay, but the gum and bone around it can become inflamed (peri-implantitis) if plaque builds up."),
            ("Can I use an electric toothbrush on implants?", "Yes. A soft electric or manual brush both work well. Focus on the gum line around the implant."),
            ("When can I eat normally after implant surgery?", "Soft food for the first days. Your surgeon tells you when you can chew normally on that side, depending on your case and whether the tooth was fitted immediately."),
            ("Does smoking really matter for implants?", "Yes. Smoking slows healing and is linked to more bone loss and failure around implants. Stopping, or at least cutting down, helps.")],
   "read_next": [("dental-implants.html", "Dental Implants"), ("how-long-do-implants-last.html", "How long do dental implants last?"), ("korean-vs-swiss-implants.html", "Korean vs Swiss implants")],
   "sources": [NHS_IMP, ADA_IMP], "img": "clinic-treatment"},
  "ar": {"title": "إزاي تحافظ على زراعة الأسنان؟",
   "seo_title": "العناية بزراعة الأسنان: إزاي تحافظ عليها | إنهانسد",
   "desc": "إزاي تنضّف زراعة الأسنان وتحافظ عليها: أول أيام بعد العملية، التنضيف اليومي، المتابعة، والعلامات اللي لازم تاخد بالك منها، من عيادة إنهانسد في 6 أكتوبر.",
   "parent_name": "زراعة الأسنان", "more": "اعرف أكتر عن زراعة الأسنان",
   "lead": "باختصار: نضّف الزرعة بنفس اهتمام السنة الطبيعية، مع تركيز زيادة على حافة اللثة حواليها. أول أيام بعد العملية، امشي على ورقة التعليمات وخلّي المكان نضيف. على المدى الطويل، التفريش اليومي والتنضيف بين السنان والبعد عن التدخين والمتابعة بيحموا العضم اللي ماسك الزرعة.",
   "body": IMP[1] + """<h2>أول أيام بعد العملية</h2><ul><li>ورم ووجع بسيط لكام يوم طبيعي؛ كمادة باردة على الخد أول 24 ساعة بتساعد.</li><li>كُل أكل طري ودافي وامضغ على الناحية التانية.</li><li>بلاش تدخين، ومتتمضمضش أو تتف جامد أول يوم.</li><li>خد أي أدوية زي ما اتكتبت بالظبط، والتزم بميعاد المتابعة.</li></ul>
<h2>العناية اليومية بعد الالتئام</h2><ul><li>فرّش مرتين في اليوم بفرشة ناعمة، ومَيّلها ناحية حافة اللثة حوالين الزرعة.</li><li>نضّف بين السنان وحوالين الزرعة مرة في اليوم بفرشة بين الأسنان أو خيط.</li><li>جهاز الخيط المائي ممكن يساعد حوالين كباري الزرعات، لو الدكتور نصح بيه.</li></ul>
<h2>المتابعة</h2><ul><li>كشف وتنظيف دوري، غالباً كل 6 شهور أو حسب نصيحة الدكتور.</li><li>أشعة من وقت للتاني نطمن بيها على العضم حوالين الزرعة.</li><li>البس واقي ليلي لو بتجز على سنانك.</li></ul>
<h2>علامات خطر: كلّمنا لو</h2><ul><li>اللثة حوالين الزرعة بتنزل دم، أو وارمة، أو فيها صديد.</li><li>التاج حاسس إنه بيتحرك أو القفلة اتغيرت.</li><li>وجع لما تمضغ على الزرعة.</li><li>بعد العملية: نزيف مش بيقف مع الضغط، حرارة، أو ورم بيزيد بعد اليوم التالت.</li></ul>""",
   "faqs": [("الزرعة ممكن تسوّس؟", "الزرعة نفسها مش بتسوّس، لكن اللثة والعضم حواليها ممكن يلتهبوا لو البلاك اتجمع."),
            ("ينفع فرشة كهربا على الزرعة؟", "أيوه. الفرشة الناعمة الكهربا أو العادية الاتنين كويسين. ركّز على حافة اللثة حوالين الزرعة."),
            ("إمتى آكل عادي بعد عملية الزرعة؟", "أكل طري أول أيام. الجراح بيقولك إمتى تمضغ عادي على الناحية دي، حسب حالتك ولو السنة اتركبت على طول."),
            ("التدخين فعلاً بيفرق مع الزرعة؟", "أيوه. التدخين بيبطّأ الالتئام ومرتبط بفقد عضم وفشل أكتر حوالين الزرعات. البطلان، أو على الأقل التقليل، بيساعد.")],
   "read_next": [("dental-implants.html", "زراعة الأسنان"), ("how-long-do-implants-last.html", "زراعة الأسنان بتعيش قد إيه؟"), ("korean-vs-swiss-implants.html", "زرعة كوري ولا سويسري؟")],
   "sources": [NHS_IMP, ADA_IMP], "img": "clinic-treatment"}},
}

LINKS = [("dental-crowns", "replace-old-crown"), ("teeth-whitening", "teeth-whitening-what-to-expect"),
         ("cosmetic-fillings", "signs-you-need-a-filling"), ("emergency-dental-care", "broken-tooth"),
         ("is-it-a-dental-emergency", "broken-tooth"), ("dental-implants", "dental-implant-care")]

L.run(sys.argv[1] if len(sys.argv) > 1 else "public", ARTICLES, LINKS)

#!/usr/bin/env python3
"""Five patient guides (AR + EN): root canal pain, implant lifespan,
Korean vs Swiss implants, scaling frequency, tooth sensitivity."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import artgen_lib as L

WHO_RC = ('<p><a href="doctors.html" style="color:var(--gold)">Who treats you: Dr. Momen Gabr, endodontist (doctorate)</a></p>',
          '<p><a href="doctors.html" style="color:var(--gold)">مين بيعالجك: د. مؤمن جبر، أخصائي علاج الجذور (دكتوراه)</a></p>')
WHO_IMP = ('<p><a href="doctors.html" style="color:var(--gold)">Who treats you: Dr. Mahmoud Atef, oral surgeon &amp; implantologist</a></p>',
           '<p><a href="doctors.html" style="color:var(--gold)">مين بيعالجك: د. محمود عاطف، جراح فم وأخصائي زراعة الأسنان</a></p>')

NHS_RC = ("https://www.nhs.uk/conditions/root-canal-treatment/", "NHS – Root canal treatment")
ADA_RC = ("https://www.mouthhealthy.org/all-topics-a-z/root-canals", "ADA MouthHealthy – Root canals")
AAE = ("https://www.aae.org/patients/root-canal-treatment/what-is-a-root-canal/", "American Association of Endodontists – Root canal treatment")
NHS_IMP = ("https://www.nhs.uk/conditions/dental-implants/", "NHS – Dental implants")
ADA_IMP = ("https://www.mouthhealthy.org/all-topics-a-z/dental-implants", "ADA MouthHealthy – Dental implants")
NHS_GUM = ("https://www.nhs.uk/conditions/gum-disease/", "NHS – Gum disease")
ADA_CLEAN = ("https://www.mouthhealthy.org/all-topics-a-z/dental-visits", "ADA MouthHealthy – Dental visits")
NHS_SENS = ("https://www.nhs.uk/conditions/sensitive-teeth/", "NHS – Sensitive teeth")
ADA_SENS = ("https://www.mouthhealthy.org/all-topics-a-z/sensitive-teeth", "ADA MouthHealthy – Sensitive teeth")

ARTICLES = {
 "does-root-canal-hurt": {"parent": "root-canal-treatment",
  "en": {"title": "Does Root Canal Treatment Hurt?",
   "seo_title": "Does Root Canal Treatment Hurt? | Enhanced Dental",
   "desc": "Does a root canal hurt? What you feel during and after treatment, how long soreness lasts, and how our endodontist keeps it comfortable in 6th of October.",
   "parent_name": "Root Canal Treatment", "more": "More about root canal treatment",
   "lead": "In short: with local anaesthetic, most people feel pressure but not pain during a root canal. Some tenderness when biting for a few days afterwards is common and usually eased by everyday painkillers. The pain people dread is usually the infection before treatment, which the root canal removes.",
   "body": WHO_RC[0] + """<h2>During the treatment</h2><ul><li>The tooth and gum are numbed with local anaesthetic before we start.</li><li>You may feel pressure, vibration and the sound of the instruments, but sharp pain is not expected. If you feel anything sharp, raise your hand and we add more anaesthetic.</li><li>A very inflamed tooth can take longer to numb; we test it before starting.</li><li>Treatment usually takes one or two visits, depending on the tooth and the infection.</li></ul>
<h2>After the treatment</h2><ul><li>The tooth may feel tender when you bite for a few days, as the tissues around the root settle.</li><li>An everyday painkiller you normally take safely, at the dose on the leaflet, is usually enough.</li><li>Avoid chewing hard food on that side until the final filling or crown is placed.</li><li>Pain should improve day by day. If it gets worse, or you notice swelling, contact us.</li></ul>
<h2>Why waiting usually hurts more</h2><ul><li>An inflamed or infected nerve can cause throbbing pain, pain at night, and pain with hot drinks.</li><li>Left untreated, infection can spread to the bone and cause an abscess and swelling.</li><li>Treating early is usually quicker and more comfortable than treating an abscess.</li></ul>
<h2>Contact us or seek urgent help if</h2><ul><li>Swelling appears or grows after treatment.</li><li>Pain is getting worse rather than better after 3 days.</li><li>The temporary filling falls out.</li><li>Swelling spreads to the eye or neck, or you have trouble swallowing or breathing: go to a hospital emergency department.</li></ul>""",
   "faqs": [("Is a root canal more painful than an extraction?", "Both are done under local anaesthetic. A root canal keeps your natural tooth, and recovery is usually a few days of mild tenderness."),
            ("Will I need antibiotics?", "Usually not. Removing the infected nerve is the treatment. Antibiotics are only for specific cases, such as spreading swelling or fever, and the dentist decides."),
            ("Can I go to work after a root canal?", "Most people go back to work or study the same day. Your lip may stay numb for a few hours, so avoid hot drinks and chewing until it wears off."),
            ("Why does the tooth still feel sore a week later?", "Mild tenderness on biting can last a few days to about a week. If it is getting worse, or there is swelling, contact us so we can check it.")],
   "read_next": [("root-canal-treatment.html", "Root Canal Treatment"), ("tooth-nerve-inflammation.html", "Tooth nerve inflammation"), ("root-canal-cost.html", "Root canal cost")],
   "sources": [NHS_RC, ADA_RC, AAE], "img": "clinic-treatment"},
  "ar": {"title": "علاج العصب بيوجع؟",
   "seo_title": "حشو العصب بيوجع؟ الحقيقة قبل وبعد العلاج | إنهانسد",
   "desc": "حشو العصب بيوجع؟ هتحس بإيه أثناء العلاج وبعده، الألم بيفضل قد إيه، وإزاي أخصائي علاج الجذور بيخلي العلاج مريح في عيادة إنهانسد بـ 6 أكتوبر.",
   "parent_name": "حشو العصب", "more": "اعرف أكتر عن حشو العصب",
   "lead": "باختصار: مع البنج الموضعي، أغلب الناس بتحس بضغط مش ألم أثناء حشو العصب. وجع خفيف لما تعض لكام يوم بعدها طبيعي، وغالباً بيروح بمسكن عادي. الألم اللي الناس بتخاف منه غالباً بيبقى من الالتهاب قبل العلاج، والعلاج نفسه هو اللي بيشيله.",
   "body": WHO_RC[1] + """<h2>أثناء العلاج</h2><ul><li>بنبنّج السن واللثة قبل ما نبدأ.</li><li>ممكن تحس بضغط واهتزاز وصوت الأدوات، لكن مش متوقع ألم حاد. لو حسيت بأي وجع، ارفع إيدك ونزوّد البنج.</li><li>السن الملتهب جداً ممكن ياخد وقت أطول عشان يتبنج؛ بنختبره قبل ما نبدأ.</li><li>العلاج غالباً جلسة أو اتنين حسب السن والالتهاب.</li></ul>
<h2>بعد العلاج</h2><ul><li>السن ممكن يوجعك شوية لما تعض لكام يوم، لحد ما الأنسجة حوالين الجذر تهدى.</li><li>مسكن بتاخده عادة بأمان، بالجرعة اللي في النشرة، غالباً بيكفي.</li><li>متمضغش أكل ناشف على الناحية دي لحد ما الحشو النهائي أو التلبيس يتركب.</li><li>الوجع المفروض يقل يوم بعد يوم. لو بيزيد أو ظهر ورم، كلّمنا.</li></ul>
<h2>ليه التأجيل غالباً بيوجع أكتر</h2><ul><li>العصب الملتهب ممكن يعمل وجع نابض، وجع بالليل، ووجع مع المشروبات السخنة.</li><li>لو اتساب، الالتهاب ممكن يوصل للعضم ويعمل خراج وورم.</li><li>العلاج بدري غالباً أسرع وأريح من علاج خراج.</li></ul>
<h2>كلّمنا أو اطلب مساعدة فوراً لو</h2><ul><li>ظهر ورم أو كبر بعد العلاج.</li><li>الوجع بيزيد بدل ما يقل بعد 3 أيام.</li><li>الحشو المؤقت وقع.</li><li>الورم وصل للعين أو الرقبة، أو عندك صعوبة في البلع أو النفس: روح طوارئ مستشفى فوراً.</li></ul>""",
   "faqs": [("حشو العصب أوجع من الخلع؟", "الاتنين بيتعملوا ببنج موضعي. حشو العصب بيحافظ على سنك الطبيعي، والتعافي غالباً كام يوم وجع خفيف."),
            ("هحتاج مضاد حيوي؟", "غالباً لأ. شيل العصب الملتهب هو العلاج. المضاد الحيوي لحالات معينة زي ورم بيمتد أو حرارة، والدكتور هو اللي يقرر."),
            ("ينفع أروح الشغل بعد حشو العصب؟", "أغلب الناس بترجع شغلها أو دراستها نفس اليوم. الشفة ممكن تفضل متبنجة كام ساعة، فبلاش مشروبات سخنة أو مضغ لحد ما البنج يروح."),
            ("ليه السن لسه بيوجعني بعد أسبوع؟", "وجع خفيف مع العض ممكن يستمر من كام يوم لحد أسبوع تقريباً. لو بيزيد أو فيه ورم، كلّمنا نطمن عليه.")],
   "read_next": [("root-canal-treatment.html", "حشو العصب"), ("tooth-nerve-inflammation.html", "التهاب عصب السن"), ("root-canal-cost.html", "حشو العصب بكام؟")],
   "sources": [NHS_RC, ADA_RC, AAE], "img": "clinic-treatment"}},

 "how-long-do-implants-last": {"parent": "dental-implants",
  "en": {"title": "How Long Do Dental Implants Last?",
   "seo_title": "How Long Do Dental Implants Last? | Enhanced Dental",
   "desc": "How long do dental implants last? What affects an implant's lifespan, why the crown may need replacing first, and how to protect yours, from our 6th of October clinic.",
   "parent_name": "Dental Implants", "more": "More about dental implants",
   "lead": "In short: a well-placed implant that heals into healthy bone can last many years, often decades, with good cleaning and regular check-ups. The crown on top wears with chewing and may need replacing sooner than the implant itself. Smoking, gum disease and uncontrolled diabetes are the main risks.",
   "body": WHO_IMP[0] + """<h2>Implant and crown are different parts</h2><ul><li><strong>The implant</strong> is a small titanium post that fuses with the jawbone. Once healed, it is designed to stay long term.</li><li><strong>The crown</strong> is the visible tooth fixed on top. Like any crown, it can chip or wear and may need replacing after some years.</li></ul>
<h2>What helps an implant last</h2><ul><li>Enough healthy bone, checked on X-ray before surgery; some cases need a bone graft first.</li><li>Brushing twice a day and cleaning around the implant with floss or interdental brushes.</li><li>Check-ups and professional cleaning, usually every 6 months or as your dentist advises.</li><li>A night guard if you grind your teeth.</li></ul>
<h2>What raises the risk of problems</h2><ul><li>Smoking, which slows healing and increases bone loss around implants.</li><li>Gum disease around the implant (peri-implantitis), which can destroy the supporting bone.</li><li>Uncontrolled diabetes and some medical conditions or medicines.</li><li>Heavy grinding or biting hard objects.</li></ul>
<h2>Signs to get checked</h2><ul><li>Bleeding, swelling or pus around the implant.</li><li>The crown feels loose or the bite feels different.</li><li>Pain or discomfort when chewing on the implant.</li></ul>""",
   "faqs": [("Can an implant last a lifetime?", "Many implants last decades. No one can promise a lifetime, because it depends on your bone, gums, general health, habits and care."),
            ("Does the implant type change how long it lasts?", "Care, bone quality and correct placement matter most. The implant system is one factor, and the dentist explains the options for your case."),
            ("What happens if an implant fails?", "It is uncommon. If an implant does not fuse or loses bone, it can often be removed and, after healing and sometimes a bone graft, replaced."),
            ("Do implants need special cleaning?", "Clean them like natural teeth, plus interdental brushes or floss around the implant. Regular professional cleaning helps keep the gum around it healthy.")],
   "read_next": [("dental-implants.html", "Dental Implants"), ("dental-implant-cost.html", "Dental implant cost"), ("do-dental-implants-hurt.html", "Do dental implants hurt?")],
   "sources": [NHS_IMP, ADA_IMP], "img": "clinic-treatment"},
  "ar": {"title": "زراعة الأسنان بتعيش قد إيه؟",
   "seo_title": "زراعة الأسنان بتعيش قد إيه؟ العمر الافتراضي للزرعة | إنهانسد",
   "desc": "الزرعة بتعيش قد إيه؟ إيه اللي بيأثر على عمر زراعة الأسنان، ليه التاج ممكن يتغير قبلها، وإزاي تحافظ عليها، من عيادة إنهانسد في 6 أكتوبر.",
   "parent_name": "زراعة الأسنان", "more": "اعرف أكتر عن زراعة الأسنان",
   "lead": "باختصار: الزرعة اللي اتركبت صح والتحمت مع عضم سليم ممكن تعيش سنين طويلة، وكتير عشرات السنين، مع التنضيف الكويس والمتابعة. التاج اللي فوقها بيتأثر بالمضغ وممكن يحتاج تغيير قبل الزرعة نفسها. التدخين وأمراض اللثة والسكر غير المنتظم أكبر المخاطر.",
   "body": WHO_IMP[1] + """<h2>الزرعة والتاج جزئين مختلفين</h2><ul><li><strong>الزرعة</strong> مسمار تيتانيوم صغير بيلتحم مع عضم الفك. بعد الالتحام معمولة إنها تفضل لفترة طويلة.</li><li><strong>التاج</strong> هو السنة اللي باينة فوقها. زي أي تلبيس، ممكن يتكسر أو يتآكل ويحتاج تغيير بعد سنين.</li></ul>
<h2>إيه اللي بيطوّل عمر الزرعة</h2><ul><li>عضم كفاية وسليم، بنتأكد منه بالأشعة قبل العملية؛ بعض الحالات محتاجة ترقيع عضم الأول.</li><li>التفريش مرتين في اليوم وتنضيف حوالين الزرعة بالخيط أو فرشة بين الأسنان.</li><li>متابعة وتنظيف عند الدكتور، غالباً كل 6 شهور أو حسب ما الدكتور يقول.</li><li>واقي ليلي لو بتجز على سنانك.</li></ul>
<h2>إيه اللي بيزوّد احتمال المشاكل</h2><ul><li>التدخين، لأنه بيبطّأ الالتئام ويزوّد فقد العضم حوالين الزرعة.</li><li>التهاب اللثة حوالين الزرعة، وده ممكن ياكل العضم اللي ماسكها.</li><li>السكر غير المنتظم وبعض الأمراض أو الأدوية.</li><li>الجز الشديد أو العض على حاجات ناشفة.</li></ul>
<h2>علامات محتاجة كشف</h2><ul><li>دم أو ورم أو صديد حوالين الزرعة.</li><li>التاج حاسس إنه بيتحرك أو القفلة اتغيرت.</li><li>وجع أو عدم راحة لما تمضغ على الزرعة.</li></ul>""",
   "faqs": [("الزرعة ممكن تعيش العمر كله؟", "زرعات كتير بتعيش عشرات السنين. محدش يقدر يضمن العمر كله، لأنه بيعتمد على العضم واللثة وصحتك وعاداتك والعناية."),
            ("نوع الزرعة بيفرق في عمرها؟", "العناية وجودة العضم والتركيب الصح أهم حاجة. نوع الزرعة عامل من العوامل، والدكتور بيشرحلك الاختيارات المناسبة لحالتك."),
            ("لو الزرعة فشلت بيحصل إيه؟", "ده مش منتشر. لو الزرعة ما التحمتش أو حصل فقد عضم، غالباً بتتشال، وبعد الالتئام وأحياناً ترقيع عضم بتتركب تاني."),
            ("الزرعة محتاجة تنضيف خاص؟", "نضّفها زي السنان الطبيعية، مع فرشة بين الأسنان أو خيط حوالين الزرعة. التنظيف الدوري عند الدكتور بيحافظ على اللثة حواليها.")],
   "read_next": [("dental-implants.html", "زراعة الأسنان"), ("dental-implant-cost.html", "سعر زراعة الأسنان"), ("do-dental-implants-hurt.html", "زراعة الأسنان بتوجع؟")],
   "sources": [NHS_IMP, ADA_IMP], "img": "clinic-treatment"}},

 "korean-vs-swiss-implants": {"parent": "dental-implant-cost",
  "en": {"title": "Korean vs Swiss Dental Implants: What's the Difference?",
   "seo_title": "Korean vs Swiss Dental Implants: The Difference | Enhanced",
   "desc": "Korean, Swiss or Egyptian dental implant? How they differ, what matters more than the brand, and our prices in 6th of October: EGP 6,000, 11,000 and 13,000.",
   "parent_name": "Dental implant cost", "more": "See all implant prices",
   "lead": "In short: Egyptian, Korean and Swiss implants are all titanium posts that fuse with the jawbone. They differ mainly in manufacturer, research history, surface technology, parts availability and price. At Enhanced they cost EGP 6,000, 11,000 and 13,000 per implant, plus the crown. Bone quality, surgical planning and your cleaning usually matter more than the label.",
   "body": WHO_IMP[0] + """<h2>Our three options</h2><ul><li><strong>Egyptian implant:</strong> EGP 6,000. The most affordable option for suitable cases.</li><li><strong>Korean implant:</strong> EGP 11,000. A widely used mid-range option.</li><li><strong>Swiss implant:</strong> EGP 13,000. A premium option from long-established manufacturers.</li><li>The final crown is priced separately: a German zirconia crown is EGP 6,500 per tooth. Prices as of November 2026.</li></ul>
<h2>What actually differs between them</h2><ul><li><strong>Research history:</strong> premium systems usually have more years of published clinical studies behind them.</li><li><strong>Surface and design:</strong> manufacturers use different surface treatments and thread designs, which can affect how the bone attaches in some cases.</li><li><strong>Parts and follow-up:</strong> a widely available system makes future repairs and replacement parts easier.</li><li><strong>Price:</strong> it reflects these factors, not just the metal.</li></ul>
<h2>What matters more than the brand</h2><ul><li>Enough healthy bone, checked on X-ray, with a graft or sinus lift first if needed.</li><li>Careful planning and placement by an experienced surgeon.</li><li>No smoking, controlled diabetes, and healthy gums.</li><li>Brushing, cleaning around the implant, and regular check-ups.</li></ul>
<h2>How we help you choose</h2><ul><li>Examination and X-ray to assess your bone and bite.</li><li>We explain which options suit your case and why.</li><li>You get a written plan and cost before anything starts, and you choose.</li></ul>""",
   "faqs": [("Is a Swiss implant always better than a Korean one?", "Not always. All three can work well in the right case. The choice depends on your bone, the tooth position, your budget and your dentist's advice."),
            ("Does the implant price include the crown?", "No. The implant and crown are priced separately. For example, a Korean implant with a German zirconia crown totals EGP 17,500."),
            ("Will the implant brand change how long it lasts?", "It is one factor. Bone quality, correct placement, healthy gums, not smoking and regular cleaning usually matter more."),
            ("Can I choose the implant type myself?", "Yes. After the examination your dentist explains which options suit your case, and you decide with a written cost in hand.")],
   "read_next": [("dental-implant-cost.html", "Dental implant cost"), ("dental-implants.html", "Dental Implants"), ("how-long-do-implants-last.html", "How long do dental implants last?")],
   "sources": [NHS_IMP, ADA_IMP], "img": "clinic-treatment"},
  "ar": {"title": "زرعة كوري ولا سويسري؟ الفرق إيه",
   "seo_title": "زرعة كوري ولا سويسري؟ الفرق والأسعار | إنهانسد",
   "desc": "زرعة مصري ولا كوري ولا سويسري؟ الفرق بينهم، إيه الأهم من نوع الزرعة، وأسعارنا في 6 أكتوبر: 6,000 و11,000 و13,000 جنيه.",
   "parent_name": "سعر زراعة الأسنان", "more": "شوف كل أسعار الزراعة",
   "lead": "باختصار: الزرعة المصري والكوري والسويسري كلهم مسامير تيتانيوم بتلتحم مع عضم الفك. الفرق أساساً في الشركة المصنعة، وسنين الأبحاث، وتقنية السطح، وتوفر القطع، والسعر. في إنهانسد أسعارهم 6,000 و11,000 و13,000 جنيه للزرعة، والتاج منفصل. العضم والتخطيط الجراحي ونضافتك غالباً أهم من الماركة.",
   "body": WHO_IMP[1] + """<h2>الاختيارات التلاتة عندنا</h2><ul><li><strong>زرعة مصري:</strong> 6,000 جنيه. أوفر اختيار للحالات المناسبة.</li><li><strong>زرعة كوري:</strong> 11,000 جنيه. اختيار متوسط ومنتشر.</li><li><strong>زرعة سويسري:</strong> 13,000 جنيه. اختيار بريميوم من شركات قديمة في المجال.</li><li>التاج النهائي سعره منفصل: تاج زيركون ألماني 6,500 جنيه للسنة. الأسعار حسب نوفمبر 2026.</li></ul>
<h2>الفرق الحقيقي بينهم</h2><ul><li><strong>تاريخ الأبحاث:</strong> الأنظمة البريميوم غالباً وراها سنين أكتر من الدراسات المنشورة.</li><li><strong>السطح والتصميم:</strong> كل شركة ليها معالجة سطح وتصميم سنون مختلف، وده ممكن يأثر على التحام العضم في بعض الحالات.</li><li><strong>القطع والمتابعة:</strong> النظام المنتشر بيسهّل أي تصليح أو قطع غيار بعدين.</li><li><strong>السعر:</strong> بيعكس العوامل دي، مش المعدن بس.</li></ul>
<h2>إيه الأهم من الماركة</h2><ul><li>عضم كفاية وسليم بالأشعة، مع ترقيع أو رفع جيب أنفي الأول لو محتاج.</li><li>تخطيط وتركيب دقيق على إيد جراح خبرة.</li><li>بلاش تدخين، سكر منتظم، ولثة سليمة.</li><li>تفريش، تنضيف حوالين الزرعة، ومتابعة منتظمة.</li></ul>
<h2>بنساعدك تختار إزاي</h2><ul><li>كشف وأشعة نشوف بيها العضم والقفلة.</li><li>بنشرحلك أنهي اختيارات تناسب حالتك وليه.</li><li>بتاخد خطة مكتوبة بالتكلفة قبل أي حاجة، والاختيار ليك.</li></ul>""",
   "faqs": [("الزرعة السويسري دايماً أحسن من الكوري؟", "مش دايماً. التلاتة ممكن ينجحوا في الحالة المناسبة. الاختيار بيعتمد على العضم ومكان السنة وميزانيتك ونصيحة الدكتور."),
            ("سعر الزرعة شامل التاج؟", "لأ. الزرعة والتاج سعرهم منفصل. مثلاً زرعة كوري مع تاج زيركون ألماني إجماليها 17,500 جنيه."),
            ("نوع الزرعة هيفرق في عمرها؟", "هو عامل من العوامل. جودة العضم والتركيب الصح واللثة السليمة والبعد عن التدخين والتنضيف المنتظم غالباً أهم."),
            ("ينفع أختار نوع الزرعة بنفسي؟", "أيوه. بعد الكشف الدكتور بيشرحلك الأنواع المناسبة لحالتك، وإنت بتقرر والتكلفة مكتوبة قدامك.")],
   "read_next": [("dental-implant-cost.html", "سعر زراعة الأسنان"), ("dental-implants.html", "زراعة الأسنان"), ("how-long-do-implants-last.html", "زراعة الأسنان بتعيش قد إيه؟")],
   "sources": [NHS_IMP, ADA_IMP], "img": "clinic-treatment"}},

 "how-often-scaling": {"parent": "scaling-and-polishing",
  "en": {"title": "How Often Do You Need Scaling and Polishing?",
   "seo_title": "How Often Do You Need Scaling and Polishing? | Enhanced",
   "desc": "How often should you have your teeth scaled and polished? Why the answer differs between people, signs you're due, and what happens at a cleaning in 6th of October.",
   "parent_name": "Teeth Scaling & Polishing", "more": "More about scaling and polishing",
   "lead": "In short: many people do well with a professional clean every 6 to 12 months, but there is no single rule. People who build tartar quickly, smoke, have gum disease, diabetes or braces often need it every 3 to 6 months. Your dentist sets the interval after checking your gums.",
   "body": """<h2>Why the interval differs</h2><ul><li>Tartar builds up at different speeds depending on saliva, diet and cleaning habits.</li><li>Gum disease needs closer follow-up, often every 3 months at first.</li><li>Smoking, diabetes, pregnancy and fixed braces raise the risk of gum problems.</li><li>Implants, crowns and bridges need regular cleaning around their edges.</li></ul>
<h2>Signs you may be due</h2><ul><li>Gums that bleed when you brush or floss.</li><li>Hard yellow or brown deposits behind the lower front teeth or along the gum line.</li><li>Bad breath that doesn't go away.</li><li>Stains from tea, coffee or smoking.</li></ul>
<h2>What happens at a cleaning</h2><ul><li>A check of your teeth and gums.</li><li>Removal of tartar with an ultrasonic scaler and hand instruments.</li><li>Polishing to remove surface stains and smooth the teeth.</li><li>Advice on brushing and cleaning between your teeth, and when to come back.</li></ul>
<h2>Between visits</h2><ul><li>Brush twice a day with fluoride toothpaste for two minutes.</li><li>Clean between your teeth once a day.</li><li>Cut down on sugary snacks and drinks between meals.</li></ul>""",
   "faqs": [("Is it bad to have scaling too often?", "Professional scaling at the interval your dentist recommends is safe. It removes tartar, not healthy enamel."),
            ("Does scaling hurt?", "Most people feel scraping and vibration, and some sensitivity. If your gums are very inflamed, it can be more uncomfortable, and we can numb the area."),
            ("Will scaling whiten my teeth?", "It removes surface stains and tartar, so teeth often look brighter, but it doesn't change their natural colour. That needs whitening."),
            ("Can I skip scaling if I brush well?", "Good brushing slows tartar but can't remove it once it hardens. Regular check-ups tell you whether you need a clean.")],
   "read_next": [("scaling-and-polishing.html", "Teeth Scaling & Polishing"), ("does-scaling-damage-enamel.html", "Does scaling damage enamel?"), ("bleeding-gums.html", "Why do my gums bleed when I brush?")],
   "sources": [NHS_GUM, ADA_CLEAN], "img": "clinic-treatment"},
  "ar": {"title": "تنظيف الجير كل قد إيه؟",
   "seo_title": "تنظيف الجير كل قد إيه؟ إمتى تحتاجه | إنهانسد لطب الأسنان",
   "desc": "تنظيف الجير والتلميع كل قد إيه؟ ليه الإجابة بتختلف من شخص للتاني، علامات إنك محتاجه، وبيحصل إيه في الجلسة في عيادة إنهانسد بـ 6 أكتوبر.",
   "parent_name": "تنظيف الجير وتلميع الأسنان", "more": "اعرف أكتر عن تنظيف الجير",
   "lead": "باختصار: ناس كتير بيكفيها تنظيف عند الدكتور كل 6 لـ 12 شهر، لكن مفيش قاعدة واحدة. اللي الجير بيتكون عندهم بسرعة، أو المدخنين، أو عندهم التهاب لثة أو سكر أو تقويم، غالباً محتاجين كل 3 لـ 6 شهور. الدكتور بيحدد المدة بعد ما يكشف على اللثة.",
   "body": """<h2>ليه المدة بتختلف</h2><ul><li>الجير بيتكون بسرعات مختلفة حسب اللعاب والأكل وعادات التنضيف.</li><li>التهاب اللثة محتاج متابعة أقرب، غالباً كل 3 شهور في الأول.</li><li>التدخين والسكر والحمل والتقويم الثابت بيزوّدوا احتمال مشاكل اللثة.</li><li>الزرعات والتلبيسات والكباري محتاجة تنضيف منتظم عند أطرافها.</li></ul>
<h2>علامات إنك محتاج تنظيف</h2><ul><li>لثة بتنزل دم مع التفريش أو الخيط.</li><li>ترسبات ناشفة صفرا أو بني ورا السنان الأمامية التحتانية أو عند حافة اللثة.</li><li>ريحة فم مش بتروح.</li><li>تصبغات من الشاي أو القهوة أو التدخين.</li></ul>
<h2>بيحصل إيه في الجلسة</h2><ul><li>كشف على السنان واللثة.</li><li>إزالة الجير بجهاز الألتراسونيك وأدوات يدوية.</li><li>تلميع يشيل التصبغات السطحية ويخلي السنان ناعمة.</li><li>نصايح للتفريش والتنضيف بين السنان، وإمتى ترجع.</li></ul>
<h2>بين الجلسات</h2><ul><li>فرّش مرتين في اليوم بمعجون فيه فلورايد لمدة دقيقتين.</li><li>نضّف بين سنانك مرة في اليوم.</li><li>قلّل السكريات والمشروبات المسكرة بين الوجبات.</li></ul>""",
   "faqs": [("تنظيف الجير كتير بيضر؟", "التنظيف عند الدكتور بالمدة اللي بيحددها آمن. بيشيل الجير، مش المينا السليمة."),
            ("تنظيف الجير بيوجع؟", "أغلب الناس بتحس بكحت واهتزاز وشوية حساسية. لو اللثة ملتهبة جداً ممكن يبقى مزعج أكتر، وممكن نبنّج المكان."),
            ("تنظيف الجير هيبيض سناني؟", "بيشيل التصبغات السطحية والجير، فالسنان غالباً بتبان أفتح، لكنه مش بيغير لونها الطبيعي. ده محتاج تبييض."),
            ("ينفع ما أعملش تنظيف لو بفرّش كويس؟", "التفريش الكويس بيبطّأ تكوين الجير لكن مش بيشيله بعد ما يتحجر. الكشف الدوري بيقولك محتاج تنظيف ولا لأ.")],
   "read_next": [("scaling-and-polishing.html", "تنظيف الجير وتلميع الأسنان"), ("does-scaling-damage-enamel.html", "تنظيف الجير بيضر المينا؟"), ("bleeding-gums.html", "ليه لثتي بتنزل دم وأنا بفرّش؟")],
   "sources": [NHS_GUM, ADA_CLEAN], "img": "clinic-treatment"}},

 "tooth-sensitivity": {"parent": "cosmetic-fillings",
  "en": {"title": "What Causes Tooth Sensitivity?",
   "seo_title": "What Causes Tooth Sensitivity? Causes and Treatment | Enhanced",
   "desc": "Sharp pain with cold or sweet? The common causes of sensitive teeth, what helps at home, when it signals a problem, and how we treat it in 6th of October.",
   "parent_name": "Tooth-Coloured Fillings", "more": "More about tooth-coloured fillings",
   "lead": "In short: sensitivity is a short, sharp pain with cold, hot, sweet or sour things, or when brushing. It usually happens when the inner layer of the tooth (dentine) is exposed by gum recession, worn enamel, decay or a cracked filling. A sensitive toothpaste helps many people, but pain that lingers or keeps you awake needs a check.",
   "body": """<h2>Common causes</h2><ul><li><strong>Gum recession:</strong> the root surface is exposed, often from brushing too hard or gum disease.</li><li><strong>Worn enamel:</strong> from acidic drinks, reflux, or grinding your teeth.</li><li><strong>Decay or a broken filling:</strong> opens a path to the nerve.</li><li><strong>A cracked tooth:</strong> often hurts when you bite or release.</li><li><strong>After whitening or a new filling:</strong> usually temporary.</li></ul>
<h2>What you can try at home</h2><ul><li>Use a toothpaste for sensitive teeth twice a day, and give it a few weeks.</li><li>Use a soft brush and gentle strokes.</li><li>Cut down on fizzy drinks, citrus and vinegar, and don't brush straight after acidic food.</li><li>If you grind your teeth at night, ask about a night guard.</li></ul>
<h2>When it's more than sensitivity</h2><ul><li>Pain that lingers for more than a few seconds after the cold or hot is gone.</li><li>Throbbing pain, or pain that wakes you at night.</li><li>Pain when biting on one tooth.</li><li>Swelling of the gum or face.</li></ul>
<h2>How we treat it</h2><ul><li>Examination and X-ray to find the cause.</li><li>Fluoride varnish or desensitising agents on exposed areas.</li><li>Tooth-coloured fillings to cover exposed roots or replace broken fillings.</li><li>Gum treatment if gum disease is the cause, or root canal treatment if the nerve is inflamed.</li></ul>""",
   "faqs": [("Is tooth sensitivity serious?", "Often not, but it can be an early sign of decay, a crack or gum recession. If it lasts more than a couple of weeks, have it checked."),
            ("How long does sensitive toothpaste take to work?", "Many people notice a difference within 2 to 4 weeks of using it twice a day. Spit, don't rinse, so it stays on the teeth."),
            ("Why are my teeth sensitive after whitening?", "Whitening can make teeth sensitive for a few days. It usually settles on its own. See our guide on sensitivity after whitening."),
            ("Can sensitivity go away on its own?", "Mild sensitivity can improve with a sensitive toothpaste and gentler brushing. Sensitivity from decay or a crack needs treatment.")],
   "read_next": [("cosmetic-fillings.html", "Tooth-Coloured Fillings"), ("sensitivity-after-teeth-whitening.html", "Sensitivity after teeth whitening"), ("gum-treatment.html", "Gum Treatment")],
   "sources": [NHS_SENS, ADA_SENS], "img": "clinic-treatment"},
  "ar": {"title": "ليه سناني حساسة؟ أسباب حساسية الأسنان",
   "seo_title": "حساسية الأسنان: الأسباب والعلاج | إنهانسد لطب الأسنان",
   "desc": "سنانك بتوجعك مع الساقع أو الحلو؟ أسباب حساسية الأسنان، تعمل إيه في البيت، إمتى تبقى علامة لمشكلة، وإزاي بنعالجها في عيادة إنهانسد بـ 6 أكتوبر.",
   "parent_name": "الحشو التجميلي", "more": "اعرف أكتر عن الحشو التجميلي",
   "lead": "باختصار: الحساسية وجع قصير وحاد مع الساقع أو السخن أو الحلو أو الحامض، أو وقت التفريش. غالباً بتحصل لما الطبقة الداخلية للسن (العاج) تتكشف بسبب انحسار اللثة أو تآكل المينا أو تسوس أو حشو مكسور. معجون الحساسية بيساعد ناس كتير، لكن الوجع اللي بيطوّل أو بيصحيك من النوم محتاج كشف.",
   "body": """<h2>الأسباب الشائعة</h2><ul><li><strong>انحسار اللثة:</strong> سطح الجذر بيتكشف، غالباً من التفريش بعنف أو التهاب اللثة.</li><li><strong>تآكل المينا:</strong> من المشروبات الحمضية، أو الارتجاع، أو الجز على السنان.</li><li><strong>تسوس أو حشو مكسور:</strong> بيفتح طريق للعصب.</li><li><strong>سن مشروخ:</strong> غالباً بيوجع لما تعض أو تسيب.</li><li><strong>بعد التبييض أو حشو جديد:</strong> غالباً مؤقت.</li></ul>
<h2>تجرّب إيه في البيت</h2><ul><li>استخدم معجون للأسنان الحساسة مرتين في اليوم، وإديله كام أسبوع.</li><li>فرشة ناعمة وحركة هادية.</li><li>قلّل المياه الغازية والموالح والخل، ومتفرّشش على طول بعد أكل حمضي.</li><li>لو بتجز على سنانك بالليل، اسأل عن الواقي الليلي.</li></ul>
<h2>إمتى تبقى أكتر من حساسية</h2><ul><li>وجع بيفضل أكتر من كام ثانية بعد ما الساقع أو السخن يروح.</li><li>وجع نابض، أو وجع بيصحيك بالليل.</li><li>وجع لما تعض على سنة معينة.</li><li>ورم في اللثة أو الوش.</li></ul>
<h2>بنعالجها إزاي</h2><ul><li>كشف وأشعة نعرف بيهم السبب.</li><li>ورنيش فلورايد أو مواد مضادة للحساسية على الأماكن المكشوفة.</li><li>حشو تجميلي يغطي الجذور المكشوفة أو يبدّل الحشو المكسور.</li><li>علاج لثة لو السبب التهاب اللثة، أو حشو عصب لو العصب ملتهب.</li></ul>""",
   "faqs": [("حساسية الأسنان خطيرة؟", "غالباً لأ، لكنها ممكن تكون علامة بدرية لتسوس أو شرخ أو انحسار لثة. لو استمرت أكتر من أسبوعين، اكشف."),
            ("معجون الحساسية بيشتغل بعد قد إيه؟", "ناس كتير بتحس بفرق خلال 2 لـ 4 أسابيع من استخدامه مرتين في اليوم. اتفّ ومتمضمضش، عشان يفضل على السنان."),
            ("ليه سناني حساسة بعد التبييض؟", "التبييض ممكن يعمل حساسية لكام يوم، وغالباً بتروح لوحدها. شوف مقالنا عن الحساسية بعد التبييض."),
            ("الحساسية ممكن تروح لوحدها؟", "الحساسية البسيطة ممكن تتحسن بمعجون الحساسية والتفريش الهادي. الحساسية من تسوس أو شرخ محتاجة علاج.")],
   "read_next": [("cosmetic-fillings.html", "الحشو التجميلي"), ("sensitivity-after-teeth-whitening.html", "حساسية بعد تبييض الأسنان"), ("gum-treatment.html", "علاج اللثة")],
   "sources": [NHS_SENS, ADA_SENS], "img": "clinic-treatment"}},
}

LINKS = [("root-canal-treatment", "does-root-canal-hurt"), ("tooth-nerve-inflammation", "does-root-canal-hurt"),
         ("dental-implants", "how-long-do-implants-last"), ("do-dental-implants-hurt", "how-long-do-implants-last"),
         ("dental-implant-cost", "korean-vs-swiss-implants"), ("dental-implants", "korean-vs-swiss-implants"),
         ("scaling-and-polishing", "how-often-scaling"), ("gum-treatment", "how-often-scaling"),
         ("cosmetic-fillings", "tooth-sensitivity"), ("sensitivity-after-teeth-whitening", "tooth-sensitivity")]

L.run(sys.argv[1] if len(sys.argv) > 1 else "public", ARTICLES, LINKS)

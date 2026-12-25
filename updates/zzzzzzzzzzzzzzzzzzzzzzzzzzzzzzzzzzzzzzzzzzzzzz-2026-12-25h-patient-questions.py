"""DRAFT, waiting for the owner, a dentist, to read it. Patient questions the site did not answer yet, added to the question list of the page
that already covers the treatment, in both languages. No new pages. Sources of the questions: Google searches that showed the site in
Nov-Dec 2026, and questions patients post on Arabic medical question sites. General information only: no doses, no named prescription drugs.
Set DAY and DATE to the real publishing date. Idempotent; stops the build on a missing anchor."""
import sys, re, json, html, pathlib

root = pathlib.Path(sys.argv[1])
DAY, DATE = "2026-12-25", {"": "25 ديسمبر 2026", "en/": "25 December 2026"}
# page: [(Arabic question, Arabic answer, English question, English answer)]
Q = {
 "general-dentistry": [
  ("ينفع أعالج سناني وأنا حامل؟", "أيوه، علاج السنان والبنج الموضعي ممكنين في الحمل، والأشعة بتتعمل لو ضرورية ومع حماية. الحاجات اللي ممكن تستنى يفضّل تتعمل في الشهور التلاتة اللي في النص أو بعد الولادة. الألم أو الورم أو الالتهاب مينفعش يستنوا. قولي للدكتور إنك حامل، ومتاخديش أي دوا من غير ما تسألي طبيب الحمل.",
   "Can I have dental treatment while pregnant?", "Yes. Dental treatment and local anaesthetic are possible in pregnancy, and X-rays are taken when needed, with protection. Anything that can wait is best done in the second trimester or after the birth. Pain, swelling or infection should not wait. Tell the dentist you are pregnant, and check with your pregnancy doctor before taking any medicine."),
  ("عندي سكر. ينفع أخلع أو أزرع؟", "غالبًا أيوه لو السكر مظبوط. السكر العالي بيبطّأ الالتئام وبيزود احتمال العدوى ومشاكل اللثة. قول للدكتور آخر تحليل تراكمي ليك وأدويتك، كُل وخد علاجك زي ما طبيبك قالك، ولو السكر مش مظبوط الأحسن يتظبط الأول في الحالات اللي تقدر تستنى.",
   "I have diabetes. Can I have an extraction or an implant?", "Often yes, if your diabetes is well controlled. High blood sugar slows healing and raises the risk of infection and gum problems. Tell the dentist your latest HbA1c result and your medicines, and eat and take your treatment as your doctor advised. If your sugar isn't controlled, it is better to control it first when the treatment can wait."),
  ("باخد دوا سيولة. أوقفه قبل الخلع؟", "متوقفوش من نفسك. وقف دوا السيولة ممكن يكون أخطر من النزيف. قول للدكتور اسم الدوا وليه بتاخده، وهو بيرتّب مع طبيبك لو محتاج.",
   "I take blood thinners. Should I stop them before an extraction?", "Don't stop them on your own. Stopping can be more dangerous than the bleeding. Tell the dentist the name of the medicine and why you take it, and they will arrange things with your doctor if needed."),
  ("عندي ضغط أو قلب. بنج الأسنان آمن ليا؟", "في أغلب الحالات فيه بنج موضعي مناسب، بس لازم الدكتور يعرف الأول. قول له على حالتك وأدويتك وأي عملية أو أزمة حصلت قريب. لو ضغطك عالي جدًا يوم الزيارة، ممكن العلاج غير العاجل يتأجل.",
   "I have high blood pressure or a heart condition. Is dental anaesthetic safe for me?", "In most cases there is a suitable local anaesthetic, but the dentist has to know first. Tell them about your condition, your medicines and any recent operation or heart attack. If your blood pressure is very high on the day, treatment that isn't urgent may be postponed."),
  ("البنج بيروح بعد قد إيه؟", "غالبًا بعد كام ساعة، وبيطوّل أكتر في الفك اللي تحت. لحد ما الإحساس يرجع، متاكلش ومتشربش حاجة سخنة علشان متعضّش شفتك أو تتلسع. لو التنميل كمّل لليوم اللي بعده، كلّم الدكتور.",
   "How long does the numbness last?", "Usually a few hours, and longer in the lower jaw. Until the feeling returns, don't eat or have hot drinks, so you don't bite your lip or burn yourself. If the numbness is still there the next day, call the dentist."),
  ("هل تكلفة العلاج بتختلف من حالة لحالة؟", "أيوه، على حسب عدد السنان وحالتها والخامة. في إنهانسد الكشف مع الأشعة بـ 500 جنيه، وبعده بتاخد خطة وسعر مكتوبين قبل ما نبدأ.",
   "Does the cost of dental treatment depend on the case?", "Yes. It depends on how many teeth need work, their condition and the material. At Enhanced, the check-up with X-ray is EGP 500, and then you get a written plan and price before we start.")],
 "root-canal-treatment": [
  ("إيه الفرق بين سحب العصب وقتل العصب وحشو العصب؟", "حشو العصب هو العلاج الكامل: بنشيل العصب، ننضّف القنوات ونقفلها. ناس كتير بتسميه «سحب عصب». و«قتل العصب» اسم قديم لخطوة مؤقتة كانت بتتعمل لتهدية العصب، ومش علاج كامل لوحدها.",
   "What is the difference between removing, killing and filling the nerve?", "A root canal is the full treatment: the nerve is removed, then the canals are cleaned and sealed. Many people call it \"pulling the nerve\". \"Killing the nerve\" is an old name for a temporary step used to calm it, and isn't a complete treatment by itself."),
  ("إزاي أعرف إن الضرس محتاج حشو عصب؟", "العلامات الأقرب: وجع بيطوّل بعد الساقع أو السخن، أو بييجي لوحده، أو بيصحّيك بالليل، أو ورم أو حباية في اللثة. ساعات بيكون العصب ميت ومفيش وجع خالص. الكشف والأشعة هما اللي بيحسموا.",
   "How do I know if a tooth needs a root canal?", "The usual signs are pain that lingers after cold or heat, comes on its own or wakes you at night, or a swelling or pimple on the gum. Sometimes the nerve has died and there is no pain at all. The examination and X-ray settle it."),
  ("السنة المعمول لها عصب بتعيش قد إيه؟", "ممكن تعيش سنين طويلة لو اتقفلت كويس من فوق ونضافتها كويسة. ضروس كتير بتحتاج طربوش يحميها من الكسر، والمتابعة بالأشعة بتطمّن على الجذر.",
   "How long does a root-treated tooth last?", "It can last for many years if it is sealed well on top and kept clean. Many back teeth need a crown to protect them from breaking, and follow-up X-rays check the root.")],
 "does-root-canal-hurt": [
  ("طبيعي أحس بوجع بين جلسات العصب؟", "وجع خفيف أو ضغط مع العض كام يوم ده شائع. لو الوجع بيزيد بدل ما يقل، أو ظهر ورم أو حرارة، كلّمنا ومتستناش ميعاد الجلسة الجاية.",
   "Is it normal to have pain between root canal visits?", "Mild pain or pressure when biting for a few days is common. If the pain gets worse instead of better, or you notice swelling or a fever, contact us and don't wait for the next visit."),
  ("أقدر آكل بعد حشو العصب إمتى؟", "بعد ما البنج يروح. ابعد عن المضغ على السنة دي لحد الحشو النهائي أو الطربوش، لأنها ممكن تتكسر.",
   "When can I eat after a root canal?", "Once the numbness has gone. Avoid chewing on that tooth until the final filling or crown, because it can break."),
  ("الحشو المؤقت وقع. أعمل إيه؟", "كلّمنا نحجزلك أقرب ميعاد، لأن البكتيريا ممكن تدخل السنة تاني. لحد الميعاد، متمضغش عليها ونضّفها براحة. لو الحشو اتآكل منه جزء صغير بس، برضه اسألنا.",
   "My temporary filling fell out. What should I do?", "Contact us for the next available time, because bacteria can get back into the tooth. Until then, don't chew on it and clean it gently. If only a small part has worn away, ask us anyway.")],
 "after-wisdom-tooth-removal": [
  ("أقدر أدخن إمتى بعد خلع الضرس؟", "كل ما تستنى أكتر كان أحسن. التدخين بيبطّأ الالتئام وبيزود احتمال إن الجلطة تقع ويحصل ألم قوي. استنى على الأقل كام يوم، ويفضّل لحد ما الجرح يلتئم.",
   "When can I smoke after an extraction?", "The longer you wait, the better. Smoking slows healing and makes it more likely that the clot is lost, which causes strong pain. Wait at least a few days, and ideally until the wound has healed."),
  ("أقوى مسكن بعد خلع ضرس العقل إيه؟", "مش محتاج الأقوى، محتاج المناسب ليك. مسكنات عادية من غير روشتة بتكفي ناس كتير، بالجرعة المكتوبة في النشرة. اسأل الدكتور أو الصيدلي لو عندك مشكلة في المعدة أو الكلى أو ربو أو حمل أو سيولة. والوجع اللي بيزيد بعد تالت يوم محتاج كشف مش مسكن أقوى.",
   "What is the strongest painkiller after wisdom tooth removal?", "You need the right one for you, not the strongest. Everyday painkillers at the dose on the leaflet are enough for many people. Ask the dentist or pharmacist first if you have stomach or kidney problems, asthma, take blood thinners or are pregnant. Pain that gets worse after day three needs a check, not a stronger painkiller."),
  ("إيه اللي طبيعي بعد 72 ساعة من الخلع؟", "الورم غالبًا بيكون وصل لأقصاه وبدأ يقل، والوجع بيخف يوم عن يوم. ممكن تلاقي لون أبيض أو أصفر فاتح في مكان الخلع، وده غالبًا نسيج بيلتئم. لو الوجع زاد أو فيه ريحة وحشة أو حرارة، كلّمنا.",
   "What is normal 72 hours after an extraction?", "Swelling has usually peaked and started to go down, and pain eases day by day. You may see a white or pale yellow layer in the socket, which is usually healing tissue. If pain gets worse, or there is a bad smell or fever, contact us."),
  ("أرجع الشغل والرياضة إمتى؟", "ناس كتير بترجع شغلها تاني يوم. لو الخلع كان جراحي، ممكن تحتاج من يوم لتلات أيام. الرياضة العنيفة الأحسن تستنى كام يوم علشان النزيف، واسأل الدكتور على حسب حالتك.",
   "When can I go back to work and exercise?", "Many people go back to work the next day. After a surgical extraction you may need one to three days. Heavy exercise is best left for a few days because of bleeding; ask the dentist about your case.")],
 "extractions-wisdom-teeth": [
  ("مكان الخلع بيلم في قد إيه؟", "اللثة بتبدأ تقفل في أسبوع أو اتنين، والعضم تحتها بياخد شهور. لو ناوي تعوّض السنة، اسأل عن الميعاد المناسب من بدري.",
   "How long does the socket take to heal?", "The gum starts to close in a week or two, while the bone underneath takes months. If you plan to replace the tooth, ask early about the right time."),
  ("لازم أعوّض الضرس اللي اتخلع؟", "ضرس العقل لأ. أي ضرس تاني غالبًا يستاهل نفكر في تعويضه، لأن السنان اللي جنبه ممكن تميل واللي قصاده يطوّل. الاختيارات زرعة أو كوبري أو طقم جزئي.",
   "Do I have to replace an extracted tooth?", "A wisdom tooth, no. For most other teeth it is worth considering, because the neighbours can tilt and the opposite tooth can over-erupt. The options are an implant, a bridge or a partial denture.")],
 "kids-dentistry": [
  ("أسنان الأطفال بتطلع وبتقع إمتى؟", "أول سنة لبنية غالبًا بتظهر حوالي 6 شهور، وأغلبهم بيكونوا طلعوا على سن 3 سنين، وعددهم 20. بيبدأوا يقعوا من حوالي 6 سنين، وبيخلصوا غالبًا على 12 سنة. فرق كام شهر بين الأطفال عادي.",
   "When do baby teeth come in and fall out?", "The first baby tooth usually appears at around 6 months, and most of the 20 are in by age 3. They start to fall out from around age 6 and are usually all gone by about 12. A difference of some months between children is normal."),
  ("أيهما أفضل للطفل: خلع الضرس ولا علاج العصب؟", "لو الضرس ينفع يتعالج ولسه بدري على ميعاد وقوعه، الحفاظ عليه غالبًا أحسن لأنه بيحجز مكان الضرس الدايم. الخلع بيكون الاختيار لو الضرس متكسر جدًا أو الالتهاب كبير أو قرب يقع. الكشف بيحدد.",
   "Is it better to remove a child's tooth or treat the nerve?", "If the tooth can be treated and isn't due to fall out soon, keeping it is usually better, because it holds the space for the permanent tooth. Removal is chosen when the tooth is badly broken, the infection is large or it is about to fall out. The check-up decides."),
  ("مص الإصبع بيأثر على السنان؟", "ممكن يحرّك السنان لو كمّل فترة طويلة، خصوصًا مع طلوع السنان الدايمة. أطفال كتير بيبطلوا لوحدهم. لو طفلك مكمّل بعد سن 4، اسأل عليه في الكشف.",
   "Does thumb sucking affect teeth?", "It can move teeth if it goes on for a long time, especially once permanent teeth are coming. Many children stop by themselves. If your child still does it after age 4, ask about it at the check-up."),
  ("طفلي بيجز على سنانه وهو نايم. ده خطر؟", "شائع عند الأطفال وكتير منهم بيبطلوه مع السن. اعرضه علينا لو سنانه بتتآكل، أو بيصحى بصداع أو وجع في الفك.",
   "My child grinds their teeth at night. Is it dangerous?", "It is common in children, and many grow out of it. Bring them in if the teeth are wearing down, or they wake with a headache or jaw pain."),],
 "orthodontics": [
  ("التقويم بيوجع؟", "التركيب نفسه غالبًا مش بيوجع. بتحس بضغط ووجع خفيف كام يوم بعد التركيب وبعد كل شد، والأكل الطري بيساعد. لو سلك بيجرح، حط شمع التقويم عليه وكلّمنا.",
   "Do braces hurt?", "Fitting them usually doesn't. You feel pressure and mild soreness for a few days after fitting and after each adjustment, and soft food helps. If a wire is rubbing, cover it with orthodontic wax and contact us."),
  ("التقويم بياخد قد إيه؟", "من كام شهر لحد حوالي سنتين، على حسب الحالة والالتزام بالمواعيد. الأخصائي بيقولك مدة تقريبية بعد الكشف والأشعة، وبعدها بتلبس مثبّت.",
   "How long do braces take?", "From several months to about two years, depending on the case and on keeping your visits. The orthodontist gives you an estimate after the examination and X-rays, and you wear a retainer afterwards."),
  ("آكل إيه مع التقويم؟", "الأكل العادي بس بقطع صغيرة. ابعد عن الحاجات الناشفة واللزجة زي المكسرات والتلج واللبان والكراميل، لأنها بتكسر الحاصرات. وفرّش بعد كل أكلة.",
   "What can I eat with braces?", "Normal food, cut into small pieces. Avoid hard and sticky things such as nuts, ice, chewing gum and toffee, because they break the brackets. Brush after each meal."),
  ("لازم أخلع سنان علشان التقويم؟", "مش دايمًا. الأخصائي بيقرر على حسب المكان المتاح وشكل الفك والعضّة، وبيشرحلك السبب قبل ما تبدأ.",
   "Do I need teeth removed for braces?", "Not always. The orthodontist decides from the space available, your jaw and your bite, and explains why before you start.")],
 "clear-aligners": [
  ("ضاع مني قالب التقويم الشفاف. أعمل إيه؟", "كلّمنا في نفس اليوم. لحد ما نرد عليك، البس القالب اللي قبله علشان السنان مترجعش، ومتنقلش على اللي بعده من نفسك.",
   "I lost an aligner. What should I do?", "Contact us the same day. Until you hear from us, wear the previous aligner so the teeth don't move back, and don't skip to the next one on your own.")],
 "gum-treatment": [
  ("اللثة اللي نزلت بترجع؟", "مبترجعش تطلع لوحدها. علاج السبب بيوقف النزول، وفي حالات معينة ممكن جراحة لثة تغطي الجزء المكشوف. الكشف بيحدد السبب الأول.",
   "Do receding gums grow back?", "They don't grow back by themselves. Treating the cause can stop it getting worse, and in some cases gum surgery can cover the exposed part. An examination finds the cause first."),
  ("سنتي بتتهز. ينفع تثبت تاني؟", "على حسب السبب وقد إيه العضم سليم. لو الهزة من التهاب لثة، العلاج ممكن يقللها. لو من خبطة، تعالى بسرعة. متهزّهاش بإيدك ومتمضغش عليها لحد الكشف.",
   "My tooth is loose. Can it become firm again?", "It depends on the cause and how much bone is left. If gum disease is the reason, treatment may reduce it. If it was a knock, come quickly. Don't wiggle it or chew on it until it has been checked.")],
 "scaling-and-polishing": [
  ("بفرّش كل يوم وريحة بقي لسه وحشة. ليه؟", "غالبًا فيه جير أو التهاب لثة أو تسوس الفرشاة مش بتوصله، أو اللسان وبين السنان محتاجين تنضيف. ابدأ بكشف وتنضيف. لو السنان واللثة سليمة، ممكن نوجهك لطبيب باطنة أو أنف وأذن.",
   "I brush every day but still have bad breath. Why?", "Often there is tartar, gum disease or decay that brushing can't reach, or the tongue and the spaces between the teeth need cleaning. Start with a check-up and cleaning. If teeth and gums are healthy, we may refer you to a doctor."),
  ("آكل وأشرب إمتى بعد تنظيف الجير؟", "تقدر تاكل على طول لو مفيش بنج. لو سنانك حساسة، ابعد عن الساقع والسخن قوي كام يوم.",
   "When can I eat and drink after scaling?", "Straight away if there was no anaesthetic. If your teeth feel sensitive, avoid very cold and very hot things for a few days.")],
 "cosmetic-fillings": [
  ("طبيعي السنة توجعني بعد الحشو؟", "حساسية خفيفة مع الساقع أو العض كام يوم شائعة. لو حاسس إن الحشو عالي، أو الوجع كمّل أكتر من أسبوعين، أو بيصحّيك بالليل، ارجع للدكتور.",
   "Is it normal for a tooth to hurt after a filling?", "Mild sensitivity to cold or biting for a few days is common. If the filling feels high, the pain lasts more than two weeks or it wakes you at night, go back to the dentist."),
  ("إزاي أعرف إن الحشو اتكسر؟", "ممكن تحس بحرف حاد بلسانك، أو الأكل بيتحشر في مكان جديد، أو وجع مع العض أو الساقع. وممكن متحسش بحاجة، علشان كده الكشف الدوري مهم.",
   "What does a broken filling feel like?", "You may feel a sharp edge with your tongue, food catching in a new place, or pain when biting or with cold. Sometimes you feel nothing, which is why regular check-ups matter.")],
 "dental-crowns": [
  ("الطربوش وقع. أعمل إيه؟", "احتفظ بيه ونضّفه وهاته معاك، غالبًا بنقدر نشوف ينفع يتركب تاني ولا لأ. متلزقوش بأي لزق من البيت، ومتمضغش على السنة، وكلّمنا قريب لأنها مكشوفة.",
   "My crown fell off. What should I do?", "Keep it, clean it and bring it with you, so we can see whether it can be refitted. Don't use household glue, don't chew on the tooth, and contact us soon because the tooth is exposed."),
  ("السنة اللي تحت الطربوش ممكن تسوس؟", "أيوه، التسوس بيبدأ من الحرف عند اللثة. نضّف حوالين الطربوش كويس بالفرشاة والخيط، وتابع مع الدكتور.",
   "Can a tooth decay under a crown?", "Yes, decay can start at the edge near the gum. Clean well around the crown with a brush and floss, and keep your check-ups.")],
 "dental-implants": [
  ("مين ميناسبوش زراعة الأسنان؟", "ممكن نأجل أو نختار حل تاني لو السكر مش مظبوط، أو فيه التهاب لثة نشط، أو العضم قليل ومينفعش يتعوض، أو لسه الفك بيكبر عند المراهقين. بعض أدوية هشاشة العضم والأورام محتاجة تقييم خاص. قول للدكتور كل أدويتك.",
   "Who may not be suitable for a dental implant?", "We may wait or choose another option if diabetes isn't controlled, gum disease is active, there is too little bone that can't be rebuilt, or a teenager's jaw is still growing. Some osteoporosis and cancer medicines need special assessment. Tell the dentist about all your medicines."),
  ("هل الجسم ممكن يرفض الزرعة؟", "الرفض بمعنى الحساسية نادر. اللي بيحصل أحيانًا إن العضم ميلتئمش حوالين الزرعة أو يحصل التهاب، والتدخين والسكر غير المظبوط بيزودوا الاحتمال. لو الزرعة اتهزت أو وجعتك، كلّمنا بسرعة.",
   "Can the body reject an implant?", "True allergic rejection is rare. What sometimes happens is that the bone doesn't heal around the implant or it becomes infected, and smoking and uncontrolled diabetes raise that risk. If an implant feels loose or hurts, contact us quickly."),
  ("هل يمكن خلع السن المزروع؟", "أيوه، لو الزرعة فشلت أو التهبت بشكل كبير ممكن الدكتور يشيلها. وبعد ما المكان يلتئم، ممكن في حالات نحط زرعة جديدة، وساعات بعد ترقيع عضم.",
   "Can a dental implant be removed?", "Yes. If an implant fails or is badly infected, the dentist can take it out. Once the area heals, a new implant is possible in some cases, sometimes after a bone graft.")],
 "korean-vs-swiss-implants": [
  ("إيه الفرق بين الزرعة الكورية والألمانية والأمريكية؟", "الفرق في الشركة والتصميم وعدد سنين الأبحاث والسعر، مش في البلد لوحدها. كل بلد فيها شركات قوية وشركات أقل. في إنهانسد بنستخدم أربع أنظمة: DUAL المصرية، وNeobiotech الكورية، وROOTT وStraumann السويسريتين، ومش بنستخدم زرعات ألمانية أو أمريكية حاليًا. اسأل دايمًا عن اسم الشركة.",
   "What is the difference between Korean, German and American implants?", "The difference lies in the company, the design, the years of research and the price, not the country alone. Every country has stronger and weaker makers. At Enhanced we use four systems: DUAL (Egyptian), Neobiotech (Korean), and ROOTT and Straumann (Swiss), so no German or American system at the moment. Always ask for the company name.")],
 "dentures": [
  ("طقم الأسنان بيتحرك. أعمل إيه؟", "الفك بيتغير مع الوقت والطقم بيوسع. احجز كشف علشان نشوف يتظبط أو يتبطّن أو يتعمل غيره. اللزق ممكن يساعد مؤقتًا، لكن متبردوش أو تصلحوش في البيت.",
   "My denture is loose. What should I do?", "The jaw changes over time, so a denture can become loose. Book a check-up to see whether it can be adjusted, relined or needs replacing. Adhesive can help for a while, but don't file or repair it at home."),
  ("أنضّف طقم الأسنان إزاي؟", "شيله وفرّشه كل يوم بفرشاة ناعمة ومنظف أطقم أو صابون خفيف، مش معجون أسنان لأنه بيخدشه. متستخدمش مية سخنة قوي، وسيبه في مية وهو بره بقك.",
   "How do I clean a denture?", "Take it out and brush it every day with a soft brush and denture cleaner or mild soap, not toothpaste, which can scratch it. Don't use very hot water, and keep it in water when it is out of your mouth.")],
 "veneers": [
  ("الفينير وقع أو اتكسر. أعمل إيه؟", "احتفظ بالقطعة وهاتها معاك، وكلّمنا قريب. متلزقهاش في البيت. ساعات القشرة بتتركب تاني، وساعات بتحتاج واحدة جديدة.",
   "My veneer came off or broke. What should I do?", "Keep the piece, bring it with you and contact us soon. Don't glue it at home. Sometimes the veneer can be refitted, and sometimes it needs a new one."),
  ("السنة ممكن تسوس تحت الفينير؟", "أيوه، ممكن التسوس يبدأ من حرف القشرة لو التنضيف مش كويس. فرّش مرتين واستخدم الخيط وتابع كشفك.",
   "Can a tooth decay under a veneer?", "Yes, decay can start at the edge of the veneer if cleaning isn't thorough. Brush twice a day, floss, and keep your check-ups.")],
 "tooth-nerve-inflammation": [
  ("إيه اللي يحصل لو سبت التهاب العصب من غير علاج؟", "العصب ممكن يموت، والوجع يهدى كام يوم، لكن العدوى بتكمّل وممكن تعمل خراج أو تأثر على العضم. ورم بيزيد أو صعوبة في البلع أو التنفس محتاجين طوارئ المستشفى فورًا.",
   "What happens if an inflamed nerve is left untreated?", "The nerve can die and the pain may ease for a while, but the infection carries on and can cause an abscess or affect the bone. Growing swelling, or trouble swallowing or breathing, needs a hospital emergency department straight away.")],
}


def must(ok, msg):
    if not ok: raise SystemExit("patient-questions: " + msg)


n = 0
for page, items in Q.items():
    for pre, k in (("", 0), ("en/", 2)):
        path = f"{pre}{page}.html"; p = root / path; s = p.read_text(encoding="utf-8")
        new = [(i[k], i[k + 1]) for i in items if f"<summary>{html.escape(i[k], quote=False)}</summary>" not in s]
        n += len(new)
        if not new: continue
        m = re.search(r'<script type="application/ld\+json">((?:(?!</script>).)*"FAQPage".*?)</script>', s, re.S); must(m, f"{path}: question data not found")
        d = json.loads(m[1]); d["mainEntity"] += [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in new]
        s = s.replace(m[1], json.dumps(d, ensure_ascii=False))
        i = s.index('<div class="faq">'); j = s.index("</div>", i)
        s = s[:j] + "".join(f"<details><summary>{html.escape(q, quote=False)}</summary><p>{html.escape(t, quote=False)}</p></details>" for q, t in new) + s[j:]
        s, c = re.subn(r'<time datetime="[^"]*">([^<]*?)\d+ \S+ 20\d\d</time>', lambda x: f'<time datetime="{DAY}">{x[1]}{DATE[pre]}</time>', s, count=1); must(c, f"{path}: date not found")
        s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{DAY}"', s)
        p.write_text(s, encoding="utf-8")
print(f"patient-questions: {sum(map(len, Q.values()))} questions on {len(Q)} pages, both languages ({n} added)")

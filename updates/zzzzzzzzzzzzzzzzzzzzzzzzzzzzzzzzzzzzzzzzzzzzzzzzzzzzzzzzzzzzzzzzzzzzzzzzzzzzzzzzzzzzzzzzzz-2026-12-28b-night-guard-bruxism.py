"""Dr. Ahmed, 28 Dec 2026: own the night guard / teeth grinding (bruxism) searches in 6th of October.
New page pair (AR+EN): night-guard-bruxism-6-october. Facts he confirmed on 28 Dec: the clinic makes both soft and hard
custom night guards, and occlusal splints made by Dr. Mahmoud Atef (maxillofacial surgeon). He asked for no other splint names.
No price, lab time or TMJ treatment is confirmed, so none is claimed. Idempotent; stops the build on a missing anchor."""
import sys, re, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from guide_page_lib import Release, TEL, a

r = Release(sys.argv[1], "night-guard", "2026-12-28")
SLUG = "night-guard-bruxism-6-october"
DATE = {"": "28 ديسمبر 2026", "en/": "28 December 2026"}
NHS = ("https://www.nhs.uk/conditions/teeth-grinding/", "NHS – Teeth grinding (bruxism)")
JADA = ("https://scholars.uky.edu/en/publications/the-effects-of-hard-and-soft-occlusal-splints-on-nocturnal-bruxis/",
        "Okeson, JADA 1987 – The effects of hard and soft occlusal splints on nocturnal bruxism")
WHERE = {"": ("العنوان", "ويست جيت بيزنس هب، الدور الثاني، عيادة 317، الحي الأول، 6 أكتوبر"), "en/": ("Where", "Westgate Business Hub, 2nd floor, Clinic 317, 1st District, 6th of October")}
BOOK = {"": ("الحجز", f"واتساب أو اتصال على {TEL}، من السبت للخميس من 2 لـ 10 مساءً"), "en/": ("Book", f"WhatsApp or call {TEL}, open Sat–Thu 2–10 PM")}
RELATED = ["general-dentistry", "veneers", "dental-crowns", "tooth-sensitivity", "full-mouth-rehabilitation", "hollywood-smile", "replace-old-crown", "dental-terms"]

AR = dict(
 title="واقي الأسنان الليلي وعلاج الجز على الأسنان في 6 أكتوبر | إنهانسد",
 h1="واقي الأسنان الليلي والجز على الأسنان",
 parent=("general-dentistry", "طب الأسنان العام"),
 who=("doctors", "مين بيعالجك: أطباء عيادة إنهانسد، والدكتور بيحدد نوع الواقي المناسب بعد الكشف"),
 desc="بتجز على سنانك وإنت نايم؟ واقي ليلي متفصّل على مقاس سنانك، صلب أو طري، وجبيرة إطباقية مع د. محمود عاطف، في عيادة إنهانسد في 6 أكتوبر: الأعراض، الفرق بين الأنواع، والخطوات.",
 lead="الجز على الأسنان (الصرير أو Bruxism) بيحصل غالبًا وإنت نايم، ومن غير ما تحس. مع الوقت بيبري السنان، وممكن يكسر حشو أو فينير، ويعمل وجع في الفك أو صداع الصبح. في عيادة إنهانسد في 6 أكتوبر بنعمل واقي ليلي متفصّل على مقاس سنانك، صلب أو طري، بعد كشف يحدد المناسب ليك، ولو حالتك محتاجة جبيرة إطباقية بيعملها د. محمود عاطف، جراح الوجه والفكين. الواقي بيحمي السنان من قوة الجز، لكنه مش دايمًا بيوقف العادة نفسها.",
 glance=(("بنعمل", "واقي ليلي متفصّل، صلب أو طري، وجبيرة إطباقية مع د. محمود عاطف"), ("السعر", "بيتحدد بعد الكشف، والكشف مع الأشعة 500 جنيه"), WHERE[""], BOOK[""]),
 body="<h2 id=\"what\">يعني إيه جز على الأسنان؟</h2><p>إنك تضغط على سنانك أو تحكّها في بعض بقوة. ممكن يحصل وإنت صاحي، زي وقت التركيز أو التوتر، أو وإنت نايم، وده النوع اللي غالبًا محدش بياخد باله منه غير اللي نايم جنبك.</p>"
  "<p>السبب مش دايمًا واضح. من الأسباب المعروفة: التوتر والقلق، ومشاكل النوم زي الشخير وانقطاع النفس أثناء النوم، وبعض الأدوية، والتدخين، والكافيين والكحول بكميات كبيرة.</p>"
  "<h2 id=\"signs\">علامات إنك بتجز على سنانك</h2><ul><li>حد قالك إنه سامع صوت سنانك بالليل.</li><li>وجع أو تعب في الفك أو الوش لما تصحى، أو صداع الصبح.</li><li>سنان باينة قصيرة أو مسطحة أو فيها شروخ صغيرة.</li><li>" + a("tooth-sensitivity", "حساسية في السنان") + " من البارد والسخن.</li><li>حشو أو طربوش أو فينير بيتكسر أو يقع أكتر من مرة.</li><li>وجع حوالين الودن، أو طقطقة في الفك.</li></ul>"
  "<h2 id=\"damage\">لو سبته من غير حماية</h2><p>الجز المستمر بيبري المينا مع السنين، وده بيخلي السنان أقصر وأحسّ. وممكن يشرخ السنة أو يكسر " + a("dental-crowns", "الطرابيش") + " و" + a("veneers", "الفينير") + " والحشو، ويتعب عضلات الفك. علشان كده لو هتعمل فينير أو طرابيش أو " + a("full-mouth-rehabilitation", "إعادة تأهيل للفم") + "، الدكتور غالبًا هينصحك بواقي ليلي يحمي الشغل الجديد.</p>"
  "<h2 id=\"custom\">الواقي الليلي المتفصّل</h2><p>قطعة بتلبسها على سنان فك واحد وإنت نايم. بنعمله على مقاس سنانك بالظبط، فبيبقى ثابت ومريح أكتر من الواقي الجاهز اللي بيتباع في الصيدليات، ومش بيتحرك أو يضايقك وإنت نايم. بيستقبل قوة الجز بداله ما تروح على السنان.</p>"
  "<h2 id=\"hard-soft\">صلب ولا طري؟</h2>"
  "<div class=\"table-wrap\"><table class=\"price-table\"><thead><tr><th></th><th>الواقي الصلب</th><th>الواقي الطري</th></tr></thead><tbody>"
  "<tr><td>الخامة</td><td>أكريليك صلب</td><td>خامة مرنة</td></tr><tr><td>يناسب</td><td>الجز القوي، ولما يكون فيه طرابيش أو فينير محتاجين حماية</td><td>الجز الخفيف، أو كبداية للي مش متعود يلبس حاجة بالليل</td></tr>"
  "<tr><td>الإحساس</td><td>أنحف وأثبت</td><td>أطرى في الأول</td></tr><tr><td>العمر</td><td>غالبًا أطول</td><td>ممكن يتآكل أسرع مع الجز القوي</td></tr></tbody></table></div>"
  "<p>دراسة قديمة ومعروفة لقت إن الواقي الصلب قلّل نشاط عضلات الفك عند أغلب المشاركين، والطري زوّده عند بعضهم. علشان كده مش بنختار النوع من الإعلان، الدكتور بيحدده بعد ما يشوف سنانك وعضتك وطريقة الجز.</p>"
  "<h2 id=\"splints\">الجبيرة الإطباقية مع د. محمود عاطف</h2><p>الجبيرة الإطباقية (Occlusal splint) قطعة صلبة بتغطي سنان فك كامل وبتظبط تلامس السنان مع بعض، فبتوزّع قوة الجز على السنان كلها بدل ما تتركز على سنة واحدة. الواقي الصلب نوع منها، وبعض الحالات بتحتاج جبيرة مصممة على العضة بدقة أكتر.</p><p>في إنهانسد، الجبيرة بيعملها " + a("dr-mahmoud-atef", "د. محمود عاطف") + "، جراح الوجه والفكين (ماجستير زراعة الأسنان من جامعة MSA)، بعد كشف على السنان والفك والعضة. ولو فيه ألم أو " + a("dental-terms", "مشكلة في مفصل الفك") + " محتاجة تقييم مختلف، الدكتور هيقولك بصراحة ويوجّهك.</p>"
  "<h2 id=\"steps\">الخطوات عندنا</h2><ol><li>كشف على السنان والفك والعضة، وأشعة لو محتاجين، وبنسألك عن أعراضك ونومك.</li><li>نقولك إذا كان الواقي مناسب ليك، وصلب ولا طري، والسعر مكتوب قبل ما نبدأ.</li><li>ناخد مقاسات سنانك علشان الواقي يتعمل على مقاسك.</li><li>في زيارة التركيب بنجربه ونظبط العضة عليه لحد ما يبقى مريح.</li><li>بنعلمك تنضفه وتحفظه إزاي، وبنراجعه لو حسيت بأي مضايقة.</li></ol>"
  "<h2 id=\"who\">مين يستفيد منه؟</h2><ul><li>اللي بيجز على سنانه بالليل، وظاهر على سنانه تآكل أو شروخ.</li><li>اللي عنده فينير أو طرابيش أو زرعات وبيجز، علشان يحميها.</li><li>اللي بيصحى بوجع في الفك أو صداع، بعد ما الدكتور يتأكد إن السبب من الجز.</li></ul>"
  "<p>الواقي بيحمي السنان، لكن مش بيعالج سبب الجز. لو السبب توتر أو مشكلة نوم زي الشخير الشديد أو انقطاع النفس، الأفضل تكلم دكتور باطنة أو أمراض نوم كمان.</p>"
  "<h2 id=\"care\">العناية بالواقي</h2><ul><li>اشطفه بمية فاترة الصبح، ونضفه بفرشة طرية من غير معجون خشن.</li><li>متحطوش في مية سخنة، ممكن يتشكل.</li><li>شيله في علبته، وبعيد عن الأطفال والحيوانات الأليفة.</li><li>هاته معاك في كشفك الدوري علشان نطمن عليه.</li></ul>",
 faq=[("الواقي الليلي بيوقف الجز على الأسنان؟", "مش دايمًا. الواقي بيحمي السنان من قوة الجز ويقلل التآكل والكسر، لكن العادة نفسها ممكن تفضل موجودة. لو السبب توتر أو مشكلة نوم، علاج السبب مهم كمان."),
      ("أختار واقي صلب ولا طري؟", "الصلب غالبًا الأنسب للجز القوي ولحماية الطرابيش والفينير، والطري ممكن يناسب الجز الخفيف. الدكتور بيحدد بعد الكشف، وإحنا بنعمل النوعين."),
      ("مين بيعمل الجبيرة الإطباقية في العيادة؟", "د. محمود عاطف، جراح الوجه والفكين وحاصل على ماجستير زراعة الأسنان من جامعة MSA، بعد كشف على السنان والفك والعضة."),
      ("سعر الواقي الليلي كام في 6 أكتوبر؟", "السعر بيتحدد بعد الكشف حسب النوع، صلب ولا طري، وبتاخده مكتوب قبل ما نبدأ. الكشف مع الأشعة 500 جنيه."),
      ("الواقي اللي في الصيدلية ينفع؟", "الواقي الجاهز أرخص، لكنه مش على مقاس سنانك، فغالبًا بيتحرك ومش مريح، وممكن يخليك تعض عليه أكتر. الواقي المتفصّل أثبت وأريح."),
      ("هلبسه كل يوم؟", "غالبًا كل ليلة وإنت نايم، لأن الجز بيحصل أكتر وقت النوم. الدكتور بيقولك لو محتاج تلبسه وقت تاني."),
      ("الأطفال ممكن يجزوا على سنانهم؟", "أيوه، وكتير منهم بيبطلوا لوحدهم مع نزول السنان الدايمة. لو قلقان على طفلك، " + "اعمله كشف أسنان أطفال الأول.")],
 nxt=[("general-dentistry", "طب الأسنان العام في 6 أكتوبر"), ("tooth-sensitivity", "حساسية الأسنان: الأسباب والعلاج"), ("veneers", "فينير الأسنان وإزاي تحافظ عليه"), ("dental-crowns", "تلبيس الأسنان (الطرابيش)"), ("dental-terms", "قاموس مصطلحات الأسنان"), ("dental-prices", "أسعار علاج الأسنان")],
 link="واقي الأسنان الليلي والجز على الأسنان")

EN = dict(
 title="Night Guards & Teeth Grinding in 6th of October | Enhanced",
 h1="Night Guards and Teeth Grinding (Bruxism)",
 parent=("general-dentistry", "General Dentistry"),
 who=("doctors", "Who treats you: the dentists at Enhanced Dental Clinic, who choose the right type of guard after an examination"),
 desc="Grinding your teeth at night? Custom night guards, hard or soft, and occlusal splints with Dr. Mahmoud Atef at Enhanced Dental Clinic, 6th of October: signs, types and the steps.",
 lead="Teeth grinding (bruxism) mostly happens in your sleep, so many people don't know they do it. Over time it wears teeth down, can break fillings or veneers, and can leave your jaw aching or give you morning headaches. At Enhanced Dental Clinic in 6th of October we make custom night guards, hard or soft, fitted to your teeth after an examination, and if you need an occlusal splint, Dr. Mahmoud Atef, our maxillofacial surgeon, makes it. A night guard protects your teeth from grinding forces, but it doesn't always stop the habit itself.",
 glance=(("We make", "Custom night guards, hard or soft, and occlusal splints with Dr. Mahmoud Atef"), ("Price", "Set after the examination; check-up with X-ray EGP 500"), WHERE["en/"], BOOK["en/"]),
 body="<h2 id=\"what\">What is teeth grinding?</h2><p>Clenching your teeth together or grinding them against each other with force. It can happen while you're awake, for example when concentrating or stressed, or while you sleep, which is the kind most people only hear about from whoever sleeps next to them.</p>"
  "<p>The cause isn't always clear. Known links include stress and anxiety, sleep problems such as snoring and sleep apnoea, some medicines, smoking, and a lot of caffeine or alcohol.</p>"
  "<h2 id=\"signs\">Signs you may be grinding</h2><ul><li>Someone has heard you grinding at night.</li><li>An aching jaw or face when you wake up, or morning headaches.</li><li>Teeth that look shorter, flatter or have small cracks.</li><li>" + a("tooth-sensitivity", "Sensitive teeth") + " with hot and cold.</li><li>Fillings, crowns or veneers that keep breaking or coming off.</li><li>Pain around the ear, or clicking in the jaw.</li></ul>"
  "<h2 id=\"damage\">If it's left unprotected</h2><p>Ongoing grinding wears enamel away over the years, which makes teeth shorter and more sensitive. It can crack teeth, break " + a("dental-crowns", "crowns") + ", " + a("veneers", "veneers") + " and fillings, and tire the jaw muscles. That's why, before veneers, crowns or " + a("full-mouth-rehabilitation", "full-mouth rehabilitation") + ", your dentist will often recommend a night guard to protect the new work.</p>"
  "<h2 id=\"custom\">A custom-made night guard</h2><p>A thin appliance you wear over the teeth of one jaw while you sleep. Ours is made to fit your teeth exactly, so it stays in place and is more comfortable than a ready-made guard from a pharmacy. It takes the grinding force instead of your teeth.</p>"
  "<h2 id=\"hard-soft\">Hard or soft?</h2>"
  "<div class=\"table-wrap\"><table class=\"price-table\"><thead><tr><th></th><th>Hard night guard</th><th>Soft night guard</th></tr></thead><tbody>"
  "<tr><td>Material</td><td>Hard acrylic</td><td>Flexible material</td></tr><tr><td>Suits</td><td>Heavy grinding, and protecting crowns or veneers</td><td>Light grinding, or as a first guard for people new to wearing one</td></tr>"
  "<tr><td>Feel</td><td>Thinner and steadier</td><td>Softer at first</td></tr><tr><td>Lifespan</td><td>Usually longer</td><td>Can wear through faster with heavy grinding</td></tr></tbody></table></div>"
  "<p>A well-known older study found that a hard splint reduced jaw-muscle activity in most participants, while a soft one increased it in some. So we don't pick the type from a brochure: the dentist decides after looking at your teeth, your bite and how you grind.</p>"
  "<h2 id=\"splints\">Occlusal splints with Dr. Mahmoud Atef</h2><p>An occlusal splint is a hard appliance that covers all the teeth of one jaw and evens out how the teeth meet, so grinding forces spread across all your teeth instead of landing on one. A hard night guard is one kind; some cases need a splint designed more precisely around the bite.</p><p>At Enhanced, splints are made by " + a("dr-mahmoud-atef", "Dr. Mahmoud Atef") + ", maxillofacial surgeon (master's in implantology, MSA University), after an examination of your teeth, jaw and bite. If you have pain or a " + a("dental-terms", "jaw joint (TMJ) problem") + " that needs a different assessment, he will tell you plainly and point you to the right care.</p>"
  "<h2 id=\"steps\">The steps with us</h2><ol><li>An examination of your teeth, jaw and bite, with an X-ray if needed, and questions about your symptoms and sleep.</li><li>We tell you whether a night guard suits you, hard or soft, and give you the price in writing before we start.</li><li>We take measurements of your teeth so the guard is made to fit.</li><li>At the fitting visit we try it in and adjust your bite on it until it feels comfortable.</li><li>We show you how to clean and store it, and check it again if anything feels wrong.</li></ol>"
  "<h2 id=\"who\">Who benefits?</h2><ul><li>People who grind at night and already show wear or cracks.</li><li>People with veneers, crowns or implants who grind, to protect them.</li><li>People who wake with jaw pain or headaches, once the dentist has confirmed grinding is the cause.</li></ul>"
  "<p>A night guard protects your teeth but doesn't treat the cause of grinding. If stress or a sleep problem such as heavy snoring or sleep apnoea is behind it, it's worth seeing your doctor as well.</p>"
  "<h2 id=\"care\">Looking after your guard</h2><ul><li>Rinse it in lukewarm water each morning and clean it with a soft brush, without abrasive toothpaste.</li><li>Don't put it in hot water; it can lose its shape.</li><li>Keep it in its case, away from children and pets.</li><li>Bring it to your check-ups so we can look at it.</li></ul>",
 faq=[("Does a night guard stop teeth grinding?", "Not always. A night guard protects your teeth from grinding forces and reduces wear and breakage, but the habit itself may continue. If stress or a sleep problem is behind it, treating that matters too."),
      ("Should I get a hard or a soft night guard?", "A hard guard usually suits heavy grinding and protecting crowns and veneers; a soft one can suit light grinding. The dentist decides after examining you, and we make both."),
      ("Who makes occlusal splints at the clinic?", "Dr. Mahmoud Atef, maxillofacial surgeon with a master's in implantology from MSA University, after an examination of your teeth, jaw and bite."),
      ("How much is a night guard in 6th of October?", "The price is set after the examination, depending on the type, hard or soft, and you get it in writing before we start. A check-up with X-ray is EGP 500."),
      ("Is a pharmacy night guard good enough?", "A ready-made guard is cheaper but isn't shaped to your teeth, so it tends to move and feel bulky, and some people bite on it more. A custom guard is steadier and more comfortable."),
      ("Do I wear it every night?", "Usually every night while you sleep, because that's when most grinding happens. The dentist will tell you if you also need it at other times."),
      ("Can children grind their teeth?", "Yes, and many grow out of it as their adult teeth come through. If you're worried about your child, book a children's dental check-up first.")],
 nxt=[("general-dentistry", "General dentistry in 6th of October"), ("tooth-sensitivity", "Tooth sensitivity: causes and treatment"), ("veneers", "Veneers and how to look after them"), ("dental-crowns", "Dental crowns"), ("dental-terms", "Dental terms explained"), ("dental-prices", "Dental prices")],
 link="Night guards and teeth grinding (bruxism)")

for pre, e in (("", AR), ("en/", EN)):
    r.page(pre, SLUG, dict(e, date=DATE[pre], sources=[NHS, JADA], image="clinic-treatment", aside_from="broken-tooth"))
    s = r.read(f"{pre}{SLUG}.html")  # share image: the clinic, not the template's root canal picture
    s = re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*(")', r"\g<1>https://enhanceddentalclinic.com/assets/img/clinic-treatment.jpg\2", s)
    r.write(f"{pre}{SLUG}.html", s)
    r.link(pre, SLUG, e["link"], RELATED)
r.register(SLUG, "general-dentistry", [("en/", EN["h1"], EN["desc"]), ("", AR["h1"], AR["desc"])])
OLD = {"en/": "Grinding your teeth at night? Custom night guards, hard or soft, at Enhanced Dental Clinic in 6th of October near Sheikh Zayed: signs, hard vs soft, splints and the steps.",
       "": "بتجز على سنانك وإنت نايم؟ واقي ليلي متفصّل على مقاس سنانك، صلب أو طري، في عيادة إنهانسد في 6 أكتوبر قريب من الشيخ زايد: الأعراض، الفرق بين الأنواع، والخطوات."}
s = r.read("llms.txt")  # the first release listed the older descriptions
for pre, e in (("en/", EN), ("", AR)):
    s = s.replace(OLD[pre], e["desc"])
r.write("llms.txt", s)
print("night-guard: page pair live, linked from", len(RELATED), "related pages per language")

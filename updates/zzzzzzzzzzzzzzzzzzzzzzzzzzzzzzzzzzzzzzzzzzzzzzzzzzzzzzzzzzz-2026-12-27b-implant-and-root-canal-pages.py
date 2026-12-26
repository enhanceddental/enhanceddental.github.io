"""Dr. Ahmed, 27 Dec 2026: lead 6th of October and Sheikh Zayed for dental implants and root canal treatment.
New pages (AR+EN): full-mouth implants, implant problems, implants near Sheikh Zayed, root canal near Sheikh Zayed.
Existing implant and root canal pages: the answer comes first, plus immediate loading, several missing teeth, the rubber dam, missed canals,
why treatment fails and day-by-day aftercare. Facts he confirmed on 27 Dec: root canals are done with a rubber dam, and the published
implant and crown prices include the abutment. The microscope is not confirmed, so it is not mentioned. No price changes.
Idempotent; stops the build on a missing anchor."""
import sys, re, json, html, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from guide_page_lib import Release, UI, CSS, TEL, a, table

r = Release(sys.argv[1], "implant-endo", "2026-12-27")
DATE = {"": "27 ديسمبر 2026", "en/": "27 December 2026"}
MARK = "<!--implant-endo-->"

SDCEP = ("https://periodontalcare.sdcep.org.uk/guidance/dental-implants/risk-factors-for-peri-implant-disease/", "SDCEP – Risk factors for peri-implant disease")
MISSED = ("https://pmc.ncbi.nlm.nih.gov/articles/PMC10478193/", "Prevalence of missed canals in endodontically treated teeth: a CBCT study")
DAM = ("https://www.aae.org/specialty/wp-content/uploads/sites/2/2024/06/DentalDams_PositionStatement_updated.pdf", "American Association of Endodontists – Position statement on dental dams")
FULL = [("https://pmc.ncbi.nlm.nih.gov/articles/PMC12930125/", "Global consensus on the upper jaw without teeth: number of implants and timing of loading"),
        ("https://pmc.ncbi.nlm.nih.gov/articles/PMC3517958/", "Number of implants for lower implant overdentures: a systematic review")]
ADA = ("https://www.mouthhealthy.org/all-topics-a-z/dental-implants", "ADA MouthHealthy – Dental implants")
NHSRC = ("https://www.nhs.uk/conditions/root-canal-treatment/", "NHS – Root canal treatment")

ATEF = {"": ("dr-mahmoud-atef", "مين بيعالجك: د. محمود عاطف، جراح وجه وفكين (ماجستير زراعة الأسنان من جامعة MSA، وضمن فريق التدريس بالجامعة)"),
        "en/": ("dr-mahmoud-atef", "Who treats you: Dr. Mahmoud Atef, maxillofacial surgeon (master's in implantology from MSA University, and Teaching Staff Member there)")}
GABR = {"": ("dr-momen-gabr", "مين بيعالجك: د. مؤمن جبر، أخصائي علاج الجذور (ماجستير ودكتوراه من جامعة عين شمس، ومدرّس علاج الجذور)"),
        "en/": ("dr-momen-gabr", "Who treats you: Dr. Momen Gabr, endodontist (MSc and PhD, Ain Shams University; lecturer of endodontics)")}
WHERE = {"": ("العنوان", "ويست جيت بيزنس هب، الدور الثاني، عيادة 317، الحي الأول، 6 أكتوبر"), "en/": ("Where", "Westgate Business Hub, 2nd floor, Clinic 317, 1st District, 6th of October")}
BOOK = {"": ("الحجز", f"واتساب أو اتصال على {TEL}، من السبت للخميس من 2 لـ 10 مساءً"), "en/": ("Book", f"WhatsApp or call {TEL}, open Sat–Thu 2–10 PM")}
IMPL, RCT = {"": ("dental-implants", "زراعة الأسنان"), "en/": ("dental-implants", "Dental Implants")}, {"": ("root-canal-treatment", "حشو العصب"), "en/": ("root-canal-treatment", "Root Canal Treatment")}

NEW = {
 # ------------------------------------------------------------------ full-mouth implants
 "full-mouth-dental-implants": dict(image="implant-setup", aside_from="dental-implants", llms_after="dental-implants", ar=dict(
  title="زراعة الأسنان بالكامل في 6 أكتوبر | إنهانسد", h1="زراعة الأسنان بالكامل", parent=IMPL[""], who=ATEF[""],
  desc="زراعة الفك الكامل في عيادة إنهانسد، 6 أكتوبر: تركيبة ثابتة أو طقم مثبّت على زرعات، عدد الزرعات، المراحل، التحميل الفوري، وسعر الزرعات لكل نوع.",
  lead="لو فاقد كل سنان الفك أو معظمها، مش محتاج زرعة مكان كل سنة. عدد محدود من الزرعات ممكن يشيل تركيبة ثابتة للفك كله، أو يثبّت طقم متحرك. في عيادة إنهانسد في 6 أكتوبر الزرعات مع د. محمود عاطف، والتركيبات مع د. شذى جمال، بعد كشف وأشعة وخطة مكتوبة.",
  glance=(("سعر الزرعة", "من 6,000 إلى 25,000 جنيه حسب النوع، والتركيبة بتتسعّر مكتوبة بعد الكشف"), ("المدة", "غالبًا من 3 لـ 6 شهور قبل التركيبة النهائية"), WHERE[""], BOOK[""]),
  body="<h2 id=\"options\">تركيبة ثابتة ولا طقم مثبّت على زرعات؟</h2>"
   + table(("", "تركيبة ثابتة على زرعات", "طقم متحرك مثبّت على زرعات"), (("بتتشال؟", "لأ، الدكتور بس هو اللي بيفكها", "أيوه، إنت بتشيله وتنضفه كل يوم"), ("عدد الزرعات في الفك", "غالبًا من 4 لـ 6", "غالبًا زرعتين في الفك اللي تحت، و4 في اللي فوق"),
      ("الإحساس", "الأقرب للسنان الطبيعية", "أثبت بكتير من الطقم العادي"), ("التنضيف", "فرشة وخيط مائي تحت التركيبة", "أسهل، لأنه بيتشال"), ("التكلفة", "أعلى", "أقل، لأن الزرعات أقل")))
   + "<p>العدد النهائي بيتحدد بالأشعة: ارتفاع العظم وعرضه، وقوة العضة، وشكل الفك المقابل. لو لسه عندك سنان ينفع تتنقذ، بنقولك قبل ما نتكلم في خلعها.</p>"
   "<h2 id=\"who\">مين يناسبه؟</h2><ul><li>فاقد كل سنان الفك، أو الباقي منها ضعيف ومش هينفع يتنقذ.</li><li>الطقم المتحرك بيتحرك أو بيجرح وعايز حل أثبت.</li><li>عظم كفاية، أو عظم ينفع يتبني " + a("bone-grafting-for-implants", "بالترقيع") + ".</li><li>السكر وأمراض اللثة تحت السيطرة، ومستعد تبطّل تدخين في فترة الالتئام.</li></ul>"
   "<p>لو المشكلة تآكل أو طرابيش قديمة وسنانك موجودة، غالبًا اللي يناسبك " + a("full-mouth-rehabilitation", "إعادة تأهيل الفم بالكامل") + " مش زراعة الفك كله.</p>"
   "<h2 id=\"steps\">المراحل</h2><ol><li>كشف وأشعة، ونراجع أدويتك وصحتك العامة.</li><li>خطة مكتوبة: ثابت ولا متحرك، عدد الزرعات ونوعها، المدة والتكلفة.</li><li>خلع اللي مينفعش يتنقذ، وعلاج اللثة لو محتاجة.</li><li>تركيب الزرعات تحت بنج موضعي.</li><li>فترة التئام، غالبًا من 3 لـ 6 شهور. بنتفق معاك من الأول هتاكل وتتكلم إزاي في الفترة دي.</li><li>المقاسات والتجربة، وبعدها التركيبة النهائية وضبط العضة.</li></ol>"
   "<h2 id=\"immediate-loading\">ينفع أركّب سنان في نفس يوم الزراعة؟</h2><p>في حالات مناسبة أيوه، وده اسمه التحميل الفوري. الشرط الأساسي إن الزرعات تثبت بقوة كفاية في العظم من أول يوم، وده بيتعرف أثناء العملية نفسها. السنان اللي بتتركب وقتها بتكون مؤقتة، والنهائية بعد الالتئام.</p><p>الأبحاث بتقول إن احتمال فشل الزرعة ممكن يكون أعلى شوية من الانتظار، علشان كده مش بنوعد بيه قبل الكشف والأشعة.</p>"
   "<h2 id=\"cost\">تكلفة زراعة الفك بالكامل</h2><p>التكلفة جزأين: الزرعات، والتركيبة اللي فوقها. ده حساب الزرعات بس من أسعارنا المنشورة (بالجنيه):</p>"
   + table(("نوع الزرعة", "الواحدة", "4 زرعات", "6 زرعات"), (("DUAL المصرية", "6,000", "24,000", "36,000"), ("Neobiotech الكورية", "11,000", "44,000", "66,000"), ("ROOTT السويسرية", "13,000", "52,000", "78,000"), ("Straumann السويسرية", "25,000", "100,000", "150,000")))
   + "<p>التركيبة، والخلع، وترقيع العظم لو محتاجه، بيتحسبوا على حسب حالتك وبتاخدهم مكتوبين قبل ما تبدأ. الكشف مع الأشعة 500 جنيه. " + a("dental-implant-cost", "أسعار الزراعة بالتفصيل") + "</p>"
   "<h2 id=\"risks\">المخاطر اللي لازم تعرفها</h2><ul><li>ورم وألم وكدمات كام يوم بعد العملية.</li><li>زرعة ممكن ما تلتحمش بالعظم وتحتاج تتعاد.</li><li>التهاب حوالين الزرعات لو التنضيف قليل. " + a("dental-implant-problems", "العلامات والوقاية") + "</li><li>التركيبة نفسها ممكن تتكسر أو تحتاج صيانة مع السنين.</li></ul>",
  faq=[("زراعة الفك الكامل محتاجة كام زرعة؟", "للتركيبة الثابتة غالبًا من 4 لـ 6 زرعات في الفك. وللطقم المتحرك المثبّت على زرعات، غالبًا زرعتين في الفك اللي تحت و4 في اللي فوق. العدد النهائي بيتحدد بعد الكشف والأشعة."),
       ("زراعة الأسنان بالكامل بكام في مصر؟", "في إنهانسد، 4 زرعات بتبدأ من 24,000 جنيه و6 زرعات من 36,000 جنيه بالنظام المصري DUAL (ديسمبر 2026)، وده سعر الزرعات من غير التركيبة. سعر التركيبة وأي خطوة زيادة بتاخدهم مكتوبين بعد الكشف والأشعة."),
       ("لازم أخلع كل سناني؟", "لأ. بنبدأ بالسنان اللي ينفع تتنقذ بحشو العصب أو التاج أو علاج اللثة. الخلع للي مينفعش يتنقذ بس."),
       ("السن الكبير مانع لزراعة الأسنان؟", "العمر لوحده مش مانع. المهم الصحة العامة والعظم والأدوية اللي بتاخدها، خصوصًا أدوية هشاشة العظام والسيولة."),
       ("هفضل من غير سنان فترة الالتئام؟", "بنتفق على الحل المؤقت في الخطة قبل ما نبدأ، حسب حالتك. ممكن يكون طقم مؤقت، أو سنان مؤقتة على الزرعات لو التحميل الفوري مناسب.")],
  nxt=[("dental-implants", "زراعة الأسنان في 6 أكتوبر"), ("dental-implant-cost", "سعر زراعة الأسنان بالأنواع"), ("implant-vs-bridge-vs-denture", "زرعة ولا كوبري ولا طقم؟"), ("dentures", "طقم الأسنان: كامل وجزئي"), ("bone-grafting-for-implants", "ترقيع العظم قبل الزراعة"), ("implant-dentist-6th-of-october", "دكتور زراعة الأسنان: د. محمود عاطف")],
  link="زراعة الأسنان بالكامل: ثابت ولا متحرك؟"), en=dict(
  title="Full-Mouth Dental Implants in 6th of October | Enhanced", h1="Full-Mouth Dental Implants", parent=IMPL["en/"], who=ATEF["en/"],
  desc="Full-mouth dental implants in 6th of October: fixed teeth or an implant-held denture, how many implants, the stages, same-day teeth and prices.",
  lead="If you have lost all or most of the teeth in a jaw, you don't need an implant for every tooth. A few implants can hold a full set of fixed teeth, or steady a removable denture. At Enhanced Dental Clinic in 6th of October, Dr. Mahmoud Atef places the implants and Dr. Shada Gamal makes the teeth, after an examination, X-ray and written plan.",
  glance=(("Implant price", "EGP 6,000 to 25,000 each by type; the teeth on top are priced in writing after the examination"), ("Time", "Usually 3 to 6 months before the final teeth"), WHERE["en/"], BOOK["en/"]),
  body="<h2 id=\"options\">Fixed teeth or an implant-held denture?</h2>"
   + table(("", "Fixed teeth on implants", "Removable denture on implants"), (("Do they come out?", "No, only the dentist removes them", "Yes, you take it out to clean every day"), ("Implants per jaw", "Usually 4 to 6", "Usually 2 in the lower jaw, 4 in the upper"),
      ("Feel", "Closest to natural teeth", "Much steadier than an ordinary denture"), ("Cleaning", "Brush and water flosser under the bridge", "Easier, because it comes out"), ("Cost", "Higher", "Lower, because it needs fewer implants")))
   + "<p>The X-ray decides the final number: the height and width of the bone, your bite and the opposite jaw all matter. If some of your teeth can still be saved, we tell you before talking about removing them.</p>"
   "<h2 id=\"who\">Who it suits</h2><ul><li>You have lost all the teeth in a jaw, or the few that are left cannot be saved.</li><li>Your denture moves or rubs, and you want something steadier.</li><li>You have enough bone, or bone that can be built up " + a("bone-grafting-for-implants", "with a graft") + ".</li><li>Diabetes and gum disease are under control, and you are ready to stop smoking while you heal.</li></ul>"
   "<p>If you still have your teeth but they are worn or heavily crowned, " + a("full-mouth-rehabilitation", "full-mouth rehabilitation") + " is usually the better route than implants for the whole jaw.</p>"
   "<h2 id=\"steps\">The stages</h2><ol><li>Examination and X-ray, with a review of your medicines and general health.</li><li>A written plan: fixed or removable, number and type of implants, time and cost.</li><li>Removing teeth that cannot be saved, and treating the gums if needed.</li><li>Placing the implants under local anaesthetic.</li><li>Healing, usually 3 to 6 months. We agree in advance how you will eat and speak during this time.</li><li>Impressions and a try-in, then the final teeth and bite adjustment.</li></ol>"
   "<h2 id=\"immediate-loading\">Can I have teeth on the day of surgery?</h2><p>In suitable cases, yes. This is called immediate loading. The implants must grip the bone firmly enough from day one, and that is only known during the surgery itself. The teeth fitted that day are temporary; the final ones follow after healing.</p><p>Research suggests the risk of an implant failing may be slightly higher than with waiting, so we don't promise it before the examination and X-ray.</p>"
   "<h2 id=\"cost\">What full-mouth implants cost</h2><p>There are two parts: the implants, and the teeth on top. This is the implants only, from our published prices (EGP):</p>"
   + table(("Implant", "Each", "4 implants", "6 implants"), (("DUAL (Egyptian)", "6,000", "24,000", "36,000"), ("Neobiotech (Korean)", "11,000", "44,000", "66,000"), ("ROOTT (Swiss)", "13,000", "52,000", "78,000"), ("Straumann (Swiss)", "25,000", "100,000", "150,000")))
   + "<p>The teeth on top, any extractions and a bone graft if you need one are priced for your case, in writing, before you start. A check-up with X-ray is EGP 500. " + a("dental-implant-cost", "Implant prices in detail") + "</p>"
   "<h2 id=\"risks\">Risks to know about</h2><ul><li>Swelling, soreness and bruising for a few days after surgery.</li><li>An implant may not join with the bone and may need redoing.</li><li>Inflammation around the implants if cleaning is poor. " + a("dental-implant-problems", "Warning signs and prevention") + "</li><li>The teeth themselves can chip or need maintenance over the years.</li></ul>",
  faq=[("How many implants does a full jaw need?", "Fixed teeth usually need 4 to 6 implants per jaw. A removable denture held by implants usually needs 2 in the lower jaw and 4 in the upper. The final number is decided after the examination and X-ray."),
       ("How much do full-mouth dental implants cost in Egypt?", "At Enhanced, 4 implants start from EGP 24,000 and 6 implants from EGP 36,000 with the Egyptian DUAL system (December 2026). That is the implants without the teeth on top. The teeth and any extra steps are priced in writing after the examination and X-ray."),
       ("Do all my teeth have to come out?", "No. We start with the teeth that can be saved with root canal treatment, a crown or gum treatment. Only teeth that cannot be saved are removed."),
       ("Am I too old for dental implants?", "Age alone is not a barrier. General health, bone and your medicines matter more, especially medicines for osteoporosis and blood thinners."),
       ("Will I be without teeth while I heal?", "The temporary solution is agreed in your plan before we start. It may be a temporary denture, or temporary teeth on the implants if immediate loading suits you.")],
  nxt=[("dental-implants", "Dental implants in 6th of October"), ("dental-implant-cost", "Dental implant cost by type"), ("implant-vs-bridge-vs-denture", "Implant, bridge or denture?"), ("dentures", "Dentures: full and partial"), ("bone-grafting-for-implants", "Bone grafting before implants"), ("implant-dentist-6th-of-october", "Implant dentist: Dr. Mahmoud Atef")],
  link="Full-mouth dental implants: fixed or removable?"),
  sources=FULL + [ADA], related=("dental-implants", "full-mouth-rehabilitation", "dentures", "implant-vs-bridge-vs-denture", "dental-implant-cost", "implant-dentist-6th-of-october", "bone-grafting-for-implants")),

 # ------------------------------------------------------------------ implant problems
 "dental-implant-problems": dict(image="implant-setup", aside_from="dental-implants", llms_after="dental-implant-care", ar=dict(
  title="مشاكل زراعة الأسنان: علامات الفشل والوقاية | إنهانسد", h1="مشاكل زراعة الأسنان: العلامات والوقاية", parent=IMPL[""], who=ATEF[""],
  desc="إيه الطبيعي بعد زراعة الأسنان وإيه علامات فشل الزرعة؟ الفرق بين التاج المهزوز والزرعة المهزوزة، أسباب الالتهاب، وإزاي نتعامل معاها في إنهانسد، 6 أكتوبر.",
  lead="معظم اللي بتحس بيه في الأيام الأولى بعد الزراعة طبيعي وبيقل كل يوم. اللي محتاج كشف هو ألم بيزيد بدل ما يقل، أو صديد، أو نزيف متكرر من اللثة، أو أي حركة في الزرعة أو التاج. الكشف بدري بيفرق، لأن مشاكل كتير بتتحل قبل ما الزرعة تضيع.",
  glance=(("الكشف", "500 جنيه شامل الأشعة"), ("مين بيكشف", a("dr-mahmoud-atef", "د. محمود عاطف") + "، جراح وجه وفكين"), WHERE[""], BOOK[""]),
  body="<h2 id=\"normal\">إيه الطبيعي وإيه اللي يستدعي كشف؟</h2>"
   + table(("", "غالبًا طبيعي", "كلّمنا"), (("الألم", "خفيف لمتوسط، وبيقل كل يوم", "بيزيد بعد تالت يوم، أو رجع بعد ما راح"), ("الورم", "بيزيد أول يومين وبعدها يقل", "بيزيد بعد تالت يوم، أو معاه حرارة"), ("النزيف", "أثر دم بسيط أول يوم", "مش بيقف مع الضغط، أو بيتكرر بعد شهور"),
      ("الحركة", "مفيش أي حركة", "أي حركة في الزرعة أو التاج"), ("اللثة", "حساسة كام يوم", "حمرا أو وارمة أو بتطلع صديد أو طعم وحش")))
   + "<p>لو الورم بينتشر، أو عندك حرارة عالية، أو صعوبة في البلع أو التنفس، روح طوارئ المستشفى فورًا.</p>"
   "<h2 id=\"crown-or-implant\">التاج بيتهز ولا الزرعة نفسها؟</h2><p>الفرق ده مهم، والكشف والأشعة هما اللي بيحسموه:</p><ul><li><b>التاج أو المسمار اللي بيثبته:</b> كتير بيكون هو السبب، وغالبًا بيتشد أو يتثبت من جديد والزرعة سليمة.</li><li><b>الزرعة نفسها:</b> لو اتحركت جوه العظم، ده معناه إنها ما التحمتش أو فقدت العظم اللي ماسكها، وغالبًا لازم تتشال.</li></ul><p>في الحالتين ما تمضغش عليها، وما تحاولش تشدها أو تلزقها بنفسك.</p>"
   "<h2 id=\"why\">ليه الزرعة بتفشل؟</h2><ul><li><b>في الشهور الأولى:</b> العظم ما التحمش بيها، بسبب عظم ضعيف أو التهاب أو ضغط بدري عليها.</li><li><b>بعد سنين:</b> التهاب حوالين الزرعة بياكل من العظم بالتدريج، وده ممكن يحصل من غير ألم.</li></ul><p>اللي بيزوّد الاحتمال: التدخين، والسكر غير المنتظم، وتاريخ مع التهاب اللثة، وقلة التنضيف، وتفويت المتابعة، وتركيبة صعب تتنضف حواليها.</p>"
   "<h2 id=\"what-we-do\">بنعمل إيه لو فيه مشكلة؟</h2><ol><li>كشف وأشعة، ونقارنها بأشعة يوم التركيب لو موجودة.</li><li>لو الالتهاب في اللثة بس: تنضيف احترافي حوالين الزرعة، وتعديل طريقة تنضيفك في البيت.</li><li>لو فيه فقد عظم: علاج أعمق حسب الحالة، ومتابعة أقرب.</li><li>لو الزرعة مش ثابتة: بتتشال، ونستنى المكان يلتئم، وبعدها نشوف زرعة جديدة أو ترقيع أو بديل تاني.</li></ol>"
   "<h2 id=\"other-clinic\">زرعت في عيادة تانية؟</h2><p>هات أي أشعة عندك، واسم الزرعة ومقاسها لو مكتوبين في كارت الزرعة. المعلومة دي بتفرق، لأن قطع كل نظام مختلفة. بنقولك وضع الزرعة بصراحة، وإيه اللي ينفع يتعمل.</p>"
   "<h2 id=\"prevent\">الوقاية في خمس نقط</h2><ul><li>التنضيف اليومي حوالين الزرعة، مش بس فوقها. " + a("dental-implant-care", "الطريقة خطوة بخطوة") + "</li><li>متابعة وتنضيف كل 6 شهور، أو أقرب لو عندك تاريخ مع اللثة.</li><li>بطّل تدخين، خصوصًا في شهور الالتئام.</li><li>ظبط السكر قبل العملية وبعدها.</li><li>واقي ليلي لو بتجز على سنانك.</li></ul>",
  faq=[("إيه علامات فشل زراعة الأسنان؟", "أهمها: حركة في الزرعة، ألم بيزيد بدل ما يقل، صديد أو طعم وحش، نزيف متكرر من اللثة حواليها، أو ألم وإنت بتمضغ عليها. وساعات فقد العظم بيبان في الأشعة بس من غير أعراض."),
       ("التاج فوق الزرعة بيتهز، الزرعة فشلت؟", "مش بالضرورة. كتير بيكون المسمار أو التاج نفسه هو اللي ارتخى والزرعة سليمة. ما تمضغش عليه واحجز كشف بسرعة، لأن الحركة ممكن تأذي القطع."),
       ("ينفع أزرع تاني مكان زرعة فشلت؟", "في حالات كتير ممكن، بعد ما المكان يلتئم ونعرف سبب الفشل. وساعات بنحتاج ترقيع عظم الأول."),
       ("التهاب حوالين الزرعة بيروح لوحده؟", "لأ، محتاج تنضيف احترافي وتعديل العناية في البيت. وكل ما يتعالج بدري كل ما العظم يفضل محفوظ."),
       ("بعد كام يوم الألم لازم يقل؟", "غالبًا بيبدأ يقل بعد تاني أو تالت يوم. لو بدأ يزيد بعد كده كلّمنا على 010 33522085.")],
  nxt=[("dental-implant-care", "إزاي تحافظ على زراعة الأسنان؟"), ("how-long-do-implants-last", "زراعة الأسنان بتعيش قد إيه؟"), ("do-dental-implants-hurt", "هل زراعة الأسنان مؤلمة؟"), ("bone-grafting-for-implants", "ترقيع العظم قبل الزراعة"), ("gum-treatment", "علاج اللثة"), ("dental-implants", "زراعة الأسنان في 6 أكتوبر")],
  link="مشاكل زراعة الأسنان: علامات الفشل والوقاية"), en=dict(
  title="Dental Implant Problems: Warning Signs & Prevention", h1="Dental Implant Problems: Warning Signs and Prevention", parent=IMPL["en/"], who=ATEF["en/"],
  desc="What is normal after a dental implant, and what are the signs of failure? Loose crown or loose implant, why implants fail, and how problems are treated.",
  lead="Most of what you feel in the first days after an implant is normal and eases every day. What needs a check is pain that grows instead of fading, pus, gums that keep bleeding, or any movement in the implant or crown. Coming early matters, because many problems can be solved before the implant is lost.",
  glance=(("Check-up", "EGP 500, X-ray included"), ("Who sees you", a("dr-mahmoud-atef", "Dr. Mahmoud Atef") + ", maxillofacial surgeon"), WHERE["en/"], BOOK["en/"]),
  body="<h2 id=\"normal\">What is normal, and what needs a check?</h2>"
   + table(("", "Usually normal", "Contact us"), (("Pain", "Mild to moderate, easing each day", "Growing after day three, or back after it had gone"), ("Swelling", "Peaks in two days, then goes down", "Growing after day three, or with a fever"), ("Bleeding", "A trace of blood on day one", "Won't stop with pressure, or keeps returning months later"),
      ("Movement", "None at all", "Any movement in the implant or crown"), ("Gums", "Tender for a few days", "Red, swollen, or with pus or a bad taste")))
   + "<p>For spreading swelling, a high fever, or trouble swallowing or breathing, go to a hospital emergency department straight away.</p>"
   "<h2 id=\"crown-or-implant\">Is it the crown or the implant that is loose?</h2><p>The difference matters, and the examination and X-ray settle it:</p><ul><li><b>The crown, or the screw that holds it:</b> often the cause. It can usually be tightened or re-fixed, and the implant is fine.</li><li><b>The implant itself:</b> if it moves in the bone, it either never joined or has lost its support, and it usually has to come out.</li></ul><p>Either way, don't chew on it, and don't try to tighten or glue it yourself.</p>"
   "<h2 id=\"why\">Why implants fail</h2><ul><li><b>In the first months:</b> the bone doesn't join with it, because of weak bone, infection or too much early pressure.</li><li><b>Years later:</b> inflammation around the implant slowly destroys the bone, sometimes without any pain.</li></ul><p>The risk is higher with smoking, poorly controlled diabetes, a history of gum disease, poor cleaning, missed check-ups, or a crown that is hard to clean around.</p>"
   "<h2 id=\"what-we-do\">What we do about a problem</h2><ol><li>Examination and X-ray, compared with the X-ray from the day it was placed if you have it.</li><li>If only the gum is inflamed: professional cleaning around the implant, and changes to how you clean at home.</li><li>If bone has been lost: deeper treatment depending on the case, and closer follow-up.</li><li>If the implant is not stable: it is removed, the site heals, and then we look at a new implant, a graft or another option.</li></ol>"
   "<h2 id=\"other-clinic\">Was your implant placed elsewhere?</h2><p>Bring any X-rays you have, and the implant's name and size if they are on your implant card. It matters, because each system uses different parts. We tell you honestly how the implant is doing and what can be done.</p>"
   "<h2 id=\"prevent\">Prevention in five points</h2><ul><li>Clean around the implant every day, not only on top. " + a("dental-implant-care", "Step-by-step care") + "</li><li>A check-up and cleaning every 6 months, or sooner if you have had gum disease.</li><li>Stop smoking, above all in the healing months.</li><li>Keep diabetes controlled before and after surgery.</li><li>Wear a night guard if you grind your teeth.</li></ul>",
  faq=[("What are the signs of a failing dental implant?", "The main ones are movement in the implant, pain that grows instead of easing, pus or a bad taste, gums that keep bleeding around it, or pain when you chew on it. Sometimes bone loss shows only on an X-ray, without symptoms."),
       ("My implant crown is loose. Has the implant failed?", "Not necessarily. Often it is the screw or the crown that has loosened, and the implant is fine. Don't chew on it, and book a check soon, because movement can damage the parts."),
       ("Can a failed implant be replaced?", "In many cases, yes, once the site has healed and the cause is known. Sometimes a bone graft is needed first."),
       ("Does inflammation around an implant go away on its own?", "No. It needs professional cleaning and better care at home. The earlier it is treated, the more bone is kept."),
       ("When should the pain start to ease?", "Usually after the second or third day. If it starts growing after that, contact us on 010 33522085.")],
  nxt=[("dental-implant-care", "How to look after your dental implants"), ("how-long-do-implants-last", "How long do dental implants last?"), ("do-dental-implants-hurt", "Do dental implants hurt?"), ("bone-grafting-for-implants", "Bone grafting before implants"), ("gum-treatment", "Gum treatment"), ("dental-implants", "Dental implants in 6th of October")],
  link="Dental implant problems: warning signs and prevention"),
  sources=[SDCEP, ADA], related=("dental-implants", "dental-implant-care", "how-long-do-implants-last", "do-dental-implants-hurt", "implant-dentist-6th-of-october", "gum-treatment")),

 # ------------------------------------------------------------------ implants near Sheikh Zayed
 "dental-implants-sheikh-zayed": dict(image="implant-setup", aside_from="dental-implants", llms_after="dental-implants", ar=dict(
  title="زراعة أسنان قريبة من الشيخ زايد | إنهانسد", h1="زراعة أسنان لسكان الشيخ زايد", parent=IMPL[""], who=ATEF[""],
  desc="ساكن في الشيخ زايد ومحتاج زراعة أسنان؟ عيادة إنهانسد في 6 أكتوبر جنب زايد: كام زيارة هتحتاج، إيه اللي بيحصل في كل زيارة، والسن الواحدة بالتاج من 12,500 جنيه.",
  lead="عيادة إنهانسد مش في الشيخ زايد نفسها: إحنا في ويست جيت بيزنس هب، الحي الأول، 6 أكتوبر، على مسافة قصيرة بالعربية. الزراعة مع د. محمود عاطف، والسن الواحدة بالتاج من 12,500 جنيه. وعلشان الزراعة بتحتاج أكتر من زيارة، الصفحة دي بتوضحلك المشوار كله قبل ما تبدأ.",
  glance=(("السعر", "من 12,500 إلى 31,500 جنيه للسن، زرعة وتاج زيركون ألماني"), ("عدد الزيارات", "غالبًا من 4 لـ 6 على مدى كام شهر"), WHERE[""], BOOK[""]),
  body="<h2 id=\"visits\">كام مشوار من زايد؟</h2>"
   + table(("الزيارة", "بيحصل فيها إيه", "رتّب لها إزاي"), (("1. الكشف", "كشف وأشعة وخطة وسعر مكتوبين", "هات أي أشعة قديمة وقايمة أدويتك"), ("2. الزراعة", "تركيب الزرعة تحت بنج موضعي", "كُل قبلها، وفضّي باقي اليوم. لو بتتوتر هات حد معاك"), ("3. متابعة الجرح", "نطمن على الالتئام ونشيل الغرز لو محتاجة", "زيارة قصيرة"),
      ("فترة الالتئام", "غالبًا من 3 لـ 6 شهور، مفيش مشاوير كتير", "كلّمنا لو أي حاجة قلقتك"), ("4. المقاسات", "قياس التاج واختيار اللون", "زيارة قصيرة"), ("5. التاج", "التركيب وضبط العضة", "جرّب المضغ قبل ما تمشي")))
   + "<p>ده ترتيب معتاد، وخطتك ممكن تزيد أو تقل. لو محتاج أكتر من سنة، أو تنظيف وحشوات قبلها، بنحاول نجمعهم في نفس الزيارات.</p>"
   "<h2 id=\"after\">يوم العملية وانت راجع زايد</h2><ul><li>البنج موضعي وبتكون صاحي. فضّل حد يسوق لو تعبان أو قلقان.</li><li>ما تاكلش لحد ما التنميل يروح، وابدأ بأكل طري ودافي.</li><li>كمادات ساقعة على الخد من بره أول يوم.</li><li>اشتري الأدوية المكتوبة وانت في الطريق، قبل ما البنج يروح.</li><li>رقمنا للمتابعة " + TEL + ". في غير مواعيدنا، لو فيه نزيف مش بيقف أو صعوبة في التنفس أو البلع، روح أقرب طوارئ مستشفى.</li></ul>"
   "<h2 id=\"compare\">بتقارن بين عيادة في زايد وعيادة في أكتوبر؟</h2><p>القرب مهم، بس في الزراعة فيه أسئلة أهم. اسألها لأي عيادة، ودي إجاباتنا:</p><ul><li><b>مين هيزرع؟</b> د. محمود عاطف، ماجستير زراعة الأسنان من جامعة MSA.</li><li><b>إيه اسم الزرعة؟</b> DUAL المصرية، أو Neobiotech الكورية، أو ROOTT أو Straumann السويسريتين.</li><li><b>السعر شامل إيه؟</b> الزرعة والدعامة والتاج. الترقيع لو احتجته بيتكتب لوحده.</li><li><b>لو حصلت مشكلة؟</b> بنشوفك في مواعيد العيادة، و" + a("dental-implant-problems", "دي العلامات اللي تستدعي كشف") + ".</li></ul>"
   "<h2 id=\"prices\">أسعار السن الواحدة (زرعة وتاج)</h2>"
   + table(("نوع الزرعة", "الإجمالي بالتاج"), (("DUAL المصرية", "12,500 جنيه"), ("Neobiotech الكورية", "17,500 جنيه"), ("ROOTT السويسرية", "19,500 جنيه"), ("Straumann السويسرية", "31,500 جنيه")))
   + "<p>نفس أسعار كل مرضانا. " + a("dental-implant-cost", "التفاصيل وإيه اللي بيغيّر التكلفة") + "</p>",
  faq=[("فيه فرع لإنهانسد في الشيخ زايد؟", "لأ. عندنا عيادة واحدة في ويست جيت بيزنس هب، الحي الأول، 6 أكتوبر، على مسافة قصيرة بالعربية من الشيخ زايد، وفيه مكان لركن العربية."),
       ("زراعة الأسنان بكام لسكان الشيخ زايد؟", "نفس الأسعار لكل المرضى: السن الواحدة بزرعة وتاج زيركون ألماني من 12,500 إلى 31,500 جنيه حسب نوع الزرعة، والكشف مع الأشعة 500 جنيه."),
       ("بشتغل لحد متأخر، ينفع آجي بالليل؟", "أيوه، مفتوحين من السبت للخميس لحد 10 مساءً. ليوم العملية نفسه الأفضل ميعاد بدري شوية علشان ترتاح بعده."),
       ("بدأت زراعة في عيادة تانية في زايد، ينفع تكملوا؟", "نقدر نكشف ونقولك الوضع. هات الأشعة واسم نظام الزرعة ومقاسها، لأن القطع بتختلف من نظام للتاني، وده اللي بيحدد لو نقدر نكمّل."),
       ("ينفع أرجع الشغل تاني يوم؟", "ناس كتير بترجع لشغل المكتب بعد يوم أو اتنين. لو شغلك مجهود بدني أو العملية فيها ترقيع، الدكتور هينصحك بوقت أطول.")],
  nxt=[("dental-implants", "زراعة الأسنان: كل التفاصيل"), ("implant-dentist-6th-of-october", "دكتور زراعة الأسنان: د. محمود عاطف"), ("full-mouth-dental-implants", "زراعة الأسنان بالكامل"), ("dentist-sheikh-zayed", "دكتور أسنان قريب من الشيخ زايد: الطريق والمواعيد"), ("root-canal-sheikh-zayed", "حشو عصب قريب من الشيخ زايد")],
  link="زراعة أسنان لسكان الشيخ زايد: كام زيارة؟"), en=dict(
  title="Dental Implants near Sheikh Zayed | Enhanced Dental", h1="Dental Implants for Sheikh Zayed Patients", parent=IMPL["en/"], who=ATEF["en/"],
  desc="Need a dental implant near Sheikh Zayed? Enhanced is close by in 6th of October: how many visits, what happens at each, and prices from EGP 12,500.",
  lead="Enhanced Dental Clinic is not in Sheikh Zayed itself. We are at Westgate Business Hub, 1st District, 6th of October, a short drive away. Implants are placed by Dr. Mahmoud Atef, and one tooth with its crown starts from EGP 12,500. An implant takes several visits, so this page shows you the whole journey before you begin.",
  glance=(("Price", "EGP 12,500 to 31,500 per tooth, implant and German zirconia crown"), ("Visits", "Usually 4 to 6 over a few months"), WHERE["en/"], BOOK["en/"]),
  body="<h2 id=\"visits\">How many trips from Zayed?</h2>"
   + table(("Visit", "What happens", "How to plan it"), (("1. Check-up", "Examination, X-ray, written plan and price", "Bring old X-rays and a list of your medicines"), ("2. The implant", "Placed under local anaesthetic", "Eat beforehand and keep the rest of the day free. Bring someone if you get nervous"), ("3. Healing check", "We check the site and remove stitches if needed", "A short visit"),
      ("Healing time", "Usually 3 to 6 months with few trips", "Contact us if anything worries you"), ("4. Impressions", "Measuring for the crown and choosing the shade", "A short visit"), ("5. The crown", "Fitting and bite adjustment", "Test your bite before you leave")))
   + "<p>This is the usual order; your plan may need more or fewer visits. If you need several teeth, or cleaning and fillings first, we try to combine them.</p>"
   "<h2 id=\"after\">Surgery day, and the way back to Zayed</h2><ul><li>The anaesthetic is local and you stay awake. Let someone else drive if you feel tired or anxious.</li><li>Don't eat until the numbness goes, then start with soft, lukewarm food.</li><li>Use a cold compress on the outside of the cheek on the first day.</li><li>Pick up the prescribed medicine on the way home, before the numbness wears off.</li><li>Our number is " + TEL + ". Outside our hours, go to the nearest hospital emergency department for bleeding that won't stop or trouble breathing or swallowing.</li></ul>"
   "<h2 id=\"compare\">Comparing a clinic in Zayed with one in October?</h2><p>Distance matters, but with implants other questions matter more. Ask them anywhere. These are our answers:</p><ul><li><b>Who places the implant?</b> Dr. Mahmoud Atef, master's in implantology from MSA University.</li><li><b>What is the implant called?</b> DUAL (Egyptian), Neobiotech (Korean), or ROOTT or Straumann (Swiss).</li><li><b>What does the price include?</b> The implant, the abutment and the crown. A bone graft, if you need one, is written separately.</li><li><b>What if there is a problem?</b> We see you during clinic hours, and " + a("dental-implant-problems", "these are the signs that need a check") + ".</li></ul>"
   "<h2 id=\"prices\">Prices for one tooth (implant and crown)</h2>"
   + table(("Implant", "Total with crown"), (("DUAL (Egyptian)", "EGP 12,500"), ("Neobiotech (Korean)", "EGP 17,500"), ("ROOTT (Swiss)", "EGP 19,500"), ("Straumann (Swiss)", "EGP 31,500")))
   + "<p>These are the same prices all our patients pay. " + a("dental-implant-cost", "Details, and what can change the cost") + "</p>",
  faq=[("Does Enhanced have a branch in Sheikh Zayed?", "No. We have one clinic, at Westgate Business Hub, 1st District, 6th of October, a short drive from Sheikh Zayed, with parking."),
       ("How much is a dental implant for Sheikh Zayed patients?", "The same as for everyone: one tooth with an implant and German zirconia crown is EGP 12,500 to 31,500 depending on the implant, and a check-up with X-ray is EGP 500."),
       ("I work late. Can I come in the evening?", "Yes, we are open Saturday to Thursday until 10 PM. For the surgery itself an earlier slot is better, so you can rest afterwards."),
       ("I started an implant at another clinic in Zayed. Can you finish it?", "We can examine it and tell you where things stand. Bring your X-rays and the implant's system and size, because parts differ between systems and that decides whether we can continue."),
       ("Can I go back to work the next day?", "Many people return to desk work after a day or two. If your job is physical, or you had a bone graft, the dentist will advise longer.")],
  nxt=[("dental-implants", "Dental implants: the full guide"), ("implant-dentist-6th-of-october", "Implant dentist: Dr. Mahmoud Atef"), ("full-mouth-dental-implants", "Full-mouth dental implants"), ("dentist-sheikh-zayed", "Dentist near Sheikh Zayed: directions and hours"), ("root-canal-sheikh-zayed", "Root canal near Sheikh Zayed")],
  link="Dental implants for Sheikh Zayed patients: how many visits?"),
  sources=[ADA, SDCEP], related=("dentist-sheikh-zayed", "dental-implants", "implant-dentist-6th-of-october")),

 # ------------------------------------------------------------------ root canal near Sheikh Zayed
 "root-canal-sheikh-zayed": dict(image="clinic-treatment", aside_from="general-dentistry", llms_after="root-canal-treatment", ar=dict(
  title="حشو عصب قريب من الشيخ زايد | عيادة إنهانسد", h1="حشو عصب لسكان الشيخ زايد", parent=RCT[""], who=GABR[""],
  desc="ضرسك بيوجعك وانت في الشيخ زايد؟ حشو العصب مع أخصائي علاج الجذور د. مؤمن جبر في عيادة إنهانسد، 6 أكتوبر، من 3,000 جنيه. تعمل إيه قبل ما تيجي وكام زيارة هتحتاج.",
  lead="حشو العصب في عيادة إنهانسد بيعمله أخصائي علاج الجذور د. مؤمن جبر، ومن 3,000 جنيه. العيادة مش في الشيخ زايد نفسها: إحنا في ويست جيت بيزنس هب، الحي الأول، 6 أكتوبر، على مسافة قصيرة بالعربية. لو الألم شديد، ابعت واتساب قبل ما تتحرك ونحجزلك أقرب ميعاد.",
  glance=(("السعر", "من 3,000 جنيه حسب السن وعدد القنوات، والكشف مع الأشعة 500 جنيه"), ("عدد الزيارات", "غالبًا زيارة للحشو، وزيارات للتاج لو الضرس محتاجه"), WHERE[""], BOOK[""]),
  body="<h2 id=\"now\">ضرسك بيوجعك دلوقتي؟ قبل ما تتحرك من زايد</h2><ol><li>ابعتلنا على واتساب مكان الألم، ومن إمتى، ولو فيه ورم.</li><li>قول لنا على أي حساسية من دواء أو بنج، وأي أدوية بتاخدها.</li><li>كُل حاجة خفيفة قبل ما تيجي، لأن البنج هيمنعك من الأكل كام ساعة.</li><li>هات أي أشعة للسن، حتى لو صورة على الموبايل.</li></ol>"
   "<p>إحنا مفتوحين من السبت للخميس من 2 لـ 10 مساءً، ومقفولين الجمعة. لو الورم بينتشر في وشك أو رقبتك، أو عندك حرارة عالية أو صعوبة في البلع أو التنفس، روح أقرب طوارئ مستشفى فورًا ومتستناش ميعاد.</p><p>الوجع بالليل والعيادة مقفولة؟ " + a("toothache-at-night", "تعمل إيه لحد الصبح") + "</p>"
   "<h2 id=\"visits\">كام مشوار هتحتاج؟</h2>"
   + table(("حالتك", "الزيارات المتوقعة"), (("سن أمامية", "غالبًا زيارة لحشو العصب، والحشو النهائي معاها أو بعدها"), ("ضرس", "غالبًا زيارة لحشو العصب، وبعدها زيارتين تقريبًا للتاج"), ("خراج أو قنوات صعبة", "زيارتين أو أكتر لحشو العصب"), (a("root-canal-retreatment", "إعادة حشو عصب قديم"), "غالبًا زيارتين أو أكتر، وبعدها التاج")))
   + "<p>بنقولك العدد المتوقع بعد الأشعة، علشان ترتّب مشاويرك. متأجلش التاج: السن المفتوح من فوق ممكن يتلوث من تاني أو يتكسر.</p>"
   "<h2 id=\"how\">ليه أخصائي، وليه العازل المطاطي؟</h2><p>الضروس الخلفية غالبًا فيها 3 أو 4 قنوات، وبعضها ضيق أو منحني، والقناة اللي ما تتلقاش ممكن ترجّع الألم. علاج الجذور هو تخصص د. مؤمن جبر. وبنشتغل بعازل مطاطي (رابر دام) حوالين السن: بيمنع اللعاب والبكتيريا من دخول القنوات، وبيحميك من بلع أي مادة أو أداة.</p>"
   "<h2 id=\"after\">بعد الجلسة وانت راجع</h2><ul><li>التنميل بيفضل كام ساعة. ما تاكلش لحد ما يروح علشان متعضش خدك.</li><li>البنج الموضعي غالبًا مش بيمنعك من السواقة، لكن استنى شوية لو دايخ أو متوتر.</li><li>ألم خفيف وانت بتعض كام يوم شيء طبيعي.</li><li>ما تمضغش على السن لحد الحشو النهائي أو التاج.</li></ul>"
   "<h2 id=\"prices\">الأسعار</h2>"
   + table(("العلاج", "السعر"), (("كشف مع أشعة", "500 جنيه"), ("حشو العصب", "من 3,000 جنيه"), ("حشو العصب مع تاج زيركون كوري", "من 6,400 جنيه"), ("حشو العصب مع تاج زيركون ألماني", "من 8,400 جنيه")))
   + "<p>نفس الأسعار لكل المرضى، والسعر النهائي مكتوب بعد الأشعة. " + a("root-canal-cost", "إيه اللي بيفرق في السعر؟") + "</p>",
  faq=[("فيه أخصائي حشو عصب قريب من الشيخ زايد؟", "أيوه، د. مؤمن جبر في عيادة إنهانسد، حاصل على الماجستير والدكتوراه في علاج الجذور من جامعة عين شمس. العيادة في ويست جيت بيزنس هب، الحي الأول، 6 أكتوبر، على مسافة قصيرة بالعربية من الشيخ زايد."),
       ("ينفع أخلّص حشو العصب في نفس يوم الكشف؟", "أحيانًا، حسب المواعيد وحالة السن. قول لنا على واتساب إن عندك ألم، وهنحاول نحجزلك وقت كفاية. لو مش نفس اليوم، بنبدأ بإيقاف الألم."),
       ("دكتور في زايد قالي الضرس لازم يتخلع، أعمل إيه؟", "قبل الخلع ممكن تاخد رأي أخصائي علاج جذور. هات الأشعة معاك. لو الجذر سليم وباقي جزء كفاية من السن ممكن يتنقذ، ولو مش هينفع بنقولك ده بصراحة."),
       ("بدأت حشو عصب في عيادة تانية ومكملتش، ينفع تكملوه؟", "أيوه، بعد كشف وأشعة جديدة. متأجلهاش، لأن الحشو المؤقت مش معمول علشان يستحمل فترة طويلة."),
       ("العيادة فيها طوارئ بالليل؟", "لأ. بنستقبل الحالات العاجلة في مواعيد العيادة بس: من السبت للخميس من 2 لـ 10 مساءً.")],
  nxt=[("root-canal-treatment", "حشو العصب: كل التفاصيل"), ("endodontist-6th-of-october", "أخصائي علاج الجذور: د. مؤمن جبر"), ("root-canal-vs-extraction", "حشو عصب ولا خلع؟"), ("dentist-sheikh-zayed", "دكتور أسنان قريب من الشيخ زايد: الطريق والمواعيد"), ("dental-implants-sheikh-zayed", "زراعة أسنان لسكان الشيخ زايد")],
  link="حشو عصب لسكان الشيخ زايد: قبل ما تتحرك"), en=dict(
  title="Root Canal near Sheikh Zayed | Enhanced Dental", h1="Root Canal Treatment for Sheikh Zayed Patients", parent=RCT["en/"], who=GABR["en/"],
  desc="Toothache in Sheikh Zayed? Root canal by endodontist Dr. Momen Gabr in 6th of October, from EGP 3,000: what to do before you set off, and how many visits.",
  lead="At Enhanced Dental Clinic, root canals are done by our endodontist, Dr. Momen Gabr, from EGP 3,000. The clinic is not in Sheikh Zayed itself. We are at Westgate Business Hub, 1st District, 6th of October, a short drive away. If the pain is severe, send a WhatsApp before you set off and we will book you the nearest slot.",
  glance=(("Price", "From EGP 3,000 by tooth and number of canals; check-up with X-ray EGP 500"), ("Visits", "Usually one for the root canal, plus crown visits if the tooth needs one"), WHERE["en/"], BOOK["en/"]),
  body="<h2 id=\"now\">In pain now? Before you leave Zayed</h2><ol><li>WhatsApp us where it hurts, since when, and whether there is swelling.</li><li>Tell us about any allergy to medicine or anaesthetic, and what you take regularly.</li><li>Eat something light first, because you won't be able to eat for a few hours after the anaesthetic.</li><li>Bring any X-ray of the tooth, even a photo on your phone.</li></ol>"
   "<p>We are open Saturday to Thursday, 2 PM to 10 PM, and closed on Friday. If swelling is spreading in your face or neck, or you have a high fever or trouble swallowing or breathing, go to the nearest hospital emergency department and don't wait for an appointment.</p><p>Pain at night, and the clinic is closed? " + a("toothache-at-night", "What to do until morning") + "</p>"
   "<h2 id=\"visits\">How many trips will you need?</h2>"
   + table(("Your case", "Expected visits"), (("Front tooth", "Usually one for the root canal, with the final filling then or later"), ("Back tooth", "Usually one for the root canal, then about two for the crown"), ("Abscess or difficult canals", "Two or more for the root canal"), (a("root-canal-retreatment", "Redoing an old root canal"), "Usually two or more, then the crown")))
   + "<p>We tell you the expected number after the X-ray, so you can plan your trips. Don't put off the crown: a tooth left open on top can get infected again or break.</p>"
   "<h2 id=\"how\">Why an endodontist, and why a rubber dam?</h2><p>Molars usually have 3 or 4 canals, some of them narrow or curved, and a canal that is missed can bring the pain back. Root canals are Dr. Momen Gabr's specialty. We place a rubber dam around the tooth: it keeps saliva and bacteria out of the canals, and stops you swallowing any material or instrument.</p>"
   "<h2 id=\"after\">After the visit, on your way back</h2><ul><li>Numbness lasts a few hours. Don't eat until it goes, so you don't bite your cheek.</li><li>Local anaesthetic doesn't usually stop you driving, but wait a little if you feel dizzy or shaky.</li><li>Mild tenderness when biting is normal for a few days.</li><li>Don't chew on the tooth until the final filling or crown.</li></ul>"
   "<h2 id=\"prices\">Prices</h2>"
   + table(("Treatment", "Price"), (("Check-up with X-ray", "EGP 500"), ("Root canal treatment", "From EGP 3,000"), ("Root canal with a Korean zirconia crown", "From EGP 6,400"), ("Root canal with a German zirconia crown", "From EGP 8,400")))
   + "<p>These are the same prices all our patients pay, and your final price is in writing after the X-ray. " + a("root-canal-cost", "What changes the price?") + "</p>",
  faq=[("Is there an endodontist near Sheikh Zayed?", "Yes. Dr. Momen Gabr at Enhanced Dental Clinic holds an MSc and PhD in endodontics from Ain Shams University. The clinic is at Westgate Business Hub, 1st District, 6th of October, a short drive from Sheikh Zayed."),
       ("Can the root canal be done on the day of the check-up?", "Sometimes, depending on the schedule and the tooth. Tell us on WhatsApp that you are in pain and we will try to book enough time. If it can't be finished that day, we start by stopping the pain."),
       ("A dentist in Zayed says my tooth must come out. What should I do?", "Before an extraction you can ask an endodontist for an opinion. Bring your X-ray. If the root is sound and enough tooth is left it may be saved, and if it can't be, we tell you honestly."),
       ("I started a root canal elsewhere and never finished. Can you complete it?", "Yes, after an examination and a new X-ray. Don't put it off, because a temporary filling is not made to last long."),
       ("Do you see emergencies at night?", "No. We see urgent cases during clinic hours only: Saturday to Thursday, 2 PM to 10 PM.")],
  nxt=[("root-canal-treatment", "Root canal treatment: the full guide"), ("endodontist-6th-of-october", "Endodontist: Dr. Momen Gabr"), ("root-canal-vs-extraction", "Root canal or extraction?"), ("dentist-sheikh-zayed", "Dentist near Sheikh Zayed: directions and hours"), ("dental-implants-sheikh-zayed", "Dental implants for Sheikh Zayed patients")],
  link="Root canal for Sheikh Zayed patients: before you set off"),
  sources=[NHSRC, DAM], related=("dentist-sheikh-zayed", "root-canal-treatment", "endodontist-6th-of-october")),
}

# ---------------------------------------------------------------------- existing pages: lead (the old one moves into the text), blocks before a heading, questions, sources
EDIT = {
 "dental-implants": dict(
  lead="زراعة الأسنان في عيادة إنهانسد في 6 أكتوبر بيعملها د. محمود عاطف، جراح وجه وفكين وحاصل على ماجستير زراعة الأسنان من جامعة MSA. السن الواحدة، زرعة ودعامة وتاج زيركون ألماني، من 12,500 إلى 31,500 جنيه حسب نوع الزرعة. وكل حالة بتبدأ بكشف وأشعة وخطة مكتوبة.",
  old_before="<h2>قبل ما نبدأ</h2>",
  blocks=[("<h2>زراعة ولا كوبري ولا طقم متحرك؟</h2>", "<h2 id=\"immediate-loading\">التحميل الفوري: سن على الزرعة من غير انتظار</h2><p>المعتاد إننا نستنى من 3 لـ 6 شهور قبل التاج، علشان العظم يلتحم بالزرعة. في حالات مناسبة ممكن نركّب سن مؤقت على الزرعة في نفس اليوم أو بعده بأيام.</p><ul><li><b>بيناسب:</b> عظم قوي، وزرعة ثبتت كويس يوم العملية، وعضة مش بتضغط عليها جامد.</li><li><b>مش بيناسب غالبًا:</b> عظم ضعيف، أو ترقيع كبير، أو جز شديد على السنان، أو تدخين كتير.</li></ul><p>القرار النهائي بيتاخد يوم العملية حسب ثبات الزرعة، علشان كده مش بنوعد بيه من الأول.</p>"
   "<h2 id=\"several-teeth\">أكتر من سنة ناقصة؟</h2>" + table(("الحالة", "الحل المعتاد"), (("سنة واحدة", "زرعة وتاج"), ("سنتين أو تلاتة جنب بعض", "غالبًا زرعتين يشيلوا كوبري، مش زرعة لكل سنة دايمًا"), ("معظم الفك أو كله", a("full-mouth-dental-implants", "زراعة الفك بالكامل") + ": تركيبة ثابتة أو طقم مثبّت على زرعات"))))],
  faq=[("سعر زراعة الأسنان شامل الدعامة؟", "أيوه. الأسعار المنشورة للزرعة والتاج شاملة الدعامة، وهي القطعة اللي بتوصل بين الزرعة والتاج. ترقيع العظم، لو احتجته، بيتحسب لوحده ومكتوب في الخطة.")]),
 "root-canal-treatment": dict(
  lead="حشو العصب في عيادة إنهانسد في 6 أكتوبر بيعمله أخصائي علاج الجذور د. مؤمن جبر، الحاصل على الماجستير والدكتوراه من جامعة عين شمس. السعر من 3,000 جنيه حسب السن وعدد القنوات، وغالبًا بيخلص في زيارة واحدة تحت بنج موضعي وبعازل مطاطي.",
  old_before="<h2>علامات محتاجة كشف</h2>",
  blocks=[("<h2>المخاطر والحدود</h2>", "<h2 id=\"rubber-dam\">ليه بنستخدم العازل المطاطي (رابر دام)؟</h2><p>ده غطا مطاطي رفيع بيتحط حوالين السن طول الجلسة، وجمعية أخصائيي علاج الجذور الأمريكية بتعتبره أساسي في حشو العصب. فايدته:</p><ul><li>بيمنع اللعاب والبكتيريا من دخول القنوات بعد ما اتنضفت.</li><li>بيحميك من بلع أي أداة أو مادة تنضيف.</li><li>بيخلي الدكتور شايف السن بوضوح ومكانه ناشف.</li></ul><p>هتقدر تتنفس من مناخيرك وتبلع ريقك عادي. لو عندك حساسية من اللاتكس قول لنا قبل الجلسة.</p>"),
          ("<h2>زيارتك للعيادة</h2>", "<h2 id=\"day-by-day\">بعد حشو العصب يوم بيوم</h2>" + table(("الوقت", "المتوقع", "تعمل إيه"), (("أول كام ساعة", "الشفة والخد منمّلين", "ما تاكلش لحد ما التنميل يروح"), ("أول يومين أو تلاتة", "وجع خفيف مع العض", "مسكّن زي ما الدكتور قال، وامضغ على الناحية التانية"), ("من أسبوع لاتنين", "الإحساس بيرجع طبيعي", "احجز التاج أو الحشو النهائي ومتأجلوش"), ("بعد 6 شهور", "السن شغال عادي", "متابعة، وأشعة نطمن بيها على الجذر لو محتاجة")))
           + "<p>ألم بيزيد بدل ما يقل، أو ورم جديد، أو الحشو المؤقت وقع؟ كلّمنا. " + a("root-canal-retreatment", "ليه حشو العصب ممكن يفشل وإزاي بيتعالج") + "</p>")],
  faq=[], sources=[DAM]),
 "root-canal-retreatment": dict(
  blocks=[("<h2>إعادة الحشو بتتعمل إزاي؟</h2>", "<h2 id=\"missed-canals\">القناة المنسية: سبب مهم لرجوع المشكلة</h2><p>عدد القنوات بيختلف من ضرس للتاني، وبعضها رفيع جدًا ومستخبي. لو قناة ما اتلقتش، البكتيريا بتفضل جواها حتى لو باقي الحشو ممتاز. أشهرها القناة الرابعة في الضرس العلوي الأول.</p><p>في " + '<a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC10478193/" target="_blank" rel="noopener" style="color:var(--gold)">دراسة بالأشعة ثلاثية الأبعاد على 772 سن</a>' + " معمول لها حشو عصب، حوالي 13% كان فيها قناة منسية. والالتهاب عند طرف الجذر كان موجود في حوالي 6 من كل 10 منها، مقابل حوالي 1 من كل 4 في الباقي.</p><p>الأشعة العادية مش دايمًا بتبيّن القناة الزيادة، وساعات الأخصائي بيطلب أشعة ثلاثية الأبعاد قبل ما يقرر.</p>"
            "<h2 id=\"causes\">السبب بيحدد الحل</h2>" + table(("السبب", "إعادة الحشو بتفيد؟"), (("قناة منسية أو ما اتنضفتش لآخرها", "غالبًا أيوه"), ("تسريب من حشو أو طربوش قديم", "غالبًا أيوه، مع طربوش جديد محكم"), ("تسوس جديد وصل للجذر", "حسب الباقي من السن"), ("شرخ طولي في الجذر", "غالبًا لأ، والخلع بيكون أنسب"), ("ألم من لثة أو سن تانية", "مش محتاجة، والعلاج للسبب الحقيقي")))
            + "<p>علشان نقلل احتمال الرجوع: بنشتغل بعازل مطاطي يمنع اللعاب، ونقفل السن بحشو نهائي أو طربوش من غير تأخير.</p>")],
  faq=[("يعني إيه قناة منسية؟", "قناة جوه جذر السن ما اتلقتش أو ما اتنضفتش في حشو العصب الأول، فالبكتيريا فضلت جواها. ده سبب معروف لرجوع الألم أو الالتهاب، وأشهر مكان ليها الضرس العلوي الأول. إعادة الحشو بتدوّر عليها وتنضفها وتقفلها.")],
  sources=[MISSED, DAM]),
 "implant-dentist-6th-of-october": dict(blocks=[], sources=[],
  faq=[("د. محمود عاطف بيعمل تحميل فوري؟", "في الحالات المناسبة أيوه: سن مؤقت على الزرعة من غير انتظار شهور الالتئام. ده بيعتمد على العظم وثبات الزرعة يوم العملية، وبيتقرر بعد الكشف والأشعة."),
       ("ينفع أزرع فك كامل؟", "أيوه لو حالتك مناسبة. ممكن تركيبة ثابتة على 4 لـ 6 زرعات غالبًا، أو طقم متحرك مثبّت على زرعات أقل. العدد والنوع بيتحددوا بعد الأشعة.")]),
 "endodontist-6th-of-october": dict(blocks=[], sources=[DAM],
  swap=("العلاج تحت بنج موضعي: تنظيف القنوات وتشكيلها وتطهيرها وبعدين قفلها.", "العلاج تحت بنج موضعي وبعازل مطاطي (رابر دام) حوالين السن: تنظيف القنوات وتشكيلها وتطهيرها وبعدين قفلها."),
  faq=[("بتستخدموا العازل المطاطي (رابر دام) في حشو العصب؟", "أيوه. بيتحط حوالين السن علشان يمنع اللعاب والبكتيريا من دخول القنوات، ويحميك من بلع أي أداة أو مادة.")]),
 "dental-implant-cost": dict(sources=[],
  blocks=[("<h2>التكلفة الكاملة لسن واحدة (زرعة + تاج)</h2>", "<p id=\"abutment\"><b>السعر شامل الدعامة:</b> الدعامة هي القطعة اللي بتوصل بين الزرعة والتاج، وساعات بتتحسب لوحدها. أسعارنا المنشورة شاملاها.</p>")],
  faq=[("سعر الزرعة شامل الدعامة (Abutment)؟", "أيوه. أسعار الزرعة والتاج المنشورة في إنهانسد شاملة الدعامة. اسأل السؤال ده في أي عيادة قبل ما تقارن الأسعار.")]),
 "dental-prices": dict(blocks=[], sources=[], keep_date=True,
  faq=[("أسعار الزراعة شاملة الدعامة؟", "أيوه، أسعار الزرعة والتاج المنشورة شاملة الدعامة. السن الواحدة بزرعة وتاج زيركون ألماني من 12,500 جنيه.")]),
 "en/dental-implants": dict(
  lead="Dental implants at Enhanced Dental Clinic in 6th of October are placed by Dr. Mahmoud Atef, maxillofacial surgeon with a master&#x27;s in implantology from MSA University. One tooth, with the implant, abutment and German zirconia crown, is EGP 12,500 to 31,500 depending on the implant. Every case starts with an examination, X-ray and written plan.",
  old_before="<h2>Before we start</h2>",
  blocks=[("<h2>Implant, bridge or removable denture?</h2>", "<h2 id=\"immediate-loading\">Immediate loading: a tooth on the implant without the wait</h2><p>We normally wait 3 to 6 months before the crown, so the bone can join with the implant. In suitable cases a temporary tooth can go on the same day or within days.</p><ul><li><b>Suits:</b> strong bone, an implant that grips well on the day, and a bite that doesn't press hard on it.</li><li><b>Usually doesn't suit:</b> weak bone, a large graft, heavy grinding or heavy smoking.</li></ul><p>The final decision is made during surgery, by how firmly the implant holds. That is why we don't promise it in advance.</p>"
   "<h2 id=\"several-teeth\">Missing more than one tooth?</h2>" + table(("Your case", "The usual solution"), (("One tooth", "One implant and a crown"), ("Two or three side by side", "Often two implants carrying a bridge, not always one per tooth"), ("Most or all of a jaw", a("full-mouth-dental-implants", "Full-mouth implants") + ": fixed teeth or a denture held by implants"))))],
  faq=[("Does the implant price include the abutment?", "Yes. Our published implant and crown prices include the abutment, the part that connects the implant to the crown. A bone graft, if you need one, is priced separately and written in your plan.")]),
 "en/root-canal-treatment": dict(
  lead="Root canal treatment at Enhanced Dental Clinic in 6th of October is done by our endodontist, Dr. Momen Gabr, who holds an MSc and PhD from Ain Shams University. It starts from EGP 3,000 depending on the tooth and number of canals, and is usually finished in one visit, under local anaesthetic and with a rubber dam.",
  old_before="<h2>Signs to check</h2>",
  blocks=[("<h2>Risks and limitations</h2>", "<h2 id=\"rubber-dam\">Why we use a rubber dam</h2><p>This is a thin rubber sheet placed around the tooth for the whole visit. The American Association of Endodontists calls it the standard of care for root canal treatment. It:</p><ul><li>keeps saliva and bacteria out of the canals once they are clean,</li><li>stops you swallowing an instrument or cleaning liquid,</li><li>keeps the tooth dry and easy for the dentist to see.</li></ul><p>You can breathe through your nose and swallow normally. If you have a latex allergy, tell us before the visit.</p>"),
          ("<h2>Visiting the clinic</h2>", "<h2 id=\"day-by-day\">Day by day after a root canal</h2>" + table(("When", "What to expect", "What to do"), (("First few hours", "Numb lip and cheek", "Don't eat until the numbness goes"), ("First two or three days", "Mild soreness when biting", "Painkillers as advised, and chew on the other side"), ("One to two weeks", "The tooth feels normal again", "Have the crown or final filling, and don't put it off"), ("After 6 months", "The tooth works normally", "A check-up, with an X-ray of the root if needed")))
           + "<p>Pain that grows instead of easing, new swelling, or a temporary filling that falls out? Contact us. " + a("root-canal-retreatment", "Why a root canal can fail, and how it is treated") + "</p>")],
  faq=[], sources=[DAM]),
 "en/root-canal-retreatment": dict(
  blocks=[("<h2>How retreatment is done</h2>", "<h2 id=\"missed-canals\">Missed canals: a common reason it comes back</h2><p>The number of canals differs from tooth to tooth, and some are very fine and hidden. If one is not found, bacteria stay inside it even when the rest of the filling is excellent. The best known is the fourth canal in the upper first molar.</p><p>In a " + '<a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC10478193/" target="_blank" rel="noopener" style="color:var(--gold)">3D-scan study of 772 root-treated teeth</a>' + ", about 13% had a missed canal. Around 6 in 10 of those showed inflammation at the root tip, compared with about 1 in 4 of the others.</p><p>An ordinary X-ray doesn't always show the extra canal, and the endodontist sometimes asks for a 3D scan before deciding.</p>"
            "<h2 id=\"causes\">The cause decides the treatment</h2>" + table(("Cause", "Does retreatment help?"), (("A canal missed or not cleaned to the end", "Usually yes"), ("Leakage from an old filling or crown", "Usually yes, with a new well-sealed crown"), ("New decay that reached the root", "Depends on how much tooth is left"), ("A vertical crack in the root", "Usually no; extraction is often better"), ("Pain from the gum or another tooth", "Not needed; we treat the real cause")))
            + "<p>To lower the chance of it returning, we work with a rubber dam that keeps saliva out, and seal the tooth with a final filling or crown without delay.</p>")],
  faq=[("What is a missed canal?", "A canal inside the root that was not found or cleaned in the first root canal, so bacteria stayed in it. It is a known reason for pain or infection to return, most often in the upper first molar. Retreatment looks for it, cleans it and seals it.")],
  sources=[MISSED, DAM]),
 "en/implant-dentist-6th-of-october": dict(blocks=[], sources=[],
  faq=[("Does Dr. Mahmoud Atef offer immediate loading?", "In suitable cases, yes: a temporary tooth on the implant without waiting months for healing. It depends on the bone and how firmly the implant holds on the day, and is decided after the examination and X-ray."),
       ("Can a whole jaw be replaced with implants?", "Yes, if your case suits it. The options are fixed teeth on usually 4 to 6 implants, or a removable denture held by fewer. The number and type are decided after the X-ray.")]),
 "en/endodontist-6th-of-october": dict(blocks=[], sources=[DAM],
  faq=[("Do you use a rubber dam for root canals?", "Yes. It is placed around the tooth to keep saliva and bacteria out of the canals, and to stop you swallowing an instrument or liquid.")]),
 "en/dental-implant-cost": dict(sources=[],
  blocks=[("<h2>Total cost for one tooth (implant + crown)</h2>", "<p id=\"abutment\"><b>The abutment is included:</b> it is the part that connects the implant to the crown, and it is sometimes charged separately. Our published prices include it.</p>")],
  faq=[("Does the implant price include the abutment?", "Yes. Enhanced's published implant and crown prices include the abutment. Ask any clinic this before you compare prices.")]),
 "en/dental-prices": dict(blocks=[], sources=[], keep_date=True,
  faq=[("Do implant prices include the abutment?", "Yes, our published implant and crown prices include the abutment. One tooth with an implant and German zirconia crown is from EGP 12,500.")]),
}


def add_faq(s, items, what):
    m = re.search(r'<script type="application/ld\+json">((?:(?!</script>).)*"FAQPage".*?)</script>', s, re.S); r.must(m, f"{what}: FAQ data not found")
    d = json.loads(m[1]); node = next((n for n in d.get("@graph", [d]) if n.get("@type") == "FAQPage"), None); r.must(node, f"{what}: FAQ node not found")
    node["mainEntity"] += [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in items]
    s = s.replace(m[1], json.dumps(d, ensure_ascii=False)); r.must(s.count('<div class="faq">') == 1, f"{what}: question list not found")
    i = s.index('<div class="faq">'); j = s.index("</div>", i)
    return s[:j] + "".join(f"<details><summary>{html.escape(q, quote=False)}</summary><p>{html.escape(t, quote=False)}</p></details>" for q, t in items) + s[j:]


# the new pages first, because the edited pages link to them
for slug, p in NEW.items():
    for q in NEW: (r.root / f"{q}.html").touch(); (r.root / f"en/{q}.html").touch()  # they link to each other
for slug, p in NEW.items():
    for pre, key in (("", "ar"), ("en/", "en")):
        r.page(pre, slug, dict(p[key], date=DATE[pre], sources=p["sources"], image=p["image"], aside_from=p["aside_from"]))
        if slug == "full-mouth-dental-implants":  # four columns have to fit a phone
            s = r.read(f"{pre}{slug}.html"); r.write(f"{pre}{slug}.html", s.replace("</head>", "<style>#cost+p+.table-wrap :is(th,td){padding:12px 4px}</style></head>", 1))
        r.link(pre, slug, p[key]["link"], p["related"])
    r.register(slug, p["llms_after"], [("en/", p["en"]["h1"], p["en"]["desc"]), ("", p["ar"]["h1"], p["ar"]["desc"])])

for page, e in EDIT.items():
    path = f"{page}.html"; pre = "en/" if page.startswith("en/") else ""; s = r.read(path)
    if MARK in s: continue
    if "lead" in e:
        m = re.search(r'(?<=</h1>)<p class="lead">(.*?)</p>', s, re.S); r.must(m, f"{path}: lead not found"); s = s.replace(m[0], f'<p class="lead">{e["lead"]}</p>', 1)
        r.must(s.count(e["old_before"]) == 1, f"{path}: {e['old_before']} not found"); s = s.replace(e["old_before"], f"<p>{m[1]}</p>{e['old_before']}")
    if "swap" in e: r.must(s.count(e["swap"][0]) == 1, f"{path}: treatment line not found"); s = s.replace(*e["swap"])
    for anchor, block in e.get("blocks", []): r.must(s.count(anchor) == 1, f"{path}: {anchor} not found"); s = s.replace(anchor, block + anchor)
    if e.get("faq"): s = add_faq(s, e["faq"], path)
    if e.get("sources"):
        i = s.index(f"<h2>{UI[pre]['src']}</h2>"); j = s.index("</ul>", i)
        s = s[:j] + "".join(f'<li><a href="{h}" target="_blank" rel="noopener">{html.escape(t, quote=False)}</a></li>' for h, t in e["sources"] if h not in s[i:j]) + s[j:]
    if not e.get("keep_date"):  # the price list keeps its "prices updated" date
        s = r.sub1(r'<time datetime="[^"]*">([^<]*?)\d+ \S+ 20\d\d</time>', f'<time datetime="{r.day}">{UI[pre]["updated"]}{DATE[pre]}</time>', s, path + " date") if "<time datetime" in s else s
        s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{r.day}"', s, count=1)
    for cls, css in CSS.items():
        if f'class="{cls}"' in s and f".{cls}{{" not in s: s = s.replace("</head>", css + "</head>", 1)
    end = next((h for h in (f"<h2>{UI[pre]['src']}</h2>", '<div class="faq">') if h in s), None); r.must(end, f"{path}: no place for the marker")
    r.write(path, s.replace(end, MARK + end, 1))  # inside the text, which new pages built from this template replace
print(f"implant-endo: {len(NEW)} new page pairs, {len(EDIT)} pages strengthened")

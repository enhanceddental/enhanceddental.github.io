#!/usr/bin/env python3
"""Five patient guides (AR + EN) for the root canal and implant clusters:
endodontist in 6th of October, root canal retreatment, root canal vs extraction,
implant vs bridge vs denture, bone grafting and CBCT before implants."""
import os, re, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import artgen_lib as L

L.DATE = "2026-12-03"
L.UI["en"]["updated"] = "Last updated: 3 December 2026"
L.UI["ar"]["updated"] = "آخر تحديث: 3 ديسمبر 2026"

def who(en, ar):
    return ('<p><a href="doctors.html" style="color:var(--gold)">Who treats you: %s</a></p>' % en,
            '<p><a href="doctors.html" style="color:var(--gold)">مين بيعالجك: %s</a></p>' % ar)
MOMEN = who("Dr. Momen Gabr, endodontist (MSc and PhD, Ain Shams University; lecturer of endodontics)",
            "د. مؤمن جبر، أخصائي علاج الجذور (ماجستير ودكتوراه من جامعة عين شمس، ومدرّس علاج الجذور)")
IMP = who("Dr. Mahmoud Atef, oral surgeon &amp; implantologist", "د. محمود عاطف، جراح فم وأخصائي زراعة الأسنان")

AAE_RCT = ("https://www.aae.org/patients/root-canal-treatment/what-is-a-root-canal/", "American Association of Endodontists – What is a root canal?")
AAE_RETX = ("https://www.aae.org/patients/root-canal-treatment/endodontic-retreatment/", "American Association of Endodontists – Endodontic retreatment")
NHS_RCT = ("https://www.nhs.uk/conditions/root-canal-treatment/", "NHS – Root canal treatment")
AAOMS_IMP = ("https://myoms.org/what-we-do/dental-implant-surgery/", "AAOMS – Dental implant surgery")

ARTICLES = {
 "endodontist-6th-of-october": {"parent": "root-canal-treatment",
  "en": {"title": "Endodontist in 6th of October: Specialist Root Canal Care",
   "seo_title": "Endodontist in 6th of October | Dr. Momen Gabr – Enhanced",
   "desc": "Endodontist in 6th of October near Sheikh Zayed: Dr. Momen Gabr (MSc & PhD, Ain Shams) treats root canals, retreatment and complex canals at Enhanced.",
   "parent_name": "Root Canal Treatment", "more": "More about root canal treatment",
   "lead": "In short: an endodontist is a dentist who completed further specialist training in the inside of the tooth, the pulp and root canals. At Enhanced Dental Clinic in 6th of October, root canal treatment, retreatment and complex canals are handled by our endodontist, Dr. Momen Gabr.",
   "img": "root-canal-tooth-model",
   "body": MOMEN[0] + """<h2>What does an endodontist do?</h2><p>Endodontics is the dental specialty that deals with the pulp (the nerve and blood vessels inside the tooth) and the tissues around the root tip. An endodontist diagnoses tooth pain that is hard to pin down, treats inflamed or infected pulp, redoes root canals that have not healed, and manages teeth with curved, narrow or blocked canals.</p>
<h2>When is it worth seeing an endodontist?</h2><ul><li>Lingering pain with hot or cold, or pain that wakes you at night.</li><li>A tooth that was root-treated before and is painful or swollen again.</li><li>Molars with several or curved canals.</li><li>A cracked or knocked tooth where saving the root matters.</li><li>Pain where it is not clear which tooth is the cause.</li></ul>
<h2>How root canal care works at Enhanced</h2><ol><li>Examination and X-ray to confirm which tooth is involved and whether it can be saved.</li><li>A written plan with the number of visits and the price before you start.</li><li>Treatment under local anaesthesia: cleaning, shaping and disinfecting the canals, then sealing them.</li><li>Restoring the tooth, often with a <a href="dental-crowns.html">crown</a> for back teeth.</li></ol>
<h2>Dr. Momen Gabr</h2><p>Dr. Momen Gabr holds an MSc and a PhD in endodontics from Ain Shams University and is a lecturer of endodontics. He treats root canal and retreatment cases at our clinic in Westgate Business Hub, 1st District, 6th of October, close to Sheikh Zayed.</p>
<h2>At a glance</h2><ul><li>Root canal treatment from EGP 3,000; the final price depends on the tooth and number of canals and is given in writing after the X-ray.</li><li>Many teeth are finished in one visit; complex cases or retreatment can take two or more.</li><li>Open Saturday to Thursday, 2 PM to 10 PM, with a 24/7 emergency line on <a href="tel:+201033522085" style="color:var(--gold)"><span class="ltr">010 33522085</span></a>.</li></ul>""",
   "faqs": [("Is an endodontist the same as a dentist?", "An endodontist is a dentist who completed additional specialist training in root canal treatment and the inside of the tooth."),
            ("Who does root canals at Enhanced Dental Clinic?", "Root canals at Enhanced are done by Dr. Momen Gabr, endodontist, who holds an MSc and a PhD from Ain Shams University and is a lecturer of endodontics."),
            ("Do I need a referral?", "No. You can book directly on WhatsApp or by phone. If another dentist has started treatment, bring any X-rays you have."),
            ("Can an endodontist save a tooth I was told to extract?", "Sometimes. It depends on how much healthy tooth remains, the bone around the root and any cracks. The examination and X-ray show whether saving it is realistic."),
            ("Is it close to Sheikh Zayed?", "Yes. The clinic is at Westgate Business Hub, 1st District, 6th of October, a short drive from Sheikh Zayed.")],
   "read_next": [("root-canal-treatment.html", "Root canal treatment"), ("root-canal-retreatment.html", "Root canal retreatment"), ("root-canal-vs-extraction.html", "Root canal or extraction?"), ("root-canal-cost.html", "Root canal cost"), ("does-root-canal-hurt.html", "Does a root canal hurt?")],
   "sources": [AAE_RCT, NHS_RCT]},
  "ar": {"title": "أخصائي علاج جذور في 6 أكتوبر",
   "seo_title": "أخصائي علاج عصب وجذور في 6 أكتوبر | د. مؤمن جبر – إنهانسد",
   "desc": "أخصائي علاج جذور في 6 أكتوبر قريب من الشيخ زايد: د. مؤمن جبر (ماجستير ودكتوراه عين شمس) بيعمل حشو العصب وإعادة الحشو والقنوات الصعبة في إنهانسد.",
   "parent_name": "حشو العصب", "more": "اعرف أكتر عن حشو العصب",
   "lead": "باختصار: أخصائي علاج الجذور (Endodontist) هو طبيب أسنان كمّل تخصص في جوه السن، يعني العصب وقنوات الجذور. في عيادة إنهانسد في 6 أكتوبر، حشو العصب وإعادة الحشو والحالات الصعبة بيعملها أخصائي علاج الجذور د. مؤمن جبر.",
   "img": "root-canal-tooth-model",
   "body": MOMEN[1] + """<h2>أخصائي علاج الجذور بيعمل إيه؟</h2><p>علاج الجذور هو التخصص اللي بيتعامل مع عصب السن (الأعصاب والأوعية الدموية جوه السن) والأنسجة حوالين طرف الجذر. الأخصائي بيشخّص الألم اللي مش واضح مصدره، ويعالج العصب الملتهب أو الملوّث، ويعيد حشو العصب اللي ما اتعالجش كويس، ويتعامل مع القنوات المنحنية أو الضيقة أو المسدودة.</p>
<h2>إمتى يفرق معاك تروح لأخصائي؟</h2><ul><li>ألم مع السخن أو الساقع بيفضل شوية، أو ألم بيصحّيك بالليل.</li><li>سن متحشي عصب قبل كده ورجع يوجعك أو ورم.</li><li>ضروس فيها قنوات كتير أو منحنية.</li><li>سن مكسور أو اتخبط والحفاظ على الجذر مهم.</li><li>ألم مش واضح من أنهي سن.</li></ul>
<h2>إزاي بنشتغل في إنهانسد</h2><ol><li>كشف وأشعة عشان نعرف السن المسؤول وهل ينفع ننقذه.</li><li>خطة مكتوبة فيها عدد الجلسات والسعر قبل ما تبدأ.</li><li>العلاج تحت بنج موضعي: تنظيف القنوات وتشكيلها وتطهيرها وبعدين قفلها.</li><li>ترميم السن، وغالبًا <a href="dental-crowns.html">طربوش</a> للضروس الخلفية.</li></ol>
<h2>د. مؤمن جبر</h2><p>د. مؤمن جبر حاصل على ماجستير ودكتوراه في علاج الجذور من جامعة عين شمس، ومدرّس علاج الجذور. بيعالج حالات حشو العصب وإعادة الحشو في عيادتنا في ويست جيت بيزنس هب، الحي الأول، 6 أكتوبر، قريب من الشيخ زايد.</p>
<h2>باختصار</h2><ul><li>حشو العصب من 3,000 جنيه، والسعر النهائي بيعتمد على السن وعدد القنوات وبتاخده مكتوب بعد الأشعة.</li><li>سنان كتير بتخلص في جلسة واحدة، والحالات الصعبة أو إعادة الحشو ممكن تاخد جلستين أو أكتر.</li><li>مفتوحين من السبت للخميس من 2 لـ 10 مساءً، وخط طوارئ 24 ساعة على <a href="tel:+201033522085" style="color:var(--gold)"><span class="ltr">010 33522085</span></a>.</li></ul>""",
   "faqs": [("هو أخصائي علاج الجذور زي دكتور الأسنان العادي؟", "أخصائي علاج الجذور طبيب أسنان كمّل تدريب تخصصي إضافي في حشو العصب وجوه السن."),
            ("مين بيعمل حشو العصب في عيادة إنهانسد؟", "حشو العصب في إنهانسد بيعمله د. مؤمن جبر، أخصائي علاج الجذور، حاصل على ماجستير ودكتوراه من جامعة عين شمس ومدرّس علاج الجذور."),
            ("محتاج تحويل من دكتور تاني؟", "لا. تقدر تحجز على طول على واتساب أو بالتليفون، ولو دكتور تاني بدأ معاك هات أي أشعة عندك."),
            ("ينفع أخصائي الجذور ينقذ سن قالولي أخلعه؟", "أحيانًا. ده بيعتمد على الجزء السليم من السن والعظم حوالين الجذر ووجود شروخ، والكشف والأشعة بيوضحوا لو إنقاذه ممكن."),
            ("العيادة قريبة من الشيخ زايد؟", "أيوه، العيادة في ويست جيت بيزنس هب، الحي الأول، 6 أكتوبر، على مسافة قصيرة بالعربية من الشيخ زايد.")],
   "read_next": [("root-canal-treatment.html", "حشو العصب"), ("root-canal-retreatment.html", "إعادة حشو العصب"), ("root-canal-vs-extraction.html", "حشو عصب ولا خلع؟"), ("root-canal-cost.html", "سعر حشو العصب"), ("does-root-canal-hurt.html", "هل حشو العصب بيوجع؟")],
   "sources": [AAE_RCT, NHS_RCT]}},

 "root-canal-retreatment": {"parent": "root-canal-treatment",
  "en": {"title": "Root Canal Retreatment: When an Old Root Canal Hurts Again",
   "seo_title": "Root Canal Retreatment in 6th of October | Enhanced",
   "desc": "Pain or swelling around a tooth that already had a root canal? How root canal retreatment works, how many visits it takes, and when it is the right choice.",
   "parent_name": "Root Canal Treatment", "more": "More about root canal treatment",
   "lead": "In short: a root-treated tooth can become painful or infected again months or years later, for example if a canal was missed, the seal leaked or new decay reached the filling. Retreatment means reopening the tooth, removing the old filling material, cleaning and disinfecting the canals again, and resealing them.",
   "img": "root-canal-tooth-model",
   "body": MOMEN[0] + """<h2>Signs an old root canal may need attention</h2><ul><li>Pain when biting on a tooth that was root-treated before.</li><li>Swelling, a gum boil or a bad taste near that tooth.</li><li>A dark area at the root tip on a new X-ray, sometimes with no pain at all.</li><li>The crown or filling on top is broken or leaking.</li></ul>
<h2>Why a root canal can fail</h2><ul><li>An extra or narrow canal that was not found or fully cleaned.</li><li>The seal at the top leaked because the final filling or crown was delayed or broke.</li><li>New decay reached the root filling.</li><li>A crack in the root (in this case retreatment may not help).</li></ul>
<h2>How retreatment is done</h2><ol><li>Examination and X-ray to judge whether the tooth can be saved.</li><li>Under local anaesthesia, the crown or filling is opened and the old root filling is removed.</li><li>The canals are cleaned, shaped and disinfected again, looking for any missed canal.</li><li>The canals are resealed and the tooth is restored, often with a new crown.</li></ol><p>Retreatment usually takes longer than a first root canal and often two visits or more, so the canals can be disinfected properly.</p>
<h2>Retreatment or extraction?</h2><p>If the root is sound and there is enough tooth to restore, retreatment keeps your own tooth. If the root is cracked or too little tooth is left, extraction and replacement with an <a href="dental-implants.html">implant</a> or bridge may be the better plan. We explain both options and costs in writing before you decide.</p>""",
   "faqs": [("How long does root canal retreatment take?", "It is usually longer than a first root canal and often needs two visits or more. You get the expected number of visits after the X-ray."),
            ("Is retreatment painful?", "It is done under local anaesthesia. Some tenderness when biting for a few days afterwards is common."),
            ("How much does retreatment cost?", "It depends on the tooth, the number of canals and how difficult the old filling is to remove. You get the price in writing after the examination and X-ray, before starting."),
            ("Can every failed root canal be retreated?", "No. A cracked root or a tooth with too little structure left may not be saveable, and then extraction and replacement are discussed."),
            ("Who does retreatment at Enhanced?", "Retreatment is done by our endodontist, Dr. Momen Gabr (MSc and PhD, Ain Shams University).")],
   "read_next": [("endodontist-6th-of-october.html", "Endodontist in 6th of October"), ("root-canal-treatment.html", "Root canal treatment"), ("root-canal-vs-extraction.html", "Root canal or extraction?"), ("dental-crowns.html", "Crowns after a root canal")],
   "sources": [AAE_RETX, NHS_RCT]},
  "ar": {"title": "إعادة حشو العصب: لما السن المتحشي يرجع يوجع",
   "seo_title": "إعادة حشو العصب في 6 أكتوبر | عيادة إنهانسد",
   "desc": "ألم أو ورم في سن متحشي عصب قبل كده؟ إزاي بتتعمل إعادة حشو العصب، بتاخد كام جلسة، وإمتى تكون هي الاختيار الصح.",
   "parent_name": "حشو العصب", "more": "اعرف أكتر عن حشو العصب",
   "lead": "باختصار: السن المتحشي عصب ممكن يرجع يوجع أو يلتهب بعد شهور أو سنين، مثلًا لو فيه قناة ما اتنضفتش، أو القفلة سرّبت، أو تسوس جديد وصل للحشو. إعادة الحشو معناها نفتح السن ونشيل الحشو القديم وننضف القنوات ونطهرها تاني ونقفلها من جديد.",
   "img": "root-canal-tooth-model",
   "body": MOMEN[1] + """<h2>علامات إن الحشو القديم محتاج يتراجع</h2><ul><li>ألم لما تعض على سن متحشي عصب قبل كده.</li><li>ورم أو خُرّاج في اللثة أو طعم وحش جنب السن.</li><li>منطقة غامقة عند طرف الجذر في أشعة جديدة، أحيانًا من غير أي ألم.</li><li>الطربوش أو الحشو اللي فوق مكسور أو بيسرّب.</li></ul>
<h2>ليه حشو العصب ممكن يفشل؟</h2><ul><li>قناة زيادة أو ضيقة ما اتلقتش أو ما اتنضفتش كويس.</li><li>القفلة من فوق سرّبت عشان الحشو النهائي أو الطربوش اتأخر أو اتكسر.</li><li>تسوس جديد وصل لحشو الجذر.</li><li>شرخ في الجذر (وفي الحالة دي إعادة الحشو ممكن ما تفيدش).</li></ul>
<h2>إعادة الحشو بتتعمل إزاي؟</h2><ol><li>كشف وأشعة عشان نعرف لو السن ينفع يتنقذ.</li><li>تحت بنج موضعي بنفتح الطربوش أو الحشو ونشيل حشو الجذر القديم.</li><li>بننضف القنوات ونشكلها ونطهرها تاني وبندوّر على أي قناة متسابة.</li><li>بنقفل القنوات ونرمم السن، وغالبًا بطربوش جديد.</li></ol><p>إعادة الحشو عادة بتاخد وقت أطول من أول مرة، وغالبًا جلستين أو أكتر عشان التطهير يبقى كويس.</p>
<h2>إعادة حشو ولا خلع؟</h2><p>لو الجذر سليم وفيه جزء كفاية من السن يترمم، إعادة الحشو بتحافظ على سنك. لو الجذر مشروخ أو السن فاضل منه جزء صغير، الخلع والتعويض <a href="dental-implants.html">بزرعة</a> أو كوبري ممكن يكون أحسن. بنشرحلك الاختيارين والتكلفة مكتوبة قبل ما تقرر.</p>""",
   "faqs": [("إعادة حشو العصب بتاخد قد إيه؟", "عادة أطول من أول حشو عصب وغالبًا جلستين أو أكتر، وبتعرف عدد الجلسات المتوقع بعد الأشعة."),
            ("إعادة الحشو بتوجع؟", "بتتعمل تحت بنج موضعي، وشوية ألم مع العض لكام يوم بعدها شيء طبيعي."),
            ("سعر إعادة حشو العصب كام؟", "بيعتمد على السن وعدد القنوات وصعوبة شيل الحشو القديم، وبتاخد السعر مكتوب بعد الكشف والأشعة قبل ما تبدأ."),
            ("أي حشو عصب فشل ينفع يتعاد؟", "لا. الجذر المشروخ أو السن اللي فاضل منه جزء قليل ممكن ما ينفعش يتنقذ، وساعتها بنتكلم في الخلع والتعويض."),
            ("مين بيعمل إعادة الحشو في إنهانسد؟", "إعادة الحشو بيعملها أخصائي علاج الجذور د. مؤمن جبر (ماجستير ودكتوراه جامعة عين شمس).")],
   "read_next": [("endodontist-6th-of-october.html", "أخصائي علاج جذور في 6 أكتوبر"), ("root-canal-treatment.html", "حشو العصب"), ("root-canal-vs-extraction.html", "حشو عصب ولا خلع؟"), ("dental-crowns.html", "الطربوش بعد حشو العصب")],
   "sources": [AAE_RETX, NHS_RCT]}},

 "root-canal-vs-extraction": {"parent": "root-canal-treatment",
  "en": {"title": "Root Canal or Extraction? How to Decide",
   "seo_title": "Root Canal or Extraction? How to Decide | Enhanced Dental",
   "desc": "Should you save the tooth with a root canal or extract it? What decides it, what each option involves, and the cost of replacing a missing tooth later.",
   "parent_name": "Root Canal Treatment", "more": "More about root canal treatment",
   "lead": "In short: when a tooth can be restored, a root canal is usually the better choice because you keep your own tooth. Extraction makes sense when the tooth is cracked into the root, has too little structure left, or has advanced gum disease. Either way, a gap left after extraction usually needs replacing.",
   "img": "root-canal-tooth-model",
   "body": MOMEN[0] + """<h2>What decides it</h2><ul><li>How much healthy tooth remains above the gum to hold a filling or crown.</li><li>Whether the root is cracked.</li><li>The bone and gum support around the tooth.</li><li>Whether the tooth matters for chewing or for your smile.</li></ul>
<h2>Saving the tooth with a root canal</h2><ul><li>Keeps your natural tooth, bite and bone.</li><li>Usually one or two visits, then a filling or <a href="dental-crowns.html">crown</a>.</li><li>A back tooth usually needs a crown afterwards, which is part of the total cost.</li></ul>
<h2>Extracting the tooth</h2><ul><li>Faster on the day, but it leaves a gap.</li><li>Neighbouring teeth can drift and the opposite tooth can over-erupt over time.</li><li>Replacing the tooth with an <a href="dental-implants.html">implant</a> or bridge later usually costs more and takes longer than saving it.</li></ul>
<h2>How we help you decide</h2><p>After the examination and X-ray, we explain whether the tooth can be saved, the realistic outlook, and the written cost of each path, including what replacing the tooth would involve. The choice is yours.</p>""",
   "faqs": [("Is it cheaper to pull the tooth?", "On the day, yes. But replacing a missing tooth with an implant or bridge later usually costs more than a root canal and crown."),
            ("When is extraction the better option?", "When the root is cracked, too little tooth is left to restore, or the support around it is too weak."),
            ("Can I leave the gap after extraction?", "You can, but over time nearby teeth may shift and chewing can become uneven, so most gaps are best replaced."),
            ("Who makes the decision?", "You do. We explain the findings, outlook and written costs of both options so you can choose.")],
   "read_next": [("root-canal-treatment.html", "Root canal treatment"), ("endodontist-6th-of-october.html", "Endodontist in 6th of October"), ("implant-vs-bridge-vs-denture.html", "Implant, bridge or denture?"), ("extractions-wisdom-teeth.html", "Extractions")],
   "sources": [AAE_RCT, NHS_RCT]},
  "ar": {"title": "حشو عصب ولا خلع؟ إزاي تختار",
   "seo_title": "حشو عصب ولا خلع السن؟ إزاي تختار | إنهانسد",
   "desc": "تنقذ السن بحشو عصب ولا تخلعه؟ إيه اللي بيحدد القرار، كل اختيار فيه إيه، وتكلفة تعويض السن بعد الخلع.",
   "parent_name": "حشو العصب", "more": "اعرف أكتر عن حشو العصب",
   "lead": "باختصار: لو السن ينفع يترمم، حشو العصب غالبًا الاختيار الأحسن لأنك بتحافظ على سنك. الخلع بيبقى منطقي لو السن مشروخ لحد الجذر، أو فاضل منه جزء قليل، أو فيه مرض لثة متقدم. وفي الحالتين، المكان الفاضي بعد الخلع غالبًا محتاج يتعوض.",
   "img": "root-canal-tooth-model",
   "body": MOMEN[1] + """<h2>إيه اللي بيحدد القرار</h2><ul><li>قد إيه فاضل من السن السليم فوق اللثة يشيل حشو أو طربوش.</li><li>هل الجذر مشروخ.</li><li>العظم واللثة حوالين السن.</li><li>أهمية السن في المضغ أو في شكل الابتسامة.</li></ul>
<h2>إنقاذ السن بحشو العصب</h2><ul><li>بتحافظ على سنك الطبيعي والعضة والعظم.</li><li>غالبًا جلسة أو اتنين، وبعدها حشو أو <a href="dental-crowns.html">طربوش</a>.</li><li>الضرس الخلفي غالبًا محتاج طربوش بعدها، وده جزء من التكلفة الكلية.</li></ul>
<h2>خلع السن</h2><ul><li>أسرع في نفس اليوم، بس بيسيب مكان فاضي.</li><li>السنان اللي جنبه ممكن تميل، والسن اللي قصاده ممكن ينزل مع الوقت.</li><li>تعويض السن <a href="dental-implants.html">بزرعة</a> أو كوبري بعدين غالبًا بيتكلف أكتر وبياخد وقت أطول من إنقاذه.</li></ul>
<h2>بنساعدك تقرر إزاي</h2><p>بعد الكشف والأشعة بنقولك لو السن ينفع يتنقذ، والتوقع الواقعي، والتكلفة المكتوبة لكل طريق، بما فيها تعويض السن لو اتخلع. والقرار في الآخر قرارك.</p>""",
   "faqs": [("الخلع أرخص؟", "في نفس اليوم أيوه، بس تعويض السن بزرعة أو كوبري بعدين غالبًا بيتكلف أكتر من حشو العصب والطربوش."),
            ("إمتى الخلع يبقى الأحسن؟", "لما الجذر يكون مشروخ، أو السن فاضل منه جزء قليل ما ينفعش يترمم، أو الدعامة حواليه ضعيفة."),
            ("ينفع أسيب المكان فاضي بعد الخلع؟", "ينفع، بس مع الوقت السنان اللي جنبه ممكن تتحرك والمضغ يبقى غير متوازن، فالأفضل غالبًا تعويضه."),
            ("مين اللي بياخد القرار؟", "إنت. بنشرحلك اللي لقيناه والتوقع والتكلفة المكتوبة للاختيارين وإنت تختار.")],
   "read_next": [("root-canal-treatment.html", "حشو العصب"), ("endodontist-6th-of-october.html", "أخصائي علاج جذور في 6 أكتوبر"), ("implant-vs-bridge-vs-denture.html", "زرعة ولا كوبري ولا طقم؟"), ("extractions-wisdom-teeth.html", "خلع الأسنان")],
   "sources": [AAE_RCT, NHS_RCT]}},

 "implant-vs-bridge-vs-denture": {"parent": "dental-implants",
  "en": {"title": "Implant, Bridge or Denture? Replacing a Missing Tooth",
   "seo_title": "Implant vs Bridge vs Denture: Which Fits You? | Enhanced",
   "desc": "Dental implant, bridge or denture: how each replaces missing teeth, what affects the choice, and how long each takes, at our 6th of October clinic.",
   "parent_name": "Dental Implants", "more": "More about dental implants",
   "lead": "In short: an implant replaces the root and the tooth without touching the neighbouring teeth; a bridge is fixed to the teeth on either side; a denture is removable and often the simplest way to replace several teeth. The right choice depends on your bone, gums, neighbouring teeth, health and budget.",
   "img": "dental-implant-model",
   "body": IMP[0] + """<h2>Dental implant</h2><ul><li>A titanium post placed in the jawbone, then a crown on top.</li><li>Does not involve preparing the neighbouring teeth.</li><li>Needs enough healthy bone; sometimes a <a href="bone-grafting-for-implants.html">bone graft</a> first.</li><li>Takes the longest, usually a few months from placement to the final crown.</li></ul>
<h2>Bridge</h2><ul><li>A false tooth held by crowns on the teeth either side of the gap.</li><li>Fixed and usually finished in a few weeks, without surgery.</li><li>The neighbouring teeth are shaped for crowns, which suits best when they already need them.</li></ul>
<h2>Denture</h2><ul><li>A removable plate replacing one, several or all teeth.</li><li>Usually the most affordable and needs no surgery.</li><li>Less stable when chewing; some people find it takes time to get used to.</li></ul>
<h2>What affects the choice</h2><ul><li>Bone and gum health where the tooth is missing.</li><li>The condition of the teeth next to the gap.</li><li>General health, including smoking and uncontrolled diabetes, which can affect implant healing.</li><li>How many teeth are missing, and your timeline and budget.</li></ul>
<h2>Prices at Enhanced</h2><p>Implants start from EGP 6,000 (Egyptian), 11,000 (Korean) and 13,000 (Swiss), plus EGP 6,500 for the crown on the implant. See <a href="dental-implant-cost.html">implant cost</a>. Bridges and dentures are priced after the examination, and you get the plan in writing.</p>""",
   "faqs": [("Which lasts longest?", "With good care and check-ups, implants are a long-term option. Bridges and dentures can also last for years but may need replacing or adjusting over time."),
            ("Does a bridge damage the neighbouring teeth?", "The teeth either side are shaped to hold crowns. That suits best when they already have large fillings or need crowns."),
            ("Can I get an implant if I have little bone?", "Sometimes, after a bone graft. A 3D scan helps the surgeon judge the bone before planning."),
            ("Who places implants at Enhanced?", "Implants are placed by Dr. Mahmoud Atef, oral surgeon and implantologist, after an X-ray assessment of the bone.")],
   "read_next": [("dental-implants.html", "Dental implants"), ("bone-grafting-for-implants.html", "Bone grafting and CBCT before implants"), ("dental-implant-cost.html", "Dental implant cost"), ("how-long-do-implants-last.html", "How long do implants last?"), ("dental-crowns.html", "Crowns and bridges")],
   "sources": [AAOMS_IMP]},
  "ar": {"title": "زرعة ولا كوبري ولا طقم؟ تعويض السن الناقصة",
   "seo_title": "زراعة ولا كوبري ولا طقم؟ تختار إيه | إنهانسد",
   "desc": "زراعة الأسنان ولا الكوبري ولا الطقم: كل واحد بيعوض السن إزاي، إيه اللي بيحدد الاختيار، وبياخد وقت قد إيه، في عيادتنا في 6 أكتوبر.",
   "parent_name": "زراعة الأسنان", "more": "اعرف أكتر عن زراعة الأسنان",
   "lead": "باختصار: الزرعة بتعوض الجذر والسن من غير ما تلمس السنان اللي جنبها، والكوبري بيتثبت على السنتين اللي على الجنبين، والطقم بيتشال ويتركب وغالبًا أبسط طريقة لتعويض كذا سن. الاختيار الصح بيعتمد على العظم واللثة والسنان اللي جنب المكان وصحتك وميزانيتك.",
   "img": "dental-implant-model",
   "body": IMP[1] + """<h2>زراعة الأسنان</h2><ul><li>مسمار تيتانيوم بيتزرع في عظم الفك وفوقه طربوش.</li><li>من غير ما نبرد السنان اللي جنبه.</li><li>محتاجة عظم كفاية، وأحيانًا <a href="bone-grafting-for-implants.html">ترقيع عظم</a> الأول.</li><li>بتاخد أطول وقت، عادة كام شهر من الزرع للطربوش النهائي.</li></ul>
<h2>الكوبري</h2><ul><li>سن صناعي متشال على طرابيش على السنتين اللي على جنبي المكان الفاضي.</li><li>ثابت وغالبًا بيخلص في كام أسبوع من غير جراحة.</li><li>السنتين اللي على الجنبين بيتبردوا عشان الطرابيش، وده أنسب لو هما أصلًا محتاجين طرابيش.</li></ul>
<h2>الطقم</h2><ul><li>تركيبة متحركة بتعوض سن أو كذا سن أو كل السنان.</li><li>غالبًا الأوفر ومن غير جراحة.</li><li>أقل ثباتًا في الأكل، وناس كتير بتاخد وقت لحد ما تتعود عليه.</li></ul>
<h2>إيه اللي بيحدد الاختيار</h2><ul><li>صحة العظم واللثة في مكان السن الناقصة.</li><li>حالة السنان اللي جنب المكان.</li><li>الصحة العامة، ومنها التدخين والسكر غير المنتظم اللي ممكن يأثروا على التئام الزرعة.</li><li>عدد السنان الناقصة، ووقتك وميزانيتك.</li></ul>
<h2>الأسعار في إنهانسد</h2><p>الزرعة من 6,000 جنيه (مصري)، و11,000 (كوري)، و13,000 (سويسري)، والطربوش على الزرعة 6,500 جنيه. شوف <a href="dental-implant-cost.html">سعر زراعة الأسنان</a>. الكوبري والطقم بيتسعّروا بعد الكشف، وبتاخد الخطة مكتوبة.</p>""",
   "faqs": [("أنهي واحد بيعيش أكتر؟", "مع العناية والمتابعة، الزرعة اختيار طويل المدى. الكوبري والطقم برضه بيعيشوا سنين بس ممكن يحتاجوا تغيير أو ظبط مع الوقت."),
            ("الكوبري بيبوّظ السنان اللي جنبه؟", "السنتين اللي على الجنبين بيتبردوا عشان يشيلوا الطرابيش، وده أنسب لو فيهم حشوات كبيرة أو محتاجين طرابيش أصلًا."),
            ("ينفع أزرع لو العظم قليل؟", "أحيانًا بعد ترقيع العظم. الأشعة ثلاثية الأبعاد بتساعد الجراح يقيّم العظم قبل التخطيط."),
            ("مين بيعمل الزراعة في إنهانسد؟", "الزراعة بيعملها د. محمود عاطف، جراح الفم وأخصائي زراعة الأسنان، بعد أشعة لتقييم العظم.")],
   "read_next": [("dental-implants.html", "زراعة الأسنان"), ("bone-grafting-for-implants.html", "ترقيع العظم والأشعة المقطعية قبل الزراعة"), ("dental-implant-cost.html", "سعر زراعة الأسنان"), ("how-long-do-implants-last.html", "الزرعة بتعيش قد إيه؟"), ("dental-crowns.html", "الطرابيش والكباري")],
   "sources": [AAOMS_IMP]}},

 "bone-grafting-for-implants": {"parent": "dental-implants",
  "en": {"title": "Bone Grafting and CBCT Scans Before Dental Implants",
   "seo_title": "Bone Grafting & CBCT Before Dental Implants | Enhanced",
   "desc": "Not enough bone for an implant? What a bone graft is, when a 3D CBCT scan is needed before implants, and how it affects your treatment time.",
   "parent_name": "Dental Implants", "more": "More about dental implants",
   "lead": "In short: an implant needs enough healthy jawbone around it. After a tooth is lost, the bone can shrink, so some patients need a bone graft before or during implant placement. A 3D CBCT scan shows the bone's height, width and nearby structures so the surgeon can plan safely.",
   "img": "dental-implant-model",
   "body": IMP[0] + """<h2>Why the bone matters</h2><p>The implant is anchored in the jawbone, which holds it while it heals and carries chewing forces afterwards. After an extraction, gum disease or long-term denture wear, the bone can become thinner or lower.</p>
<h2>What a CBCT scan shows</h2><ul><li>A three-dimensional view of the bone, not just a flat X-ray.</li><li>The height and width of bone where the implant would go.</li><li>The position of the nerve in the lower jaw and the sinus in the upper jaw.</li><li>Helps choose the implant size and whether grafting is needed.</li></ul><p>Your surgeon decides whether you need a CBCT scan based on your case.</p>
<h2>What a bone graft is</h2><ul><li>Bone or a bone substitute placed where the bone is too thin or low.</li><li>It can be done at the same time as the implant or as a separate step first.</li><li>A sinus lift is a type of graft that adds bone under the sinus in the upper back jaw.</li></ul>
<h2>How it affects your timeline</h2><p>If grafting is done before the implant, the bone usually needs a few months to heal first. If it is done at the same time, healing happens together. Your plan, timeline and costs are explained in writing after the assessment.</p>
<h2>After a bone graft</h2><ul><li>Some swelling and discomfort for a few days is common.</li><li>Follow the instructions on eating, cleaning and any medication you are given.</li><li>Avoid smoking, which can slow healing.</li><li>Contact us if swelling or pain increases after the first few days.</li></ul>""",
   "faqs": [("Does everyone need a bone graft for an implant?", "No. Many patients have enough bone. The examination and imaging show whether grafting is needed."),
            ("Is a bone graft painful?", "It is done under local anaesthesia. Mild swelling and soreness for a few days afterwards is common."),
            ("Do I need a CBCT scan?", "Your surgeon decides based on the site and your case. It is often used to check bone volume and nearby nerves or the sinus."),
            ("Does grafting add to the cost?", "Yes, grafting is priced separately depending on what is needed. You get the price in writing after the assessment.")],
   "read_next": [("dental-implants.html", "Dental implants"), ("implant-vs-bridge-vs-denture.html", "Implant, bridge or denture?"), ("dental-implant-cost.html", "Dental implant cost"), ("dental-implant-care.html", "Caring for your implant"), ("do-dental-implants-hurt.html", "Do implants hurt?")],
   "sources": [AAOMS_IMP]},
  "ar": {"title": "ترقيع العظم والأشعة المقطعية قبل زراعة الأسنان",
   "seo_title": "ترقيع العظم والأشعة المقطعية قبل الزراعة | إنهانسد",
   "desc": "العظم مش كفاية للزرعة؟ يعني إيه ترقيع عظم، وإمتى محتاج أشعة مقطعية (CBCT) قبل الزراعة، وده بيأثر على مدة العلاج إزاي.",
   "parent_name": "زراعة الأسنان", "more": "اعرف أكتر عن زراعة الأسنان",
   "lead": "باختصار: الزرعة محتاجة عظم فك سليم وكفاية حواليها. بعد خلع السن العظم ممكن يضمر، فبعض الناس بيحتاجوا ترقيع عظم قبل الزرع أو معاه. والأشعة المقطعية ثلاثية الأبعاد (CBCT) بتوضح ارتفاع العظم وعرضه والأماكن الحساسة حواليه عشان الجراح يخطط بأمان.",
   "img": "dental-implant-model",
   "body": IMP[1] + """<h2>ليه العظم مهم؟</h2><p>الزرعة بتتثبت في عظم الفك، وهو اللي بيمسكها وهي بتلتئم وبيشيل ضغط المضغ بعد كده. بعد الخلع أو أمراض اللثة أو لبس الطقم لمدة طويلة، العظم ممكن يرق أو يقصر.</p>
<h2>الأشعة المقطعية بتوضح إيه؟</h2><ul><li>صورة ثلاثية الأبعاد للعظم، مش أشعة مسطحة بس.</li><li>ارتفاع وعرض العظم في مكان الزرعة.</li><li>مكان العصب في الفك اللي تحت والجيب الأنفي في الفك اللي فوق.</li><li>بتساعد في اختيار مقاس الزرعة وهل محتاجين ترقيع.</li></ul><p>الجراح هو اللي بيقرر لو حالتك محتاجة أشعة مقطعية.</p>
<h2>يعني إيه ترقيع عظم؟</h2><ul><li>عظم أو بديل عظم بيتحط في المكان اللي العظم فيه رفيع أو قصير.</li><li>ممكن يتعمل مع الزرعة في نفس الوقت أو كخطوة لوحده قبلها.</li><li>رفع الجيب الأنفي (Sinus lift) نوع من الترقيع بيزوّد العظم تحت الجيب في الفك اللي فوق من ورا.</li></ul>
<h2>بيأثر على المدة إزاي؟</h2><p>لو الترقيع اتعمل قبل الزرعة، العظم غالبًا محتاج كام شهر يلتئم الأول. ولو اتعمل مع الزرعة، الالتئام بيحصل مع بعض. الخطة والمدة والتكلفة بتاخدهم مكتوبين بعد التقييم.</p>
<h2>بعد ترقيع العظم</h2><ul><li>شوية ورم وألم لكام يوم شيء طبيعي.</li><li>التزم بتعليمات الأكل والتنضيف وأي أدوية اتكتبتلك.</li><li>ابعد عن التدخين لأنه ممكن يأخّر الالتئام.</li><li>كلّمنا لو الورم أو الألم زاد بعد أول كام يوم.</li></ul>""",
   "faqs": [("كل الناس محتاجة ترقيع عظم عشان الزرعة؟", "لا. ناس كتير عندهم عظم كفاية، والكشف والأشعة بيوضحوا لو الترقيع لازم."),
            ("ترقيع العظم بيوجع؟", "بيتعمل تحت بنج موضعي، وشوية ورم وألم خفيف لكام يوم بعدها شيء طبيعي."),
            ("محتاج أشعة مقطعية؟", "الجراح بيقرر حسب مكان الزرعة وحالتك، وغالبًا بتُستخدم لتقييم حجم العظم ومكان العصب أو الجيب الأنفي."),
            ("الترقيع بيزوّد التكلفة؟", "أيوه، الترقيع بيتسعّر لوحده حسب المطلوب، وبتاخد السعر مكتوب بعد التقييم.")],
   "read_next": [("dental-implants.html", "زراعة الأسنان"), ("implant-vs-bridge-vs-denture.html", "زرعة ولا كوبري ولا طقم؟"), ("dental-implant-cost.html", "سعر زراعة الأسنان"), ("dental-implant-care.html", "العناية بالزرعة"), ("do-dental-implants-hurt.html", "هل الزراعة بتوجع؟")],
   "sources": [AAOMS_IMP]}},
}

LINKS = [
 ("root-canal-treatment", "endodontist-6th-of-october"), ("root-canal-treatment", "root-canal-retreatment"),
 ("root-canal-treatment", "root-canal-vs-extraction"), ("tooth-nerve-inflammation", "root-canal-vs-extraction"),
 ("does-root-canal-hurt", "root-canal-retreatment"), ("root-canal-cost", "endodontist-6th-of-october"),
 ("dentist-6th-of-october", "endodontist-6th-of-october"), ("dentist-sheikh-zayed", "endodontist-6th-of-october"),
 ("dental-implants", "implant-vs-bridge-vs-denture"), ("dental-implants", "bone-grafting-for-implants"),
 ("dental-implant-cost", "bone-grafting-for-implants"), ("how-long-do-implants-last", "implant-vs-bridge-vs-denture"),
 ("extractions-wisdom-teeth", "root-canal-vs-extraction"), ("korean-vs-swiss-implants", "bone-grafting-for-implants"),
]

MOMEN_LD = {"@context": "https://schema.org", "@type": "Person", "@id": L.BASE + "#dr-momen-gabr",
  "name": "Dr. Momen Gabr", "alternateName": "د. مؤمن جبر",
  "jobTitle": "Endodontist · MSc & PhD, Ain Shams University · Lecturer of Endodontics",
  "honorificSuffix": "MSc, PhD", "knowsAbout": ["Endodontics", "Root canal treatment", "Root canal retreatment"],
  "alumniOf": {"@type": "CollegeOrUniversity", "name": "Ain Shams University", "alternateName": "جامعة عين شمس"},
  "worksFor": {"@id": L.BASE + "#clinic"}}

def main(root):
    L.run(root, ARTICLES, LINKS)
    # Point the endodontist page's Article author at the verified clinician entity.
    for pre in ("", "en/"):
        p = os.path.join(root, pre, "endodontist-6th-of-october.html")
        s = open(p, encoding="utf-8").read()
        if "#dr-momen-gabr" in s:
            continue
        tag = '<script type="application/ld+json">' + json.dumps(MOMEN_LD, ensure_ascii=False) + "</script>"
        s = s.replace("</head>", tag + "\n</head>", 1)
        open(p, "w", encoding="utf-8").write(s)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "public")

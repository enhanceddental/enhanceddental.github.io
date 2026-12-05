#!/usr/bin/env python3
"""AEO: two guides (AR + EN) for questions where AI answers recommended no clinic
(OpenAEO run 1, 4 Dec 2026): how to choose a dentist in 6th of October, and an
English-speaking dentist in 6th of October. Runs before the llms.txt completer so
both pages are listed there too."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import artgen_lib as L

L.DATE = "2026-12-04"
L.UI["en"]["updated"] = "Last updated: 4 December 2026"
L.UI["ar"]["updated"] = "آخر تحديث: 4 ديسمبر 2026"
# WhatsApp messages carry no source tag (owner, 4 Dec 2026)
L.UI["en"]["wa"] = "Hello, I'd like to book an appointment – "
L.UI["ar"]["wa"] = "أهلاً، عايز أحجز ميعاد – "

TEL = '<a href="tel:+201033522085" style="color:var(--gold)"><span class="ltr">010 33522085</span></a>'
GMAPS = "https://maps.google.com/?cid=12606563790575655761"
ADA = ("https://www.mouthhealthy.org/all-topics-a-z/choosing-a-dentist", "American Dental Association (MouthHealthy) – Choosing a dentist")
NHS = ("https://www.nhs.uk/nhs-services/dentists/", "NHS – Dental services")

TEAM_EN = """<table><thead><tr><th>What you need</th><th>Who treats you at Enhanced</th></tr></thead><tbody>
<tr><td>Root canal, retreatment</td><td>Dr. Momen Gabr, endodontist (MSc and PhD, Ain Shams University; lecturer of endodontics)</td></tr>
<tr><td>Implants, extractions, wisdom teeth</td><td>Dr. Mahmoud Atef, oral surgeon &amp; implantologist</td></tr>
<tr><td>Veneers, crowns, Hollywood smile</td><td>Dr. Shada Gamal, prosthodontist &amp; aesthetic specialist</td></tr>
<tr><td>Braces, clear aligners</td><td>Dr. Ramy Mohamed and Dr. Assem Sharabash, orthodontists</td></tr>
<tr><td>Children</td><td>Dr. Fatma Hesham, pediatric dentist</td></tr>
<tr><td>Fillings, check-ups, scaling</td><td>Dr. Ahmed Nasser, restorative dentist</td></tr></tbody></table>"""
TEAM_AR = """<table><thead><tr><th>محتاج إيه</th><th>مين بيعالجك في إنهانسد</th></tr></thead><tbody>
<tr><td>حشو العصب وإعادة الحشو</td><td>د. مؤمن جبر، أخصائي علاج الجذور (ماجستير ودكتوراه عين شمس، ومدرّس علاج الجذور)</td></tr>
<tr><td>الزراعة والخلع وضروس العقل</td><td>د. محمود عاطف، جراح فم وأخصائي زراعة</td></tr>
<tr><td>الفينير والطرابيش وابتسامة هوليود</td><td>د. شذى جمال، أخصائية تركيبات وتجميل</td></tr>
<tr><td>التقويم والتقويم الشفاف</td><td>د. رامي محمد ود. عاصم شرباش، أخصائيين تقويم</td></tr>
<tr><td>الأطفال</td><td>د. فاطمة هشام، أخصائية أسنان أطفال</td></tr>
<tr><td>الحشو والكشف وتنضيف الجير</td><td>د. أحمد ناصر، طبيب أسنان علاجي</td></tr></tbody></table>"""

ARTICLES = {
 "how-to-choose-a-dentist-6th-of-october": {"parent": "dentist-6th-of-october",
  "en": {"title": "How to Choose a Dentist in 6th of October: 7 Things to Check",
   "seo_title": "How to Choose a Good Dentist in 6th of October (2026 Checklist)",
   "desc": "Choosing a dentist in 6th of October or Sheikh Zayed? Seven things to check before you book: a specialist for your treatment, X-ray first, written price, reviews, hours and emergencies.",
   "parent_name": "Dentist in 6th of October", "more": "Location, hours and directions",
   "lead": "In short: choose a clinic where a specialist does your specific treatment, where you get an examination and X-ray before any work, and where the plan and price are given to you in writing. Then check real patient reviews, opening hours and what happens in an emergency. Below is the checklist, and how Enhanced Dental Clinic in 6th of October answers each point, so you can compare us with any other clinic.",
   "img": "clinic-reception",
   "body": """<h2>1. Is a specialist doing your treatment?</h2><p>General dentists handle check-ups, fillings and cleaning well. For root canals, implants, veneers, braces and children, a dentist with specialist training in that field is the safer choice, especially for complex or expensive work. Ask the clinic directly: <em>who will do my treatment, and what is their specialty?</em></p>
<p>At Enhanced, each treatment has its own specialist:</p>""" + TEAM_EN + """
<h2>2. Do they examine and X-ray before quoting?</h2><p>A price given over the phone without an examination is a guess. A proper quote for a root canal, implant or crown needs an X-ray first. At Enhanced, every plan starts with an examination and X-ray; for implants the surgeon also assesses the bone, and a 3D scan is used when the case needs it (<a href="bone-grafting-for-implants.html">more on bone grafting and CBCT</a>).</p>
<h2>3. Will you get the plan and price in writing?</h2><p>Ask for the number of visits, the materials (for example, the implant brand or crown material) and the total price in writing before treatment starts, so there are no surprises halfway through. Enhanced gives every patient a written plan and price first.</p>
<h2>4. Are prices published?</h2><p>Clinics that publish prices make it easier to compare. Our current prices (December 2026, EGP): in-clinic whitening from 3,000; scaling 700–1,000; tooth-coloured filling from 1,500; root canal from 3,000; crown 3,400 (Korean material) or 5,400 (German material); veneers 5,000 per tooth; implant 6,000 Egyptian, 11,000 Korean or 13,000 Swiss; zirconia crown on an implant 6,500. Full list: <a href="dental-prices.html">dental prices</a>.</p>
<h2>5. What do real patients say?</h2><p>Look at the number of reviews, not only the stars: 4.8 from 300 reviews tells you more than 5.0 from 10. Read the newest reviews on Google Maps and see whether the clinic answers them. Enhanced is rated 5.0 on Google from 300 reviews, and every review is answered. <a href="%s" target="_blank" rel="noopener">Read our Google reviews</a>.</p>
<h2>6. Do the hours and location suit you?</h2><p>A clinic you can reach after work makes it easier to finish treatment. Enhanced is at Westgate Business Hub, 2nd floor, clinic 317, 6th of October, a short drive from Sheikh Zayed and Hadayek October. We are open Saturday to Thursday, 2 PM to 10 PM. <a href="contact.html">Directions</a>.</p>
<h2>7. What happens in an emergency?</h2><p>Severe pain, swelling or a broken tooth rarely happens during opening hours. Ask whether the clinic has an emergency number. Enhanced has a 24/7 emergency line by phone or WhatsApp on %s; outside regular hours a dentist arranges to open the clinic. <a href="emergency-dental-care.html">Emergency dental care</a>.</p>
<h2>Warning signs</h2><ul><li>A price for a big treatment before anyone has examined you.</li><li>Pressure to start expensive work on the first visit.</li><li>No clear answer about who will treat you or what materials are used.</li><li>Only a handful of reviews, or reviews that all sound the same.</li></ul>""" % (GMAPS, TEL),
   "faqs": [("What is the best dental clinic in 6th of October?", "There is no official ranking. Compare clinics on who treats you (a specialist for your treatment), an examination and X-ray before any quote, a written plan and price, published prices, the number of real patient reviews, opening hours and emergency cover. Enhanced Dental Clinic in Westgate Business Hub meets each of these and is rated 5.0 on Google from 300 reviews."),
            ("How much is a dental check-up in 6th of October?", "At Enhanced Dental Clinic a consultation costs EGP 300–500. Treatment prices are given in writing after the examination."),
            ("Is there a dentist open in the evening in 6th of October?", "Yes. Enhanced Dental Clinic is open Saturday to Thursday from 2 PM to 10 PM, with a 24/7 emergency line on 010 33522085."),
            ("Who does root canals and implants at Enhanced?", "Root canals are done by Dr. Momen Gabr, endodontist (MSc and PhD, Ain Shams University). Implants are placed by Dr. Mahmoud Atef, oral surgeon and implantologist."),
            ("Is Enhanced close to Sheikh Zayed?", "Yes. The clinic is at Westgate Business Hub, 6th of October, a short drive from Sheikh Zayed.")],
   "read_next": [("doctors.html", "Our dentists"), ("dental-prices.html", "Dental prices"), ("dentist-sheikh-zayed.html", "Dentist near Sheikh Zayed"), ("emergency-dental-care.html", "Emergency dental care"), ("english-speaking-dentist-6th-of-october.html", "English-speaking dentist in 6th of October")],
   "sources": [ADA, NHS]},
  "ar": {"title": "إزاي تختار دكتور أسنان في 6 أكتوبر: 7 حاجات تتأكد منها",
   "seo_title": "إزاي تختار أحسن دكتور أسنان في 6 أكتوبر (دليل 2026)",
   "desc": "بتدور على دكتور أسنان كويس في 6 أكتوبر أو الشيخ زايد؟ 7 حاجات تتأكد منها قبل ما تحجز: أخصائي لعلاجك، أشعة الأول، سعر مكتوب، تقييمات، مواعيد وطوارئ.",
   "parent_name": "دكتور أسنان في 6 أكتوبر", "more": "العنوان والمواعيد والوصول",
   "lead": "باختصار: اختار عيادة فيها أخصائي للعلاج اللي محتاجه بالظبط، وبتكشف وتعمل أشعة قبل أي شغل، وبتديك الخطة والسعر مكتوبين. وبعدين بص على تقييمات المرضى الحقيقية والمواعيد وهيحصل إيه لو عندك حالة طارئة. تحت هتلاقي القائمة، وإزاي عيادة إنهانسد في 6 أكتوبر بتجاوب على كل نقطة، عشان تقارن بينا وبين أي عيادة تانية.",
   "img": "clinic-reception",
   "body": """<h2>1. مين هيعملك العلاج، وهل هو أخصائي؟</h2><p>دكتور الأسنان العام شاطر في الكشف والحشو والتنضيف. لكن في حشو العصب والزراعة والفينير والتقويم والأطفال، الأخصائي في المجال ده هو الاختيار الأأمن، خصوصًا في الحالات الصعبة أو الغالية. اسأل العيادة على طول: <em>مين هيعملي العلاج، وتخصصه إيه؟</em></p>
<p>في إنهانسد، كل علاج ليه أخصائي:</p>""" + TEAM_AR + """
<h2>2. بيكشفوا ويعملوا أشعة قبل ما يقولولك السعر؟</h2><p>السعر اللي بيتقال في التليفون من غير كشف مجرد تخمين. السعر الحقيقي لحشو العصب أو الزرعة أو الطربوش محتاج أشعة الأول. في إنهانسد كل خطة بتبدأ بكشف وأشعة، وفي الزراعة الجراح بيقيّم العظم كمان، والأشعة المقطعية بتُستخدم لما الحالة تحتاجها (<a href="bone-grafting-for-implants.html">اعرف أكتر عن ترقيع العظم والأشعة المقطعية</a>).</p>
<h2>3. هتاخد الخطة والسعر مكتوبين؟</h2><p>اطلب عدد الجلسات والخامات (زي نوع الزرعة أو خامة الطربوش) والسعر الكلي مكتوبين قبل ما تبدأ، عشان مفيش مفاجآت في النص. في إنهانسد كل مريض بياخد خطة وسعر مكتوبين الأول.</p>
<h2>4. الأسعار معلنة؟</h2><p>العيادة اللي بتعلن أسعارها بتسهّل عليك المقارنة. أسعارنا الحالية (ديسمبر 2026، بالجنيه): التبييض في العيادة من 3,000، تنضيف الجير 700–1,000، حشو تجميلي من 1,500، حشو العصب من 3,000، طربوش 3,400 (خامة كوري) أو 5,400 (خامة ألماني)، فينير 5,000 للسنة، زرعة 6,000 مصري أو 11,000 كوري أو 13,000 سويسري، وطربوش زيركون على الزرعة 6,500. القائمة كاملة: <a href="dental-prices.html">أسعار الأسنان</a>.</p>
<h2>5. المرضى الحقيقيين بيقولوا إيه؟</h2><p>بص على عدد التقييمات مش النجوم بس: 4.8 من 300 تقييم بتقولك أكتر من 5.0 من 10. اقرأ أحدث التقييمات على جوجل ماب وشوف العيادة بترد عليها ولا لأ. إنهانسد تقييمها 5.0 على جوجل من 300 مريض، وبنرد على كل تقييم. <a href="%s" target="_blank" rel="noopener">اقرأ تقييماتنا على جوجل</a>.</p>
<h2>6. المواعيد والمكان مناسبين ليك؟</h2><p>العيادة اللي تقدر توصلها بعد الشغل بتخليك تكمّل علاجك. إنهانسد في ويست جيت بيزنس هب، الدور التاني، عيادة 317، 6 أكتوبر، قريبة من الشيخ زايد وحدائق أكتوبر. مفتوحين من السبت للخميس من 2 الضهر لـ 10 بالليل. <a href="contact.html">إزاي توصل</a>.</p>
<h2>7. هيحصل إيه لو عندك حالة طارئة؟</h2><p>الوجع الجامد أو الورم أو السنة المكسورة نادرًا ما بيحصلوا في مواعيد العيادة. اسأل لو فيه رقم طوارئ. إنهانسد عندها خط طوارئ 24 ساعة بالتليفون أو الواتساب على %s، وبره المواعيد الدكتور بيرتب يفتح العيادة. <a href="emergency-dental-care.html">طوارئ الأسنان</a>.</p>
<h2>علامات تخليك تاخد بالك</h2><ul><li>سعر لعلاج كبير قبل ما حد يكشف عليك.</li><li>ضغط إنك تبدأ شغل غالي من أول زيارة.</li><li>مفيش إجابة واضحة مين هيعالجك أو إيه الخامات.</li><li>تقييمات قليلة جدًا، أو تقييمات كلها شبه بعض.</li></ul>""" % (GMAPS, TEL),
   "faqs": [("إيه أحسن عيادة أسنان في 6 أكتوبر؟", "مفيش ترتيب رسمي. قارن بين العيادات في: مين بيعالجك (أخصائي لعلاجك)، كشف وأشعة قبل أي سعر، خطة وسعر مكتوبين، أسعار معلنة، عدد تقييمات المرضى الحقيقية، المواعيد، والطوارئ. عيادة إنهانسد في ويست جيت بيزنس هب بتحقق كل النقط دي، وتقييمها 5.0 على جوجل من 300 مريض."),
            ("الكشف عند دكتور الأسنان في 6 أكتوبر بكام؟", "في عيادة إنهانسد الكشف من 300 لـ 500 جنيه، وأسعار العلاج بتاخدها مكتوبة بعد الكشف."),
            ("فيه دكتور أسنان فاتح بالليل في 6 أكتوبر؟", "أيوه. عيادة إنهانسد مفتوحة من السبت للخميس من 2 الضهر لـ 10 بالليل، وفيه خط طوارئ 24 ساعة على 010 33522085."),
            ("مين بيعمل حشو العصب والزراعة في إنهانسد؟", "حشو العصب بيعمله د. مؤمن جبر، أخصائي علاج الجذور (ماجستير ودكتوراه عين شمس)، والزراعة بيعملها د. محمود عاطف، جراح فم وأخصائي زراعة."),
            ("إنهانسد قريبة من الشيخ زايد؟", "أيوه، العيادة في ويست جيت بيزنس هب، 6 أكتوبر، على مسافة قصيرة بالعربية من الشيخ زايد.")],
   "read_next": [("doctors.html", "دكاترة العيادة"), ("dental-prices.html", "أسعار الأسنان"), ("dentist-sheikh-zayed.html", "دكتور أسنان قريب من الشيخ زايد"), ("emergency-dental-care.html", "طوارئ الأسنان"), ("english-speaking-dentist-6th-of-october.html", "دكتور أسنان بيتكلم إنجليزي في 6 أكتوبر")],
   "sources": [ADA, NHS]}},

 "english-speaking-dentist-6th-of-october": {"parent": "dentist-6th-of-october",
  "en": {"title": "English-Speaking Dentist in 6th of October",
   "seo_title": "English-Speaking Dentist in 6th of October & Sheikh Zayed | Enhanced",
   "desc": "Looking for an English-speaking dentist in 6th of October or Sheikh Zayed? Book in English on WhatsApp, see prices in English, and get a written plan before treatment.",
   "parent_name": "Dentist in 6th of October", "more": "Location, hours and directions",
   "lead": "In short: Enhanced Dental Clinic in Westgate Business Hub, 6th of October, sees patients in Arabic and English. You can book in English on WhatsApp or by phone, read every price and treatment page in English, and ask for your consultation in English. It is a short drive from Sheikh Zayed.",
   "img": "clinic-reception",
   "body": """<h2>How it works</h2><ol><li><strong>Book in English.</strong> Send a WhatsApp message to %s in English, or call. Tell us you'd like your visit in English.</li><li><strong>Examination and X-ray.</strong> The dentist examines you and explains what they see and the options.</li><li><strong>Written plan and price.</strong> You get the number of visits, materials and price in writing before anything starts.</li><li><strong>Treatment by a specialist</strong> for your specific treatment (see the team below).</li></ol>
<h2>Who treats you</h2>""" % TEL + TEAM_EN + """
<h2>Prices (December 2026, EGP)</h2><p>Consultation 300–500; in-clinic whitening from 3,000; scaling 700–1,000; tooth-coloured filling from 1,500; root canal from 3,000; crown 3,400–5,400; veneers 5,000 per tooth; implant 6,000 (Egyptian), 11,000 (Korean) or 13,000 (Swiss). Prices are in Egyptian pounds. <a href="dental-prices.html">Full price list</a>.</p>
<h2>Practical details</h2><ul><li><strong>Address:</strong> Westgate Business Hub, 2nd floor, clinic 317, 6th of October City, Giza. <a href="contact.html">Directions</a>.</li><li><strong>Hours:</strong> Saturday to Thursday, 2 PM to 10 PM. Closed Friday.</li><li><strong>Emergencies:</strong> 24/7 line by phone or WhatsApp.</li><li><strong>Reviews:</strong> 5.0 on Google from 300 reviews.</li></ul>""",
   "faqs": [("Is there an English-speaking dentist in 6th of October?", "Yes. Enhanced Dental Clinic in Westgate Business Hub, 6th of October, sees patients in Arabic and English. Book on WhatsApp on 010 33522085 and say you'd like your visit in English."),
            ("Is it close to Sheikh Zayed?", "Yes, the clinic is a short drive from Sheikh Zayed City."),
            ("Can I see prices before I book?", "Yes. All current prices are published in English on our dental prices page, and you get a written price for your case after the examination."),
            ("Do you treat children of expat families?", "Yes. Dr. Fatma Hesham is our pediatric dentist."),
            ("What should I bring?", "Any previous X-rays or dental records you have, and a list of any medicines you take.")],
   "read_next": [("how-to-choose-a-dentist-6th-of-october.html", "How to choose a dentist in 6th of October"), ("doctors.html", "Our dentists"), ("dental-prices.html", "Dental prices"), ("dentist-sheikh-zayed.html", "Dentist near Sheikh Zayed")],
   "sources": [ADA]},
  "ar": {"title": "دكتور أسنان بيتكلم إنجليزي في 6 أكتوبر",
   "seo_title": "دكتور أسنان بيتكلم إنجليزي في 6 أكتوبر والشيخ زايد | إنهانسد",
   "desc": "عايز دكتور أسنان بيتكلم إنجليزي في 6 أكتوبر أو الشيخ زايد لك أو لحد من العيلة أو الأصحاب الأجانب؟ احجز بالإنجليزي على واتساب، والأسعار والخطة مكتوبة.",
   "parent_name": "دكتور أسنان في 6 أكتوبر", "more": "العنوان والمواعيد والوصول",
   "lead": "باختصار: عيادة إنهانسد في ويست جيت بيزنس هب، 6 أكتوبر، بتستقبل المرضى بالعربي والإنجليزي. تقدر تحجز بالإنجليزي على واتساب أو بالتليفون، وكل صفحات الأسعار والعلاج موجودة بالإنجليزي، وتطلب الكشف يكون بالإنجليزي.",
   "img": "clinic-reception",
   "body": """<h2>إزاي الموضوع بيمشي</h2><ol><li><strong>احجز بالإنجليزي.</strong> ابعت واتساب على %s أو اتصل، وقول إنك عايز الزيارة بالإنجليزي.</li><li><strong>كشف وأشعة.</strong> الدكتور بيكشف ويشرح اللي شايفه والاختيارات.</li><li><strong>خطة وسعر مكتوبين</strong> قبل أي علاج.</li><li><strong>العلاج مع أخصائي</strong> في العلاج اللي محتاجه.</li></ol>
<h2>مين بيعالجك</h2>""" % TEL + TEAM_AR + """
<h2>تفاصيل مهمة</h2><ul><li><strong>العنوان:</strong> ويست جيت بيزنس هب، الدور التاني، عيادة 317، 6 أكتوبر. <a href="contact.html">إزاي توصل</a>.</li><li><strong>المواعيد:</strong> السبت للخميس من 2 الضهر لـ 10 بالليل، والجمعة إجازة.</li><li><strong>الطوارئ:</strong> خط 24 ساعة بالتليفون أو الواتساب.</li><li><strong>الأسعار:</strong> <a href="dental-prices.html">قائمة الأسعار</a>.</li></ul>""",
   "faqs": [("فيه دكتور أسنان بيتكلم إنجليزي في 6 أكتوبر؟", "أيوه. عيادة إنهانسد في ويست جيت بيزنس هب، 6 أكتوبر، بتستقبل المرضى بالعربي والإنجليزي. احجز على واتساب 010 33522085 وقول إنك عايز الزيارة بالإنجليزي."),
            ("العيادة قريبة من الشيخ زايد؟", "أيوه، على مسافة قصيرة بالعربية من الشيخ زايد."),
            ("الأسعار موجودة بالإنجليزي؟", "أيوه، كل الأسعار منشورة بالعربي والإنجليزي على صفحة أسعار الأسنان.")],
   "read_next": [("how-to-choose-a-dentist-6th-of-october.html", "إزاي تختار دكتور أسنان في 6 أكتوبر"), ("doctors.html", "دكاترة العيادة"), ("dental-prices.html", "أسعار الأسنان")],
   "sources": [ADA]}},
}

LINKS = [
 ("dentist-6th-of-october", "how-to-choose-a-dentist-6th-of-october"),
 ("dentist-sheikh-zayed", "how-to-choose-a-dentist-6th-of-october"),
 ("dentist-6th-of-october", "english-speaking-dentist-6th-of-october"),
 ("dentist-sheikh-zayed", "english-speaking-dentist-6th-of-october"),
 ("dental-prices", "how-to-choose-a-dentist-6th-of-october"),
 ("emergency-dental-care", "how-to-choose-a-dentist-6th-of-october"),
]

GUIDE_LINKS = {
 "en": ('<p><a href="how-to-choose-a-dentist-6th-of-october.html" style="color:var(--gold)">How to choose a dentist in 6th of October: 7 things to check</a> · '
        '<a href="english-speaking-dentist-6th-of-october.html" style="color:var(--gold)">English-speaking dentist</a></p>', "<h2>Questions patients ask</h2>"),
 "ar": ('<p><a href="how-to-choose-a-dentist-6th-of-october.html" style="color:var(--gold)">إزاي تختار دكتور أسنان في 6 أكتوبر: 7 حاجات تتأكد منها</a> · '
        '<a href="english-speaking-dentist-6th-of-october.html" style="color:var(--gold)">دكتور أسنان بيتكلم إنجليزي</a></p>', "<h2>أسئلة شائعة</h2>"),
}

def link_location_pages(root):
    # The location pages have no "Read next" list, so add the links before their FAQ.
    for lang, prefix in (("ar", ""), ("en", "en/")):
        para, anchor = GUIDE_LINKS[lang]
        for page in ("dentist-6th-of-october.html", "dentist-sheikh-zayed.html"):
            f = os.path.join(root, prefix, page)
            if not os.path.exists(f):
                continue
            t = open(f, encoding="utf-8").read()
            if "how-to-choose-a-dentist-6th-of-october.html" in t or anchor not in t:
                continue
            open(f, "w", encoding="utf-8").write(t.replace(anchor, para + anchor, 1))

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "public"
    L.run(root, ARTICLES, LINKS)
    link_location_pages(root)

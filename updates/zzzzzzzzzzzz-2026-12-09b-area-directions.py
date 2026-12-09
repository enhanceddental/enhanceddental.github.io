#!/usr/bin/env python3
"""Local reach (Maps geo-grid, 9 Dec 2026): the clinic is invisible from about
1 km west (Al Hosary / Central Axis / 8th District) and north (7th District /
Mall of Arabia). Two directions guides (AR + EN) for patients coming from those
areas: real road routes (OpenStreetMap routing, checked 9 Dec 2026), distances,
the walk inside Westgate, parking, hours and emergencies. They are not treatment
pages per area (owner decision 9 Dec: no /x-6-october/ treatment pages), and
they link back to the main 6th of October page. Runs before the llms.txt
completer so both pages are listed there. Idempotent."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import artgen_lib as L

L.DATE = "2026-12-09"
L.UI["en"]["updated"] = "Last updated: 9 December 2026"
L.UI["ar"]["updated"] = "آخر تحديث: 9 ديسمبر 2026"
L.UI["en"]["wa"] = "Hello, I'd like to book an appointment – "
L.UI["ar"]["wa"] = "أهلاً، عايز أحجز ميعاد – "

TEL = '<a href="tel:+201033522085" style="color:var(--gold)"><span class="ltr">010 33522085</span></a>'
GDIR = "https://www.google.com/maps/dir/?api=1&amp;destination=29.973835,30.957036&amp;destination_place_id=ChIJvfYyawBXWBQRUVuQn_mC864"
OSM = ("https://www.openstreetmap.org/#map=15/29.97384/30.95704", "OpenStreetMap – Westgate Business Hub area, 6th of October")
GMAP = ("https://maps.google.com/?cid=12606563790575655761", "Google Maps – Enhanced Dental Clinic")

IMG = {
 "en": '<figure style="margin:28px 0"><img src="../assets/img/gbp-directions-en-480.webp" alt="How to find Enhanced Dental Clinic inside Westgate Business Hub: Main Entrance 2, elevator to the 2nd floor, then left, left, right, left, right to clinic 317" width="480" height="600" loading="lazy" decoding="async" style="max-width:100%;height:auto;border-radius:14px"></figure>',
 "ar": '<figure style="margin:28px 0"><img src="assets/img/gbp-directions-ar-v2-480.webp" alt="إزاي توصل لعيادة إنهانسد جوه ويست جيت بيزنس هب: مدخل رئيسي 2، الأسانسير للدور التاني، وبعدين شمال، شمال، يمين، شمال، يمين لحد عيادة 317" width="480" height="600" loading="lazy" decoding="async" style="max-width:100%;height:auto;border-radius:14px"></figure>',
}

INSIDE_EN = """<h2>Inside Westgate Business Hub</h2><ol><li>Park in the Westgate car park and walk in through <strong>Main Entrance 2</strong> (look for the large red bear statue in front of the building).</li><li>Take the <strong>elevator right behind the entrance</strong> up to the <strong>2nd floor</strong>.</li><li>Follow the corridor: <strong>left, left, right, left, right</strong>. Clinic 317 is Enhanced Dental Clinic.</li></ol>""" + IMG["en"] + """<p>Lost inside the building? Call or WhatsApp %s and reception will guide you.</p>""" % TEL
INSIDE_AR = """<h2>جوه ويست جيت بيزنس هب</h2><ol><li>اركن في جراج ويست جيت وادخل من <strong>المدخل الرئيسي 2</strong> (اللي قدامه تمثال الدبدوب الأحمر الكبير).</li><li>اطلع بـ<strong>الأسانسير اللي ورا المدخل على طول</strong> لحد <strong>الدور التاني</strong>.</li><li>امشي في الطرقة: <strong>شمال، شمال، يمين، شمال، يمين</strong>. عيادة 317 هي عيادة إنهانسد.</li></ol>""" + IMG["ar"] + """<p>تُهت جوه المبنى؟ كلمنا أو ابعت واتساب على %s والاستقبال هيوصفلك.</p>""" % TEL

VISIT_EN = """<h2>Before you come</h2><ul><li><strong>Hours:</strong> Saturday to Thursday, 2 PM to 10 PM. Friday closed.</li><li><strong>Book first</strong> on WhatsApp or by phone on %s so you are seen on time.</li><li><strong>Bring</strong> any previous X-rays or reports, or send them on WhatsApp.</li><li><strong>Emergency at night?</strong> Our emergency line answers 24/7 by phone and WhatsApp. Call before you set off; outside hours a dentist arranges to open the clinic. If your face or neck swelling is spreading fast, or you have trouble swallowing or breathing, go to the nearest hospital emergency department.</li></ul>""" % TEL
VISIT_AR = """<h2>قبل ما تيجي</h2><ul><li><strong>المواعيد:</strong> السبت للخميس من 2 الضهر لـ 10 بالليل، والجمعة إجازة.</li><li><strong>احجز الأول</strong> على واتساب أو تليفون %s عشان تدخل في ميعادك.</li><li><strong>هات معاك</strong> أي أشعة أو تقارير قديمة، أو ابعتها على واتساب.</li><li><strong>حالة طارئة بالليل؟</strong> خط الطوارئ بيرد 24 ساعة بالتليفون والواتساب. كلمنا قبل ما تتحرك، وبعد المواعيد الدكتور بيرتب ويفتحلك العيادة. لو فيه ورم في الوش أو الرقبة بيكبر بسرعة، أو صعوبة في البلع أو النفس، روح أقرب طوارئ مستشفى فورًا.</li></ul>""" % TEL

BTN_EN = '<p><a href="%s" target="_blank" rel="noopener" style="color:var(--gold)">Open live directions in Google Maps</a> (shows the real driving time with today\'s traffic).</p>' % GDIR
BTN_AR = '<p><a href="%s" target="_blank" rel="noopener" style="color:var(--gold)">افتح الاتجاهات على خرائط جوجل</a> (هتوريك وقت الطريق الفعلي بزحمة النهارده).</p>' % GDIR

ARTICLES = {
 "dentist-near-al-hosary-6th-of-october": {"parent": "dentist-6th-of-october",
  "en": {"title": "Dentist near Al Hosary and the Central Axis: Directions",
   "seo_title": "Dentist near Al Hosary Mosque, 6th of October | Enhanced",
   "desc": "Coming from Al Hosary, the Central Axis or the 8th District? Enhanced Dental Clinic is about 3 km away by road at Westgate. Route, parking, hours.",
   "parent_name": "Dentist in 6th of October", "more": "All clinic details: location, hours, specialists",
   "lead": "In short: Enhanced Dental Clinic is about 1.3 km east of Al Hosary Mosque in a straight line, or roughly 3 km by road: head east along the Central Axis, join the 26th of July Corridor, and Westgate Business Hub is just off it in the 1st District. Outside rush hour the drive is usually under 10 minutes. Below: the route, where to park, how to find clinic 317 inside the building, and what to bring.",
   "img": "clinic-reception",
   "body": """<h2>The route from Al Hosary</h2><ol><li>From the Al Hosary Mosque area, get onto the <strong>Central Axis (المحور المركزي)</strong> heading east, towards the 26th of July Corridor.</li><li>Merge onto the <strong>26th of July Corridor</strong> for a few hundred metres.</li><li>Turn right off the corridor towards <strong>Westgate Business Hub</strong> in the 1st District, next to Family Mall.</li></ol>
<p>Road distance from the mosque is about 2.7 km. From the 3rd District side of the Central Axis or from inside the 8th District it is about 4 km, because you loop through the Central Axis before joining the corridor. Distances are from OpenStreetMap routing (December 2026); traffic, especially in the evening, can change the time.</p>""" + BTN_EN + """
<h2>Also close by from</h2><ul><li><strong>8th District</strong> and the <strong>Central Residential Area</strong> around Al Hosary.</li><li><strong>9th District</strong>, further west along the same route.</li><li><strong>2nd and 3rd Districts</strong> south of the Central Axis.</li></ul>
<p>If you live in these areas you are often closer to the clinics on the Central Axis itself, and that may be the right choice for a quick check-up. Patients usually make the extra few minutes' drive to us for a specific reason: a specialist for their treatment (a dedicated endodontist for root canals, an oral surgeon for implants and wisdom teeth, orthodontists, and a pediatric dentist), a written plan and price before any work, evening hours until 10 PM, and a 24/7 emergency line. <a href="doctors.html">Meet the dentists</a> · <a href="dental-prices.html">See prices</a>.</p>
""" + INSIDE_EN + VISIT_EN,
   "faqs": [("How far is Enhanced Dental Clinic from Al Hosary Mosque?", "About 1.3 km in a straight line and roughly 2.7 km by road, via the Central Axis and the 26th of July Corridor. Outside rush hour the drive is usually under 10 minutes."),
            ("Where exactly is the clinic?", "Westgate Business Hub, Main Entrance 2, 2nd floor, clinic 317, 1st District, 6th of October, Giza, next to Family Mall and close to the 26th of July Corridor."),
            ("Is there parking?", "Yes. Westgate Business Hub has a car park."),
            ("Are you open in the evening?", "Yes. Saturday to Thursday from 2 PM to 10 PM. Friday is closed, and the emergency line answers 24/7 on 010 33522085."),
            ("Do I need an appointment?", "Booking first on WhatsApp or by phone on 010 33522085 is best so you are seen on time. For pain or an emergency, call before you set off.")],
   "read_next": [("dentist-6th-of-october.html", "Dentist in 6th of October"), ("dentist-near-mall-of-arabia-6th-of-october.html", "Dentist near Mall of Arabia and the 7th District"), ("emergency-dental-care.html", "Emergency dental care"), ("how-to-choose-a-dentist-6th-of-october.html", "How to choose a dentist in 6th of October")],
   "sources": [GMAP, OSM]},
  "ar": {"title": "دكتور أسنان قريب من الحصري والمحور المركزي: إزاي توصل",
   "seo_title": "دكتور أسنان قريب من مسجد الحصري، 6 أكتوبر | إنهانسد",
   "desc": "جاي من الحصري أو المحور المركزي أو الحي الثامن؟ عيادة إنهانسد على بعد حوالي 3 كم بالعربية في ويست جيت. الطريق والركن والمواعيد.",
   "parent_name": "دكتور أسنان في 6 أكتوبر", "more": "كل تفاصيل العيادة: العنوان والمواعيد والأخصائيين",
   "lead": "باختصار: عيادة إنهانسد على بعد حوالي 1.3 كم شرق مسجد الحصري في خط مستقيم، وحوالي 3 كم بالعربية: امشي على المحور المركزي ناحية الشرق، وادخل محور 26 يوليو، وويست جيت بيزنس هب على جنبه في الحي الأول. بره وقت الزحمة الطريق غالبًا أقل من 10 دقايق. تحت هتلاقي الطريق، وتركن فين، وتوصل لعيادة 317 جوه المبنى إزاي، وتجيب معاك إيه.",
   "img": "clinic-reception",
   "body": """<h2>الطريق من الحصري</h2><ol><li>من منطقة مسجد الحصري، اطلع على <strong>المحور المركزي</strong> ناحية الشرق، في اتجاه محور 26 يوليو.</li><li>ادخل على <strong>محور 26 يوليو</strong> كام مية متر.</li><li>اطلع يمين من المحور ناحية <strong>ويست جيت بيزنس هب</strong> في الحي الأول، جنب فاميلي مول.</li></ol>
<p>المسافة بالعربية من المسجد حوالي 2.7 كم. ومن ناحية الحي التالت على المحور المركزي أو من جوه الحي التامن حوالي 4 كم، لأنك بتلف على المحور المركزي قبل ما تدخل 26 يوليو. المسافات من خرائط OpenStreetMap (ديسمبر 2026)، والزحمة خصوصًا بالليل ممكن تغير الوقت.</p>""" + BTN_AR + """
<h2>وقريبة كمان من</h2><ul><li><strong>الحي التامن</strong> و<strong>المنطقة السكنية المركزية</strong> حوالين الحصري.</li><li><strong>الحي التاسع</strong>، أبعد شوية غرب على نفس الطريق.</li><li><strong>الحي التاني والتالت</strong> جنوب المحور المركزي.</li></ul>
<p>لو ساكن في المناطق دي، ساعات بتبقى أقرب لعيادات على المحور المركزي نفسه، وده ممكن يكون الاختيار الصح لكشف سريع. المرضى اللي بيسوقوا الكام دقيقة الزيادة لينا غالبًا بيكون عندهم سبب محدد: أخصائي للعلاج اللي محتاجينه (أخصائي علاج جذور للعصب، وجراح فم للزراعة وضروس العقل، وأخصائيين تقويم، وطبيبة أسنان أطفال)، وخطة وسعر مكتوبين قبل أي شغل، ومواعيد لحد 10 بالليل، وخط طوارئ 24 ساعة. <a href="doctors.html">اعرف الدكاترة</a> · <a href="dental-prices.html">شوف الأسعار</a>.</p>
""" + INSIDE_AR + VISIT_AR,
   "faqs": [("عيادة إنهانسد بعيدة قد إيه عن مسجد الحصري؟", "حوالي 1.3 كم في خط مستقيم وحوالي 2.7 كم بالعربية، عن طريق المحور المركزي ومحور 26 يوليو. بره وقت الزحمة الطريق غالبًا أقل من 10 دقايق."),
            ("العيادة فين بالظبط؟", "ويست جيت بيزنس هب، المدخل الرئيسي 2، الدور التاني، عيادة 317، الحي الأول، 6 أكتوبر، الجيزة، جنب فاميلي مول وقريب من محور 26 يوليو."),
            ("فيه مكان أركن فيه؟", "أيوه، فيه جراج في ويست جيت بيزنس هب."),
            ("مفتوحين بالليل؟", "أيوه، من السبت للخميس من 2 الضهر لـ 10 بالليل. الجمعة إجازة، وخط الطوارئ بيرد 24 ساعة على 010 33522085."),
            ("لازم أحجز الأول؟", "الأفضل تحجز على واتساب أو تليفون 010 33522085 عشان تدخل في ميعادك. ولو عندك وجع أو حالة طارئة، كلمنا قبل ما تتحرك.")],
   "read_next": [("dentist-6th-of-october.html", "دكتور أسنان في 6 أكتوبر"), ("dentist-near-mall-of-arabia-6th-of-october.html", "دكتور أسنان قريب من مول العرب والحي السابع"), ("emergency-dental-care.html", "طوارئ الأسنان"), ("how-to-choose-a-dentist-6th-of-october.html", "إزاي تختار دكتور أسنان في 6 أكتوبر")],
   "sources": [GMAP, OSM]}},

 "dentist-near-mall-of-arabia-6th-of-october": {"parent": "dentist-6th-of-october",
  "en": {"title": "Dentist near Mall of Arabia and the 7th District: Directions",
   "seo_title": "Dentist near Mall of Arabia & 7th District, October | Enhanced",
   "desc": "Coming from Mall of Arabia or the 7th District? Enhanced Dental Clinic is about 5 km by road along the 26th of July Corridor. Route, parking, hours.",
   "parent_name": "Dentist in 6th of October", "more": "All clinic details: location, hours, specialists",
   "lead": "In short: Enhanced Dental Clinic is about 2.7 km south of Mall of Arabia in a straight line, or roughly 5 km by road along the 26th of July Corridor. Westgate Business Hub is just off the corridor in the 1st District, next to Family Mall. Outside rush hour the drive is usually around 10 minutes. Below: the route, where to park, how to find clinic 317 inside the building, and what to bring.",
   "img": "clinic-reception",
   "body": """<h2>The route from Mall of Arabia</h2><ol><li>From Mall of Arabia, join the <strong>26th of July Corridor</strong> heading south, away from Sheikh Zayed and Juhayna Square.</li><li>Stay on the corridor (or its service road) for about 3.5 km.</li><li>Turn right off the corridor towards <strong>Westgate Business Hub</strong> in the 1st District, next to Family Mall.</li></ol>
<p>Road distance from the mall is about 4.7 km. Distances are from OpenStreetMap routing (December 2026); the corridor can be slow in the evening, so check live traffic before you leave.</p>""" + BTN_EN + """
<h2>Coming from the 7th District</h2><p>From the residential neighbourhoods of the <strong>7th District</strong> west of the mall, including compounds such as Dara Gardens and Gardenia, most routes take you either down the 26th of July Corridor or across to the <strong>Central Axis</strong> and then onto the corridor. Either way it is usually about 3 to 5 km. If you are coming from <strong>Sheikh Zayed</strong>, see <a href="dentist-sheikh-zayed.html">directions from Sheikh Zayed</a>.</p>
<p>There are dental clinics closer to the mall, and for a routine check-up the nearest good clinic is often the sensible choice. Patients usually make the drive to us for a specific reason: a specialist for their treatment (a dedicated endodontist for root canals, an oral surgeon for implants and wisdom teeth, orthodontists, and a pediatric dentist), a written plan and price before any work, evening hours until 10 PM, and a 24/7 emergency line. <a href="doctors.html">Meet the dentists</a> · <a href="dental-prices.html">See prices</a>.</p>
""" + INSIDE_EN + VISIT_EN,
   "faqs": [("How far is Enhanced Dental Clinic from Mall of Arabia?", "About 2.7 km in a straight line and roughly 4.7 km by road along the 26th of July Corridor. Outside rush hour the drive is usually around 10 minutes."),
            ("Where exactly is the clinic?", "Westgate Business Hub, Main Entrance 2, 2nd floor, clinic 317, 1st District, 6th of October, Giza, next to Family Mall and close to the 26th of July Corridor."),
            ("Is there parking?", "Yes. Westgate Business Hub has a car park."),
            ("Are you open in the evening?", "Yes. Saturday to Thursday from 2 PM to 10 PM. Friday is closed, and the emergency line answers 24/7 on 010 33522085."),
            ("Do you treat children?", "Yes. Dr. Fatma Hesham is our pediatric dentist, and visits go at the child's pace.")],
   "read_next": [("dentist-6th-of-october.html", "Dentist in 6th of October"), ("dentist-near-al-hosary-6th-of-october.html", "Dentist near Al Hosary and the Central Axis"), ("dentist-sheikh-zayed.html", "Dentist near Sheikh Zayed"), ("emergency-dental-care.html", "Emergency dental care")],
   "sources": [GMAP, OSM]},
  "ar": {"title": "دكتور أسنان قريب من مول العرب والحي السابع: إزاي توصل",
   "seo_title": "دكتور أسنان قريب من مول العرب والحي السابع، أكتوبر | إنهانسد",
   "desc": "جاي من مول العرب أو الحي السابع أو الكمبوندات اللي حواليه؟ عيادة إنهانسد على بعد حوالي 5 كم بالعربية على محور 26 يوليو. الطريق والركن والمواعيد.",
   "parent_name": "دكتور أسنان في 6 أكتوبر", "more": "كل تفاصيل العيادة: العنوان والمواعيد والأخصائيين",
   "lead": "باختصار: عيادة إنهانسد على بعد حوالي 2.7 كم جنوب مول العرب في خط مستقيم، وحوالي 5 كم بالعربية على محور 26 يوليو. ويست جيت بيزنس هب على جنب المحور في الحي الأول، جنب فاميلي مول. بره وقت الزحمة الطريق غالبًا حوالي 10 دقايق. تحت هتلاقي الطريق، وتركن فين، وتوصل لعيادة 317 جوه المبنى إزاي، وتجيب معاك إيه.",
   "img": "clinic-reception",
   "body": """<h2>الطريق من مول العرب</h2><ol><li>من مول العرب، اطلع على <strong>محور 26 يوليو</strong> ناحية الجنوب، عكس اتجاه الشيخ زايد وميدان جهينة.</li><li>كمّل على المحور (أو الطريق الجانبي بتاعه) حوالي 3.5 كم.</li><li>اطلع يمين من المحور ناحية <strong>ويست جيت بيزنس هب</strong> في الحي الأول، جنب فاميلي مول.</li></ol>
<p>المسافة بالعربية من المول حوالي 4.7 كم. المسافات من خرائط OpenStreetMap (ديسمبر 2026)، والمحور ممكن يبقى زحمة بالليل، فشوف الزحمة قبل ما تتحرك.</p>""" + BTN_AR + """
<h2>جاي من الحي السابع</h2><p>من مناطق <strong>الحي السابع</strong> السكنية غرب المول، ومنها كمبوندات زي دارة جاردنز وجاردينيا، أغلب الطرق بتنزلك يا إما على محور 26 يوليو على طول، يا إما بتعدي على <strong>المحور المركزي</strong> وبعدين تدخل المحور. في الحالتين المسافة غالبًا من 3 لـ 5 كم. ولو جاي من <strong>الشيخ زايد</strong>، شوف <a href="dentist-sheikh-zayed.html">الطريق من الشيخ زايد</a>.</p>
<p>فيه عيادات أسنان أقرب للمول، وفي الكشف العادي أقرب عيادة كويسة غالبًا هي الاختيار المنطقي. المرضى اللي بيسوقوا لينا غالبًا بيكون عندهم سبب محدد: أخصائي للعلاج اللي محتاجينه (أخصائي علاج جذور للعصب، وجراح فم للزراعة وضروس العقل، وأخصائيين تقويم، وطبيبة أسنان أطفال)، وخطة وسعر مكتوبين قبل أي شغل، ومواعيد لحد 10 بالليل، وخط طوارئ 24 ساعة. <a href="doctors.html">اعرف الدكاترة</a> · <a href="dental-prices.html">شوف الأسعار</a>.</p>
""" + INSIDE_AR + VISIT_AR,
   "faqs": [("عيادة إنهانسد بعيدة قد إيه عن مول العرب؟", "حوالي 2.7 كم في خط مستقيم وحوالي 4.7 كم بالعربية على محور 26 يوليو. بره وقت الزحمة الطريق غالبًا حوالي 10 دقايق."),
            ("العيادة فين بالظبط؟", "ويست جيت بيزنس هب، المدخل الرئيسي 2، الدور التاني، عيادة 317، الحي الأول، 6 أكتوبر، الجيزة، جنب فاميلي مول وقريب من محور 26 يوليو."),
            ("فيه مكان أركن فيه؟", "أيوه، فيه جراج في ويست جيت بيزنس هب."),
            ("مفتوحين بالليل؟", "أيوه، من السبت للخميس من 2 الضهر لـ 10 بالليل. الجمعة إجازة، وخط الطوارئ بيرد 24 ساعة على 010 33522085."),
            ("بتعالجوا أطفال؟", "أيوه، د. فاطمة هشام طبيبة أسنان أطفال، والزيارة بتمشي على راحة الطفل.")],
   "read_next": [("dentist-6th-of-october.html", "دكتور أسنان في 6 أكتوبر"), ("dentist-near-al-hosary-6th-of-october.html", "دكتور أسنان قريب من الحصري والمحور المركزي"), ("dentist-sheikh-zayed.html", "دكتور أسنان قريب من الشيخ زايد"), ("emergency-dental-care.html", "طوارئ الأسنان")],
   "sources": [GMAP, OSM]}},
}

# Links in from pages that already list nearby areas (existing "Read next" lists or a gold link).
LINKS = [
 ("emergency-dental-care", "dentist-near-al-hosary-6th-of-october"),
 ("how-to-choose-a-dentist-6th-of-october", "dentist-near-al-hosary-6th-of-october"),
 ("how-to-choose-a-dentist-6th-of-october", "dentist-near-mall-of-arabia-6th-of-october"),
]

AREAS = {
 "en": ('<p>Coming from nearby? Directions from <a href="dentist-near-al-hosary-6th-of-october.html" style="color:var(--gold)">Al Hosary and the Central Axis</a> · '
        '<a href="dentist-near-mall-of-arabia-6th-of-october.html" style="color:var(--gold)">Mall of Arabia and the 7th District</a> · '
        '<a href="dentist-sheikh-zayed.html" style="color:var(--gold)">Sheikh Zayed</a></p>', "<h2>Questions patients ask</h2>"),
 "ar": ('<p>جاي من منطقة قريبة؟ الطريق من <a href="dentist-near-al-hosary-6th-of-october.html" style="color:var(--gold)">الحصري والمحور المركزي</a> · '
        '<a href="dentist-near-mall-of-arabia-6th-of-october.html" style="color:var(--gold)">مول العرب والحي السابع</a> · '
        '<a href="dentist-sheikh-zayed.html" style="color:var(--gold)">الشيخ زايد</a></p>', "<h2>أسئلة شائعة</h2>"),
}


def link_location_pages(root):
    # The 6th of October and Sheikh Zayed pages have no "Read next" list: add the area links before their FAQ.
    for lang, prefix in (("ar", ""), ("en", "en/")):
        para, anchor = AREAS[lang]
        for page in ("dentist-6th-of-october.html", "dentist-sheikh-zayed.html"):
            f = os.path.join(root, prefix, page)
            if not os.path.exists(f):
                continue
            t = open(f, encoding="utf-8").read()
            if "dentist-near-al-hosary-6th-of-october.html" in t or anchor not in t:
                continue
            p = para if page == "dentist-6th-of-october.html" else para.replace(
                ' · <a href="dentist-sheikh-zayed.html" style="color:var(--gold)">Sheikh Zayed</a>', "").replace(
                ' · <a href="dentist-sheikh-zayed.html" style="color:var(--gold)">الشيخ زايد</a>', "")
            open(f, "w", encoding="utf-8").write(t.replace(anchor, p + anchor, 1))


SRC_NOTE = {
 "en": ("Independent sources with general information about this treatment. Not a substitute for an examination.",
        "Maps used for the routes and distances on this page."),
 "ar": ("مصادر مستقلة (باللغة الإنجليزية) لمعلومات عامة عن العلاج. وهي ليست بديلًا عن الكشف.",
        "الخرائط اللي استخدمناها للطرق والمسافات في الصفحة دي."),
}

CONTACT = {
 "en": ("Westgate is close to the 26th of July Corridor, Family Mall and 6th of October University.",
        ' Directions from <a href="dentist-near-al-hosary-6th-of-october.html">Al Hosary</a>, <a href="dentist-near-mall-of-arabia-6th-of-october.html">Mall of Arabia</a> and <a href="dentist-sheikh-zayed.html">Sheikh Zayed</a>.'),
 "ar": ("ويست جيت قريب من محور 26 يوليو وفاميلي مول وجامعة 6 أكتوبر.",
        ' الطريق من <a href="dentist-near-al-hosary-6th-of-october.html">الحصري</a> و<a href="dentist-near-mall-of-arabia-6th-of-october.html">مول العرب</a> و<a href="dentist-sheikh-zayed.html">الشيخ زايد</a>.'),
}


def finish(root):
    for lang, prefix in (("ar", ""), ("en", "en/")):
        old, new = SRC_NOTE[lang]
        for slug in ARTICLES:
            f = os.path.join(root, prefix, slug + ".html")
            t = open(f, encoding="utf-8").read()
            open(f, "w", encoding="utf-8").write(t.replace(old, new))
        anchor, add = CONTACT[lang]
        f = os.path.join(root, prefix, "contact.html")
        if os.path.exists(f):
            t = open(f, encoding="utf-8").read()
            if "dentist-near-al-hosary-6th-of-october.html" not in t and anchor in t:
                open(f, "w", encoding="utf-8").write(t.replace(anchor, anchor + add, 1))


if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "public"
    L.run(root, ARTICLES, LINKS)
    link_location_pages(root)
    finish(root)

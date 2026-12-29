"""29 Dec 2026: visitor pages (AR, EN) gain a veneers/crowns/implants table, a travel table and seven questions; one
address form (Office CL317) in structured data, footers and contact blocks; New Zayed and Giza as areas served; clinic
data lists Dr. Atef as implant dentist (own page unchanged); llms.txt gains visitor and travel facts. Prices, visits and
distances are those already on the site. Idempotent; stops the build on a missing anchor."""
import sys, re, json, html, pathlib
from urllib.parse import quote_plus

root = pathlib.Path(sys.argv[1])
DAY, MARK, GOLD = "2026-12-29", "<!--visitor-compare-->", 'style="color:var(--gold)"'
def die(m): sys.exit("visitor tables: " + m)
def once(s, old, new, why):
    if s.count(old) != 1: die(f"{why}: anchor found {s.count(old)} times")
    return s.replace(old, new)
def table(head, rows):
    h = "".join(f'<th scope="col">{c}</th>' for c in head)
    b = "".join(f'<tr><th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return f'<div style="overflow-x:auto"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'
def route(origin, label):
    return (f'<a href="https://www.google.com/maps/dir/?api=1&amp;origin={quote_plus(origin)}&amp;destination=29.973835%2C30.957036'
            f'&amp;destination_place_id=ChIJvfYyawBXWBQRUVuQn_mC864" target="_blank" rel="noopener" {GOLD}>{label}</a>')

O = ["Sphinx International Airport", "Cairo International Airport", "Mall of Arabia Egypt", "ZED Sheikh Zayed", "Beverly Hills Sheikh Zayed",
     "Allegria Sheikh Zayed", "New Zayed City Egypt", "Grand Egyptian Museum", "Pyramids of Giza", "Marriott Mena House Cairo",
     "Hyatt Regency Cairo West", "Hilton Pyramids Golf", "Movenpick Hotel Cairo Media City", "Tahrir Square Cairo"]
KM = [16, 46, 2.7, 9, None, None, None, 16, 17, 17, 12, None, None, 28]

EN = dict(file="en/dental-care-for-visitors-to-egypt.html", shown="Last updated: 29 December 2026",
  before="<!--visitor-plan-->",
  h="Veneers, crowns or implants: which fits your trip?",
  intro="Use this table to plan. The right treatment, the number of visits and the final price are confirmed after an examination and X-ray at the clinic.",
  head=["", "Veneers", "Crowns", "Implants"],
  rows=[
    ["Purpose", "Changes the colour or shape of a healthy front tooth", "Covers and protects a weak, broken or root-treated tooth", "Replaces a missing tooth from the root"],
    ["Usually suits you if", "The front teeth are sound, and the concern is stains, chips, small gaps or shape", "The tooth has a large filling or a fracture, or has had a root canal", "A tooth is missing or cannot be saved, and an X-ray shows enough healthy bone"],
    ["Usually not the first choice if", "You have untreated decay or gum disease, heavy grinding, or crowded teeth that need straightening first", "The tooth is healthy and only the colour bothers you", "Gum disease is untreated, the bone is too thin without a graft, or your health or medicines need a review first"],
    ["Clinic visits", "Composite: often 1. E.max: 2 to 3", "Usually 2", "At least 2 stages, on 2 trips"],
    ["Days to allow in Egypt", "Composite: often the same day. E.max: ideally 10 days to 2 weeks", "Ideally 10 days to 2 weeks", "Ask us before you book either trip. Healing between them usually takes 3 to 6 months"],
    ["Can one trip finish it?", "Often", "Often", "Usually no. A tooth can be fitted sooner only in suitable cases, decided after the examination and X-ray"],
    ["Effect on the tooth", "E.max usually removes a thin layer of enamel, which is permanent", "The tooth is shaped on all sides, which is permanent", "Minor surgery under local anaesthetic. The neighbouring teeth are not cut"],
    ["Published price, December 2026", "Composite from EGP 2,500 per tooth. E.max EGP 5,000 per tooth", "Zirconia: EGP 3,400 (Korean) or EGP 5,400 (German)", "Implant with German zirconia crown: EGP 12,500 to 31,500, by system. Bone graft extra"],
    ["Who treats you", "Dr. Shada Gamal", "Dr. Shada Gamal", "Dr. Mahmoud Atef"]],
  after="If you need one implant and rarely visit Egypt, the cost of two trips can cancel out the difference in price. Travelling makes more sense when several teeth need treatment, or when you already visit regularly.",
  dist_h="<h2>How far we are from the Pyramids and your hotel</h2>", dist_new="How far we are from the airport, Sheikh Zayed and the Pyramids",
  dhead=["From", "Straight line", "Good to know", "Live route"], km=lambda k: f"About {k} km" if k else "Check the live route", maps="Google Maps",
  places=[("Sphinx International Airport (SPX)", "The nearest airport to the clinic"), ("Cairo International Airport (CAI)", "Across the city, so allow extra time for traffic"),
    ("Mall of Arabia", "4.7 km by road, about 10 minutes outside rush hour"), ("Central Sheikh Zayed (including ZED)", "Join the 26th of July Corridor towards 6th of October City"),
    ("Beverly Hills, Sheikh Zayed", "Near Juhayna Square and the 26th of July Corridor"), ("Allegria, Sheikh Zayed", "Entrance from the Cairo-Alexandria Desert Road"),
    ("New Zayed", "West of Sheikh Zayed"), ("Grand Egyptian Museum", "A morning visit and an afternoon appointment fit in one day"),
    ("Pyramids of Giza", "A morning visit and an afternoon appointment fit in one day"), ("Marriott Mena House", "Beside the Pyramids"),
    ("Hyatt Regency Cairo West", "Pyramids Heights"), ("Hilton Pyramids Golf", "Dreamland, in 6th of October City"),
    ("Mövenpick Cairo Media City", "In 6th of October City"), ("Tahrir Square, central Cairo", "Across the river, so allow extra time for traffic")],
  addr=[("Westgate Business Hub, 2nd floor, clinic 317, 1st District, 6th of October City, Giza", "Office CL317, 2nd Floor, Westgate Business Hub, 26th of July Corridor, 6th of October City, Giza")],
  faq=[
    ("Is there a dental clinic near Sphinx International Airport?", "Yes. Enhanced Dental Clinic in 6th of October City is about 16 km from Sphinx International Airport (SPX) in a straight line. The drive is longer and depends on traffic, so check live directions when you land. Sphinx Square in Mohandessin is a different place, closer to central Cairo."),
    ("Is there an English-speaking dentist near Sheikh Zayed?", "Yes. Enhanced Dental Clinic sees patients in English and Arabic at Westgate Business Hub in 6th of October City, about 9 km from central Sheikh Zayed in a straight line. You can book in English on WhatsApp at +20 10 33522085. It is open Saturday to Thursday, 2 PM to 10 PM."),
    ("How long do I need to stay in Egypt for veneers or crowns?", "Ideally 10 days to 2 weeks. E.max veneers usually take two to three visits and crowns usually two, because a laboratory makes them between appointments. Composite veneers are built directly on the tooth and often take one visit. Message us before you book flights."),
    ("How many trips to Egypt do dental implants need?", "Usually two. The implant is placed on the first trip, then the bone heals for about 3 to 6 months while you are at home. The final crown is made and fitted on the second trip. A tooth can be fitted sooner in suitable cases, decided only after an examination and X-ray."),
    ("How much do veneers, crowns and implants cost at Enhanced?", "In December 2026, composite veneers start from EGP 2,500 and E.max veneers are EGP 5,000 per tooth. Zirconia crowns are EGP 3,400 or EGP 5,400. One implant with a German zirconia crown is EGP 12,500 to 31,500, depending on the implant system. A bone graft, if needed, is extra. The check-up with X-ray is EGP 500."),
    ("Should I choose a veneer, a crown or an implant?", "It depends on the condition of the tooth. A veneer changes the look of a healthy front tooth. A crown protects a tooth that is weak, broken or root-treated. An implant replaces a tooth that is missing or cannot be saved. An examination and X-ray decide which is suitable, and sometimes whitening or a filling is enough."),
    ("What happens if I have a problem after I fly home?", "Message us on WhatsApp and describe what you feel. Some problems need a dentist near you to see you in person, so take home copies of your X-rays and the names of the materials used, including the implant system and size. Go to a hospital emergency department straight away for spreading swelling, a high fever, or difficulty breathing or swallowing."),
  ])

AR = dict(file="dental-care-for-visitors-to-egypt.html", shown="آخر تحديث: 29 ديسمبر 2026",
  before="<h2>قبل ما تيجي</h2>",
  h="فينير ولا طربوش ولا زراعة: إيه اللي يناسب إجازتك؟",
  intro="استخدم الجدول ده علشان تخطط. العلاج المناسب وعدد الزيارات والسعر النهائي بيتأكدوا بعد الكشف والأشعة في العيادة.",
  head=["", "الفينير", "الطربوش (التاج)", "الزراعة"],
  rows=[
    ["بيعمل إيه", "بيغيّر لون أو شكل سنة أمامية سليمة", "بيغطي ويحمي سنة ضعيفة أو مكسورة أو معمول لها حشو عصب", "بتعوّض سنة مفقودة من الجذر"],
    ["غالبًا يناسبك لو", "سنانك الأمامية سليمة، والمشكلة تصبغات أو كسر بسيط أو فراغات صغيرة أو الشكل", "السنة فيها حشو كبير أو كسر أو معمول لها حشو عصب", "السنة مفقودة أو ماينفعش تتعالج، والأشعة بتوضح إن العظم السليم كفاية"],
    ["غالبًا مش أول اختيار لو", "عندك تسوس أو التهاب لثة لسه ماتعالجش، أو بتجز على سنانك جامد، أو سنانك متزاحمة ومحتاجة تقويم الأول", "السنة سليمة واللي مضايقك لونها بس", "عندك التهاب لثة لسه ماتعالجش، أو العظم قليل ومحتاج ترقيع، أو حالتك الصحية أو أدويتك محتاجة مراجعة الأول"],
    ["عدد الزيارات", "كومبوزيت: غالبًا زيارة. إي ماكس: من 2 لـ 3", "غالبًا زيارتين", "مرحلتين على الأقل، في سفرتين"],
    ["المدة اللي تحسبها في مصر", "كومبوزيت: غالبًا نفس اليوم. إي ماكس: يُفضّل 10 أيام لأسبوعين", "يُفضّل 10 أيام لأسبوعين", "اسألنا قبل ما تحجز أي سفرة. الالتئام بينهم غالبًا من 3 لـ 6 شهور"],
    ["يخلص في سفرة واحدة؟", "غالبًا أيوه", "غالبًا أيوه", "غالبًا لأ. تركيب سنة أسرع ممكن في حالات مناسبة بس، والقرار بعد الكشف والأشعة"],
    ["تأثيره على السنة", "الإي ماكس غالبًا بيحتاج برد طبقة رفيعة من المينا، وده دائم", "السنة بتتبرد من كل الجوانب، وده دائم", "جراحة بسيطة ببنج موضعي، ومن غير برد السنان اللي جنبها"],
    ["السعر المنشور، ديسمبر 2026", "كومبوزيت من 2,500 جنيه للسن. إي ماكس 5,000 جنيه للسن", "زيركون: 3,400 جنيه (كوري) أو 5,400 جنيه (ألماني)", "الزرعة مع تاج زيركون ألماني: من 12,500 لـ 31,500 جنيه حسب النظام. ترقيع العظم بحساب منفصل"],
    ["مين بيعالجك", "د. شذى جمال", "د. شذى جمال", "د. محمود عاطف"]],
  after="لو محتاج زرعة واحدة ونادرًا ما بتيجي مصر، تكلفة السفر مرتين ممكن تضيّع فرق السعر. السفر بيفرق أكتر لما تكون محتاج علاج لكذا سنة، أو بتيجي مصر بانتظام.",
  dist_h="<h2>بُعدنا عن الأهرامات ووسط القاهرة</h2>", dist_new="بُعدنا عن المطار والشيخ زايد والأهرامات",
  dhead=["من", "في خط مستقيم", "معلومة تفيدك", "الطريق دلوقتي"], km=lambda k: f"حوالي {k} كم" if k else "شوف الطريق على الخريطة", maps="جوجل ماب",
  places=[("مطار سفنكس الدولي (SPX)", "أقرب مطار للعيادة"), ("مطار القاهرة الدولي (CAI)", "في الناحية التانية من المدينة، فاحسب وقت زيادة للزحمة"),
    ("مول العرب", "4.7 كم بالعربية، حوالي 10 دقايق في غير وقت الزحمة"), ("وسط الشيخ زايد (ومنه ZED)", "خد محور 26 يوليو في اتجاه 6 أكتوبر"),
    ("بيفرلي هيلز، الشيخ زايد", "قريب من ميدان جهينة ومحور 26 يوليو"), ("أليجريا، الشيخ زايد", "المدخل من طريق القاهرة الإسكندرية الصحراوي"),
    ("زايد الجديدة", "غرب الشيخ زايد"), ("المتحف المصري الكبير", "تقدر تزوره الصبح وتيجي ميعادك بعد الضهر"),
    ("أهرامات الجيزة", "تقدر تزورها الصبح وتيجي ميعادك بعد الضهر"), ("ماريوت مينا هاوس", "جنب الأهرامات"),
    ("حياة ريجنسي كايرو ويست", "بيراميدز هايتس"), ("هيلتون بيراميدز جولف", "دريم لاند، في 6 أكتوبر"),
    ("موفنبيك القاهرة مدينة الإنتاج الإعلامي", "في 6 أكتوبر"), ("ميدان التحرير، وسط القاهرة", "بعد النيل، فاحسب وقت زيادة للزحمة")],
  addr=[("ويست جيت بيزنس هب، الدور التاني، عيادة 317، الحي الأول، 6 أكتوبر، الجيزة", "مكتب CL317، الدور التاني، ويست جيت بيزنس هب، محور 26 يوليو، 6 أكتوبر، الجيزة")],
  faq=[
    ("فيه عيادة أسنان قريبة من مطار سفنكس؟", "أيوه. عيادة إنهانسد في 6 أكتوبر على بُعد حوالي 16 كم من مطار سفنكس الدولي في خط مستقيم. المشوار بالعربية أطول وبيختلف حسب الزحمة، فشوف جوجل ماب لما توصل. وخد بالك إن ميدان سفنكس في المهندسين مكان تاني، أقرب لوسط القاهرة."),
    ("فيه دكتور أسنان بيتكلم إنجليزي قريب من الشيخ زايد؟", "أيوه. عيادة إنهانسد بتستقبلك بالعربي والإنجليزي في ويست جيت بيزنس هب في 6 أكتوبر، على بُعد حوالي 9 كم من وسط الشيخ زايد في خط مستقيم. احجز على واتساب 010 33522085. العيادة فاتحة من السبت للخميس، من 2 الضهر لـ 10 بالليل."),
    ("محتاج أقعد في مصر قد إيه علشان الفينير أو الطرابيش؟", "يُفضّل من 10 أيام لأسبوعين. فينير الإي ماكس غالبًا من زيارتين لـ 3، والطرابيش غالبًا زيارتين، لأن المعمل بيجهزهم بين الزيارات. الفينير الكومبوزيت بيتعمل على السنة مباشرة وغالبًا في زيارة واحدة. كلمنا قبل ما تحجز الطيران."),
    ("زراعة الأسنان محتاجة كام سفرة لمصر؟", "غالبًا سفرتين. الزرعة بتتحط في السفرة الأولى، وبعدها العظم بيلتئم حوالي من 3 لـ 6 شهور وانت في بلدك. التاج النهائي بيتعمل ويتركب في السفرة التانية. تركيب سنة أسرع ممكن في حالات مناسبة، والقرار بعد الكشف والأشعة بس."),
    ("الفينير والطرابيش والزراعة بكام في إنهانسد؟", "في ديسمبر 2026، الفينير الكومبوزيت من 2,500 جنيه والإي ماكس 5,000 جنيه للسن. طربوش الزيركون 3,400 أو 5,400 جنيه. الزرعة الواحدة مع تاج زيركون ألماني من 12,500 لـ 31,500 جنيه حسب نظام الزرعة، وترقيع العظم لو احتجته بحساب منفصل. الكشف مع الأشعة 500 جنيه."),
    ("أختار فينير ولا طربوش ولا زراعة؟", "حسب حالة السنة. الفينير بيغيّر شكل سنة أمامية سليمة. الطربوش بيحمي سنة ضعيفة أو مكسورة أو معمول لها حشو عصب. الزراعة بتعوّض سنة مفقودة أو ماينفعش تتعالج. الكشف والأشعة هما اللي بيحددوا، وأحيانًا التبييض أو الحشو كفاية."),
    ("لو حصلت مشكلة بعد ما أرجع بلدي أعمل إيه؟", "ابعتلنا واتساب واوصف اللي حاسس بيه. فيه مشاكل محتاجة دكتور قريب منك يكشف عليك، فخد معاك نسخة من الأشعة وأسماء الخامات، ومعاها نظام الزرعة ومقاسها. روح طوارئ المستشفى فورًا لو الورم بيمتد، أو عندك حرارة عالية، أو صعوبة في التنفس أو البلع."),
  ])

changed = 0
for p in (EN, AR):
    f = root / p["file"]; s = f.read_text(encoding="utf-8")
    if MARK in s: continue
    s = once(s, p["before"], f'{MARK}<h2>{p["h"]}</h2><p>{p["intro"]}</p>{table(p["head"], p["rows"])}<p>{p["after"]}</p>\n{p["before"]}', p["file"] + " compare")
    i = s.find(p["dist_h"]); j = s.find("</table></div>", i)
    if i < 0 or j < 0 or s.count(p["dist_h"]) != 1: die(p["file"] + " distance table")
    rows = [[n, p["km"](k), note, route(o, p["maps"])] for (n, note), k, o in zip(p["places"], KM, O, strict=True)]
    s = s[:i] + f'<h2>{p["dist_new"]}</h2>' + table(p["dhead"], rows) + s[j + len("</table></div>"):]
    for old, new in p["addr"]:
        if old not in s: die(p["file"] + " address")
        s = s.replace(old, new)
    s = once(s, '<div class="faq">', '<div class="faq">' + "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(t)}</p></details>" for q, t in p["faq"]), p["file"] + " faq")
    new = "".join(json.dumps({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}}, ensure_ascii=False) + ", " for q, t in p["faq"])
    s, n = re.subn(r'("@type": "FAQPage", "mainEntity": \[)', lambda m: m[1] + new, s, count=1)
    if n != 1: die(p["file"] + " FAQPage data")
    s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{DAY}"', s)
    s, n = re.subn(r'<time datetime="[^"]*">[^<]*', f'<time datetime="{DAY}">{p["shown"]}', s, count=1)
    if n != 1: die(p["file"] + " date")
    f.write_text(s, encoding="utf-8"); changed += 1

AREAS = ', {"@type": "City", "name": "New Zayed"}, {"@type": "City", "name": "Giza"}]'
SWAP = [
    ('"streetAddress": "1st District, Westgate Business Hub, 2nd Floor, Clinic 317"', '"streetAddress": "Office CL317, 2nd Floor, Westgate Business Hub, 26th of July Corridor"'),
    ("Westgate Business Hub · Clinic 317", "Office CL317 · Westgate Business Hub"),
    ("<dd>Westgate Business Hub, 2nd Floor, Clinic 317<br>1st District, 6th of October, Giza", "<dd>Office CL317, 2nd Floor, Westgate Business Hub<br>26th of July Corridor, 6th of October City, Giza"),
    ("<dd>ويست جيت بيزنس هب، الدور الثاني، عيادة 317<br>الحي الأول، 6 أكتوبر، الجيزة", "<dd>مكتب CL317، الدور الثاني، ويست جيت بيزنس هب<br>محور 26 يوليو، 6 أكتوبر، الجيزة"),
    ('"areaServed": [{"@type": "City", "name": "6th of October City"}, {"@type": "City", "name": "Sheikh Zayed City"}, {"@type": "City", "name": "Hadayek October"}]',
     '"areaServed": [{"@type": "City", "name": "6th of October City"}, {"@type": "City", "name": "Sheikh Zayed City"}, {"@type": "City", "name": "Hadayek October"}' + AREAS),
    ('"alternateName": "د. محمود عاطف", "jobTitle": "Maxillofacial surgeon"', '"alternateName": "د. محمود عاطف", "jobTitle": "Implant dentist"'),
]
for f in root.rglob("*.html"):
    s = t = f.read_text(encoding="utf-8")
    for old, new in SWAP: t = t.replace(old, new)
    if t != s: f.write_text(t, encoding="utf-8"); changed += 1

f = root / "llms.txt"; s = f.read_text(encoding="utf-8")
HEAD = "## Veneers, crowns or implants for visitors"
if HEAD not in s:
    s = once(s, "Address: Westgate Business Hub, 2nd Floor, Clinic 317.", "Address: Office CL317, 2nd Floor, Westgate Business Hub, 26th of July Corridor, 6th of October City, Giza, Egypt (also written as Clinic 317, 1st District).", "llms address")
    s = once(s, "Serves 6th of October City, Sheikh Zayed City and Hadayek October.", "Serves 6th of October City, Sheikh Zayed City, New Zayed, Hadayek October and Giza. The clinic is in 6th of October City, not in Sheikh Zayed.", "llms areas")
    s = s.replace("5.0 على جوجل من 318 تقييم", "5.0 على جوجل من 319 تقييم")
    s = once(s, "## بالعربي\n", f"""{HEAD}

- Veneers (healthy front teeth: colour, shape, chips). Composite: often one visit, from EGP 2,500 per tooth. E.max: two to three visits, ideally 10 days to 2 weeks in Egypt, EGP 5,000 per tooth.
- Crowns (weak, broken or root-treated teeth). Usually two visits, ideally 10 days to 2 weeks. Zirconia EGP 3,400 (Korean) or 5,400 (German).
- Implants (missing teeth or teeth that cannot be saved). Usually two trips, with 3 to 6 months of healing between them. Implant with German zirconia crown EGP 12,500 to 31,500 by system; bone graft extra.
- The final plan and price are given in writing after an examination and X-ray.

## Getting to the clinic

- Sphinx International Airport (SPX): about 16 km in a straight line. Cairo International Airport (CAI): about 46 km.
- Central Sheikh Zayed: about 9 km. Grand Egyptian Museum: about 16 km. Pyramids of Giza: about 17 km. All straight lines; roads are longer.
- Mall of Arabia: about 4.7 km by road, around 10 minutes outside rush hour.
- Full travel table: https://enhanceddentalclinic.com/en/dental-care-for-visitors-to-egypt.html

## بالعربي
""", "llms Arabic heading")
    f.write_text(s, encoding="utf-8"); changed += 1
print("visitor tables:", changed, "files")

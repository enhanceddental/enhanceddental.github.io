"""24 Dec 2026, owner: "Remove it no one is 24/7". No dentist sees patients after 10 PM or on Friday, so every line that promised
after-hours opening, or an "emergency line" that suggests it, now gives the real hours and points to a hospital for danger signs (AR + EN,
visible text, FAQ data, descriptions, llms.txt). Idempotent; stops the build if such a claim is left anywhere."""
import sys, re, json, pathlib, html

root = pathlib.Path(sys.argv[1])
TEL = r'(<a href="tel:\+201033522085"[^>]*><span class="ltr">010 33522085</span></a>|010 33522085)'
AR = ("العيادة مفتوحة من السبت للخميس من 2 لـ 10 مساءً، ومفيش كشف بعد المواعيد أو يوم الجمعة. ابعت واتساب على 010 33522085 ونحجزلك أقرب ميعاد. "
      "ولو فيه ورم بينتشر أو حرارة عالية أو صعوبة في التنفس أو البلع، روح طوارئ المستشفى فورًا.")
EN = ("We see patients Saturday to Thursday, 2 PM to 10 PM, and not after hours or on Friday. Send a WhatsApp to 010 33522085 and we'll book you the next available time. "
      "For spreading swelling, a high fever, or trouble breathing or swallowing, go to a hospital emergency department straight away.")
LINK = r'(?:<a href="emergency-dental-care\.html"[^>]*>)?'

RULES = [
 # whole answers to "are you there at night?"
 (r"خط الطوارئ على 010 33522085 مكالمة أو واتساب، وبعد مواعيد العيادة \(2–10 مساءً\) طبيب بيرتّب ويفتحلك العيادة\.", AR),
 (r"عندنا خط طوارئ: كلّمنا أو ابعت واتساب على 010 33522085، وبعد المواعيد العادية \(من 2 لـ 10 مساءً\) طبيب بيرتّب ويفتحلك العيادة\.", AR),
 (r"أيوه\. كلّمنا أو ابعت واتساب على 010 33522085، وبعد المواعيد العادية \(السبت–الخميس من 2 لـ 10 مساءً\) طبيب بيرتّب ويفتحلك العيادة\.", AR),
 (r"أيوه، كلّمنا على خط الطوارئ 010 33522085\. كلّمنا الأول، وبعد المواعيد الطبيب بيرتّب ويفتحلك العيادة\.", AR),
 (r"Call or WhatsApp our emergency line on 010 33522085\. Outside (?:clinic|regular) hours \(2–10 PM\),? a dentist arranges to open the clinic for you\.", EN),
 (r"Yes\. Call or WhatsApp our emergency line on 010 33522085; outside regular hours \(Saturday–Thursday 2–10 PM\) a dentist arranges to open the clinic for you\.", EN),
 (r"Yes, call our emergency line on 010 33522085\. Call first; outside regular hours a dentist arranges to open the clinic for you\.", EN),
 # visitors page
 (r"كلم أو ابعت واتساب لخط الطوارئ على 010 33522085\. بعد مواعيد العيادة الدكتور بيرتب يفتح العيادة\. ", "العيادة مفتوحة من السبت للخميس من 2 لـ 10 مساءً، ومفيش كشف بعد المواعيد أو يوم الجمعة. ابعت واتساب على 010 33522085 ونحجزلك أقرب ميعاد. "),
 (r"Call or WhatsApp our emergency line on 010 33522085\. Outside opening hours a dentist arranges to open the clinic for you\. ", "We see patients Saturday to Thursday, 2 PM to 10 PM, and not after hours or on Friday. Send a WhatsApp to 010 33522085 and we'll book you the next available time. "),
 (r"خط الطوارئ بالتليفون أو الواتساب على " + TEL + r"\. في مواعيد العيادة (\([^)]*\)) بنشوفك في أقرب ميعاد، وبعد المواعيد الدكتور بيرتب يفتح العيادة علشانك\.", r"كلمنا أو ابعت واتساب على \1. في مواعيد العيادة \2 بنشوفك في أقرب ميعاد. بعد المواعيد ويوم الجمعة العيادة مقفولة، ولو الحالة خطيرة روح طوارئ المستشفى."),
 (r"Call or WhatsApp our emergency line on " + TEL + r"\. During opening hours (\([^)]*\)) we see you at the nearest available slot; outside those hours a dentist arranges to open the clinic for you\.", r"Call or WhatsApp us on \1. During opening hours \2 we see you at the nearest available slot. After hours and on Friday the clinic is closed; if it is serious, go to a hospital emergency department."),
 # emergency page
 (r"كلّمنا أو ابعتلنا واتساب على خط الطوارئ 010 33522085\. في المواعيد العادية \(السبت–الخميس من 2 لـ 10 مساءً\) بنستقبلك في أقرب ميعاد، وبعد المواعيد واحد من الدكاترة بيرتّب ويفتحلك العيادة\.", "كلّمنا أو ابعتلنا واتساب على 010 33522085. بنستقبل الطوارئ في مواعيد العيادة، من السبت للخميس من 2 لـ 10 مساءً، في أقرب ميعاد. بعد المواعيد ويوم الجمعة العيادة مقفولة."),
 (r"call or WhatsApp our emergency line on 010 33522085\. During regular hours \(Saturday–Thursday 2–10 PM\) we see you at the nearest available slot; outside those hours a dentist arranges to open the clinic for you\.", "call or WhatsApp us on 010 33522085. We see emergencies during clinic hours, Saturday to Thursday, 2 PM to 10 PM, at the nearest available slot. The clinic is closed after hours and on Friday."),
 (r"من 2 لـ 10 مساءً، وبعدها عندنا خط طوارئ: كلّمنا أو ابعت واتساب على 010 33522085، وطبيب بيرتّب معاك ويفتحلك العيادة\.", "من 2 لـ 10 مساءً، ومفيش كشف بعدها. ابعت واتساب على 010 33522085 ونحجزلك أقرب ميعاد."),
 (r"After that, call or WhatsApp our emergency line on 010 33522085 and a dentist arranges to open the clinic for you\.", "We don't see patients after that. Send a WhatsApp to 010 33522085 and we'll book you the next available time."),
 (r"علشان الطبيب يكون جاهز، في المواعيد العادية أو بعدها\.", "في مواعيد العيادة علشان الطبيب يكون جاهز."),
 (r"so a dentist is ready, during regular hours or after them\.", "during clinic hours, so a dentist is ready."),
 (r"بنحاول نستقبلك في نفس اليوم، وخط الطوارئ بالتليفون أو واتساب", "بنحاول نستقبلك في نفس اليوم في مواعيد العيادة"),
 (r"Same-day help where possible; emergency line by phone or WhatsApp", "Same-day help where possible, during clinic hours"),
 (r"كلّم خط الطوارئ\.(?=\s*(?:</li>|</p>|<))", "كلّمنا في مواعيد العيادة، وبعد المواعيد روح طوارئ المستشفى."),
 (r"call our emergency line\.", "call us during clinic hours, or go to a hospital emergency department if we are closed."),
 (r"خط الطوارئ: اتصال أو واتساب 010 33522085\.", "للحجز: اتصال أو واتساب 010 33522085."),
 (r"Our emergency line: call or WhatsApp 010 33522085\.", "To book, call or WhatsApp 010 33522085."),
 # area pages
 (r"خط الطوارئ بيرد بالتليفون والواتساب\. كلمنا قبل ما تتحرك، وبعد المواعيد الدكتور بيرتب ويفتحلك العيادة\.", "العيادة بتقفل 10 مساءً، ومفيش كشف بعدها أو يوم الجمعة. ابعت واتساب ونحجزلك أقرب ميعاد."),
 (r"Our emergency line answers by phone and WhatsApp\. Call before you set off; outside hours a dentist arranges to open the clinic\.", "The clinic closes at 10 PM and is closed on Friday. Send a WhatsApp and we'll book you the next available time."),
 (r"الجمعة إجازة، وخط الطوارئ بيرد على 010 33522085\.", "الجمعة إجازة."),
 (r"Friday is closed, and the emergency line answers on 010 33522085\.", "We are closed on Friday."),
 (r"، ومواعيد لحد 10 بالليل، وخط طوارئ\.", "، ومواعيد لحد 10 بالليل."),
 (r"(a written plan and price before any work), evening hours until 10 PM, and an emergency line\.", r"\1, and evening hours until 10 PM."),
 # Sheikh Zayed
 (r"خط طوارئ عبر الهاتف وواتساب إذا تعرضت لألم شديد أو كسر\.", "نستقبل حالات الألم الشديد والكسر في مواعيد العيادة."),
 (r"An emergency line by phone and WhatsApp for severe pain or a broken tooth\.", "Severe pain and broken teeth seen during clinic hours."),
 (r"ألم أو كسر بالليل وإنت في زايد؟", "ألم أو كسر وإنت في زايد؟"),
 (r"Pain or a broken tooth at night in Zayed\?", "Pain or a broken tooth in Zayed?"),
 (r"اتصل بنا أو راسلنا على واتساب على خط الطوارئ قبل أن تتحرك\.", "اتصل بنا أو راسلنا على واتساب قبل أن تتحرك."),
 (r"Call or WhatsApp our emergency line before you set off\.", "Call or WhatsApp us before you set off."),
 (r"we see you at the nearest free slot; outside those hours a dentist arranges to open the clinic for you\.", "we see you at the nearest free slot. The clinic is closed after hours and on Friday."),
 (r"2–10 مساءً، وخط طوارئ\.", "2–10 مساءً."),
 (r"open Sat–Thu 2–10 PM, emergency line\.", "open Sat–Thu 2–10 PM."),
 # choosing a dentist
 (r"إنهانسد عندها خط طوارئ بالتليفون أو الواتساب على " + TEL + r"، وبره المواعيد الدكتور بيرتب يفتح العيادة\.", r"إنهانسد بتستقبل الطوارئ في مواعيد العيادة، من السبت للخميس من 2 لـ 10 مساءً، على \1."),
 (r"Enhanced has an emergency line by phone or WhatsApp on " + TEL + r"; outside regular hours a dentist arranges to open the clinic\.", r"Enhanced sees emergencies during clinic hours, Saturday to Thursday, 2 PM to 10 PM, on \1."),
 (r"اسأل لو فيه رقم طوارئ\.", "اسأل العيادة بتستقبل الطوارئ إمتى."),
 (r"Ask whether the clinic has an emergency number\.", "Ask when the clinic sees emergencies."),
 # "open Sat to Thu, with an emergency line"
 (r"، (?:و?فيه|مع|ويتوفر) " + LINK + r"خط طوارئ(?:</a>)?(?: على 010 33522085)?\.", "."),
 (r"، وخط طوارئ على " + TEL + r"\.", r". كلّمنا على \1."),
 (r", with an emergency line on (<a [^>]*><span class=\"ltr\">010 33522085</span></a>)\.", r". Call us on \1."),
 (r", with an " + LINK + r"emergency line(?:</a>)?(?: on 010 33522085)?\.", "."),
 (r" · (?:خط طوارئ|Emergency line)(?=\s*<|\s*$)", ""),
 (r"For dental emergencies there is an emergency line by phone or WhatsApp on 010 33522085\.", "For a dental emergency during these hours, call or WhatsApp 010 33522085."),
 # single lines and links
 (r"خط طوارئ الأسنان عبر الهاتف أو واتساب\.", "نستقبل حالات الطوارئ في مواعيد العيادة. اتصل أو راسلنا على واتساب أولًا."),
 (r"(<strong>Emergencies:</strong> )?(?:Dental e|E)mergency line by phone or WhatsApp\.", r"\1Emergencies are seen during clinic hours. Call or WhatsApp first."),
 (r"كلّم (<a href=\"emergency-dental-care\.html\"[^>]*>)خط الطوارئ</a>\.", r"شوف \1طوارئ الأسنان</a>."),
 (r"call the (<a href=\"emergency-dental-care\.html\"[^>]*>)emergency line</a>\.", r"see \1emergency dental care</a>."),
 (r"أو اتصل بخط (<a href=\"emergency-dental-care\.html\"[^>]*>)طوارئ الأسنان</a>\.", r"أو شوف صفحة \1طوارئ الأسنان</a>."),
 (r"or call our (<a href=\"emergency-dental-care\.html\"[^>]*>)dental emergency line</a>\.", r"or see \1emergency dental care</a>."),
 (r"فاتصل بخط طوارئ الأسنان\.", "فاتصل بنا في مواعيد العيادة."),
 (r"call the dental emergency line\.", "call us during clinic hours."),
 # descriptions
 (r"، وخط طوارئ الأسنان في 6 أكتوبر\.", "، ومواعيد العيادة في 6 أكتوبر."),
 (r"and the dental emergency line in 6th of October\.", "and when to see a dentist in 6th of October."),
 (r"خط طوارئ (?:أسنان )?في 6 أكتوبر\.", "عيادة إنهانسد في 6 أكتوبر."),
 (r"what can wait, and first aid\. Emergency line in 6th of October\.", "what can wait, and first aid steps to take."),
 (r"(?:Dental e|E)mergency line in 6th of October\.", "Enhanced Dental Clinic, 6th of October."),
 # llms.txt
 (r"Emergencies are seen during clinic hours\. Call or WhatsApp first\.; outside.*", "Emergencies are seen during clinic hours."),
 (r"Dental emergency line by phone or WhatsApp; outside regular hours a dentist arranges to open the clinic\.", "Emergencies are seen during clinic hours only (Saturday to Thursday, 2 PM to 10 PM); the clinic is not open 24 hours."),
 (r"خط طوارئ على واتساب: 010 33522085", "واتساب: 010 33522085"),
]
RULES = [(re.compile(a), b) for a, b in RULES]
LEFT = re.compile(r"emergency line|(?<!\w)خط (?:ال)?طوارئ|لخط الطوارئ|بخط طوارئ|بخط <a|يفتحلك العيادة|يفتح العيادة|open the clinic|24/7", re.I)

changed, left = 0, []
for p in sorted([*root.glob("*.html"), *root.glob("en/*.html"), *root.glob("*.txt"), *root.glob("*.md")]):
    s = old = p.read_text(encoding="utf-8")
    for rx, new in RULES: s = rx.sub(new, s)
    left += [f"{p.relative_to(root)}: {s[max(0, m.start() - 60):m.end() + 40]!r}" for m in LEFT.finditer(s)]
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, flags=re.S): json.loads(m[1])
    if s != old: p.write_text(s, encoding="utf-8"); changed += 1
if left: raise SystemExit("no-after-hours: claims left\n" + "\n".join(left[:40]))
print("no-after-hours: ok,", changed, "files")

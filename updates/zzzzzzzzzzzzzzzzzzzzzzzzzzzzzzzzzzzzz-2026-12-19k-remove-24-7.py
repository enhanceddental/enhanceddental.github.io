"""Remove every "24/7" / "24 hours" / "at any time" availability claim from the site, as the
clinic owner asked on 19 Dec 2026 ("Remove 24/7 everywhere"). The emergency phone/WhatsApp line,
the real opening hours (Sat-Thu 2-10 PM, Friday closed) and the existing note that a dentist
arranges to open the clinic outside hours are kept. Aftercare instructions such as "for the
first 24 hours" are not availability claims and are left alone. Runs on all AR + EN pages and
llms.txt; ordered exact phrases first, then narrow regex fallbacks. Idempotent."""
import sys, re, pathlib
root = pathlib.Path(sys.argv[1])
EXACT = [
 # Arabic sentences
 ("خط الطوارئ عندنا شغال 24 ساعة طول الأسبوع: لو عندك وجع شديد أو سنة مكسورة أو ورم، كلّمنا أو ابعتلنا واتساب على 010 33522085 في أي وقت.",
  "لو عندك وجع شديد أو سنة مكسورة أو ورم، كلّمنا أو ابعتلنا واتساب على خط الطوارئ 010 33522085."),
 ("أيوه. خط الطوارئ شغال 24 ساعة طول الأسبوع. كلّمنا أو ابعت واتساب", "أيوه. كلّمنا أو ابعت واتساب"),
 ("عندنا خط طوارئ شغال 24 ساعة: كلّمنا أو ابعت واتساب", "عندنا خط طوارئ: كلّمنا أو ابعت واتساب"),
 ("خط الطوارئ (اتصال أو واتساب 010 33522085) شغال 24 ساعة طول الأسبوع.", "خط الطوارئ: اتصال أو واتساب 010 33522085."),
 ("وهنرد عليك، خط طوارئ الأسنان شغال 24 ساعة.", "وهنرد عليك."),
 ("خط طوارئ على مدار 24 ساعة عبر الهاتف وواتساب إذا تعرضت لألم شديد أو كسر ليلًا.", "خط طوارئ عبر الهاتف وواتساب إذا تعرضت لألم شديد أو كسر."),
 ("اتصل بنا أو راسلنا على واتساب على خط الطوارئ في أي وقت، وقبل أن تتحرك.", "اتصل بنا أو راسلنا على واتساب على خط الطوارئ قبل أن تتحرك."),
 ("الطوارئ:</strong> خط 24 ساعة بالتليفون أو الواتساب.", "الطوارئ:</strong> خط بالتليفون أو الواتساب."),
 ("أيوه، خط الطوارئ شغال 24 ساعة على 010 33522085.", "أيوه، كلّمنا على خط الطوارئ 010 33522085."),
 # English sentences
 ("Yes. Our emergency line is open 24/7. Call or WhatsApp 010 33522085 at any time;", "Yes. Call or WhatsApp our emergency line on 010 33522085;"),
 ("Our emergency line is open 24/7: if you have severe toothache, a broken tooth or swelling, call or WhatsApp 010 33522085 at any time.",
  "If you have severe toothache, a broken tooth or swelling, call or WhatsApp our emergency line on 010 33522085."),
 ("Our emergency line is open 24/7: call or WhatsApp 010 33522085 at any time.", "Call or WhatsApp our emergency line on 010 33522085."),
 ("Our emergency line (call or WhatsApp 010 33522085) is open 24/7.", "Our emergency line: call or WhatsApp 010 33522085."),
 ("Yes, our emergency line is open 24/7 on 010 33522085.", "Yes, call our emergency line on 010 33522085."),
 ("Our emergency line is open 24/7 on 010 33522085 by call or WhatsApp.", "Call or WhatsApp our emergency line on 010 33522085."),
 ("Our emergency line is open 24/7 by phone or WhatsApp on", "Call or WhatsApp our emergency line on"),
 ("; our dental emergency line answers 24/7.", "."),
 ("A 24/7 emergency line by phone and WhatsApp for severe pain or a broken tooth at night.", "An emergency line by phone and WhatsApp for severe pain or a broken tooth."),
 ("For dental emergencies there is a 24/7 line by phone or WhatsApp on", "For dental emergencies there is an emergency line by phone or WhatsApp on"),
 ("Call or WhatsApp our emergency line at any time, before you set off.", "Call or WhatsApp our emergency line before you set off."),
 ("Call or WhatsApp 010 33522085 at any time;", "Call or WhatsApp 010 33522085;"),
 ("24/7 Emergency Dentist in 6th of October", "Emergency Dentist in 6th of October"),
 ("24/7 emergency dentist for 6th of October", "Emergency dentist for 6th of October"),
 ("Same-day help where possible; 24/7 emergency line by phone or WhatsApp", "Same-day help where possible; emergency line by phone or WhatsApp"),
 ("Dental emergency line 24/7 by phone or WhatsApp;", "Dental emergency line by phone or WhatsApp;"),
]
RX = [
 # Arabic: "24 ساعة" attached to the emergency line, in any of its wordings
 (re.compile(r" شغال 24 ساعة طول الأسبوع"), ""),
 (re.compile(r" على مدار 24 ساعة"), ""),
 (re.compile(r" شغال 24 ساعة"), ""),
 (re.compile(r" بيرد 24 ساعة"), " بيرد"),
 (re.compile(r"(طوارئ|خط|الطوارئ|الأسنان|أسنان|واتساب) 24 ساعة"), r"\1"),
 (re.compile(r"010 33522085 في أي وقت"), "010 33522085"),
 # English
 (re.compile(r"\ba 24/7 (emergency|dental)"), r"an \1"),
 (re.compile(r'with a (<a [^>]*>)24/7 emergency line'), r'with an \1emergency line'),
 (re.compile(r"\b(our|the|Our|The) 24/7 "), r"\1 "),
 (re.compile(r"(^|[>\"·] ?|\. )24/7 (dental|emergency|line)", re.M), lambda m: m.group(1) + {"dental": "Dental", "emergency": "Emergency", "line": "Emergency line"}[m.group(2)]),
 (re.compile(r", 24/7 emergency"), ", emergency"),
 (re.compile(r" answers 24/7"), " answers"),
 (re.compile(r" is open 24/7"), ""),
]
n = 0
files = list(root.glob("*.html")) + list(root.glob("en/*.html")) + [root / "llms.txt"]
for p in files:
    s = p.read_text(encoding="utf-8"); o = s
    for old, new in EXACT:
        n += s.count(old); s = s.replace(old, new)
    for rx, new in RX:
        s, k = rx.subn(new, s); n += k
    if s != o: p.write_text(s, encoding="utf-8")
print(f"remove 24/7: {n} replaced")

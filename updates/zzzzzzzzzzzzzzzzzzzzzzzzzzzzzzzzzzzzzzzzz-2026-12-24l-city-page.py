"""24 Dec 2026, Google Search round: the 6th of October page is the clinic's page for city-wide searches but had body links from only six
pages. Links it from the visit section of every treatment page (AR/EN), and puts its Arabic body text into formal Arabic to match the
main pages. Also adds related links to the root canal retreatment and bridge guides, which sit at positions 9 to 11 for their searches. Idempotent; stops the build if a line is missing."""
import sys, re, json, pathlib

root = pathlib.Path(sys.argv[1])
AR_OLD = "العيادة في ويست جيت بيزنس هب، الدور الثاني، عيادة 317، الحي الأول، 6 أكتوبر، ويتوفر مكان لركن السيارة."
AR_NEW = 'نستقبلك في <a href="dentist-6th-of-october.html" style="color:var(--gold)">عيادة الأسنان في 6 أكتوبر</a>، ويست جيت بيزنس هب، الدور الثاني، عيادة 317، الحي الأول، ويتوفر مكان لركن السيارة.'
EN_OLD = "We are at Westgate Business Hub, 2nd floor, Clinic 317, 1st District, 6th of October, with parking on site and close to Sheikh Zayed."
EN_NEW = 'Our <a href="dentist-6th-of-october.html" style="color:var(--gold)">dental clinic in 6th of October</a> is at Westgate Business Hub, 2nd floor, Clinic 317, 1st District, with parking on site and close to Sheikh Zayed.'

CITY = [
 ("أخصائيين في كل تخصص تحت سقف واحد، ومفتوحين من السبت للخميس من 2 الظهر لـ 10 بالليل.", "أخصائيون في التخصصات المختلفة تحت سقف واحد، ونستقبلكم من السبت إلى الخميس من 2 ظهرًا حتى 10 مساءً."),
 ("ليه مرضى 6 أكتوبر بيختارونا؟", "لماذا يختارنا مرضى 6 أكتوبر؟"),
 ("خطة واضحة ومكتوبة قبل أي علاج، وبنشرح كل خطوة.", "خطة واضحة ومكتوبة قبل أي علاج، مع شرح كل خطوة."),
 ("وبنرد على كل تقييم.", "ونرد على كل تقييم."),
 ("مفتوحين من السبت للخميس من 2 الظهر لـ 10 بالليل، والحجز على واتساب.", "نستقبلكم من السبت إلى الخميس من 2 ظهرًا حتى 10 مساءً، والحجز عبر واتساب."),
 ("الأسعار ممكن تتغير، وسعر حالتك النهائي بتاخده مكتوب بعد الكشف.", "الأسعار قابلة للتغيير، وتحصل على السعر النهائي لحالتك مكتوبًا بعد الكشف."),
 ("جاي من الشيخ زايد أو حدائق أكتوبر؟", "هل تأتي من الشيخ زايد أو حدائق أكتوبر؟"),
 ("مرضى كتير بييجوا لنا من الشيخ زايد وحدائق أكتوبر والمناطق القريبة.", "يزورنا كثير من المرضى من الشيخ زايد وحدائق أكتوبر والمناطق القريبة."),
 ("ابعتلنا على واتساب قبلها بيوم علشان نثبتلك ميعاد ومتستناش.", "راسلنا على واتساب قبل زيارتك بيوم لنثبّت لك موعدًا دون انتظار."),
 ("أول زيارة بتمشي إزاي؟", "كيف تسير الزيارة الأولى؟"),
 ("إزاي تختار دكتور أسنان في 6 أكتوبر: 7 حاجات تتأكد منها", "كيف تختار دكتور أسنان في 6 أكتوبر: 7 أمور تتأكد منها"),
 ("دكتور أسنان بيتكلم إنجليزي", "دكتور أسنان يتحدث الإنجليزية"),
 ("جاي من منطقة قريبة؟", "هل تأتي من منطقة قريبة؟"),
 ("فين مكان العيادة بالظبط؟", "أين تقع العيادة بالتحديد؟"),
 ("زرار خرائط جوجل في الصفحة بيوصلك لحد المبنى.", "زر خرائط جوجل في الصفحة يوصلك إلى المبنى."),
 ("مواعيد العيادة إيه؟", "ما مواعيد العيادة؟"),
 ("مفتوحين من السبت للخميس من 2 الظهر لحد 10 مساءً.", "من السبت إلى الخميس، من 2 ظهرًا حتى 10 مساءً."),
 ("فيه مكان أركن فيه؟", "هل يوجد مكان لركن السيارة؟"),
 ("أيوه، فيه موقف سيارات في ويست جيت بيزنس هب.", "نعم، يوجد موقف سيارات في ويست جيت بيزنس هب."),
 ("إزاي أختار دكتور أسنان كويس في 6 أكتوبر؟", "كيف أختار دكتور أسنان جيدًا في 6 أكتوبر؟"),
 ("شوف تقييمات المرضى الحقيقية على جوجل، واسأل مين الأخصائي اللي هيعالجك، واطلب خطة مكتوبة قبل ما تبدأ. وده بالظبط اللي بنقدّمه.", "اقرأ تقييمات المرضى الحقيقية على جوجل، واسأل عن الطبيب الذي سيعالجك، واطلب خطة مكتوبة قبل البدء. وهذا ما نقدمه."),
 ("بتعالجوا أطفال؟", "هل تعالجون الأطفال؟"),
 ("أيوه، عندنا دكتورة أسنان أطفال، د. فاطمة هشام. بتتعامل مع الأطفال بهدوء وخطوة بخطوة، والزيارة بتمشي على راحة الطفل.", "نعم، لدينا دكتورة أسنان أطفال، د. فاطمة هشام. تتعامل مع الأطفال بهدوء وخطوة بخطوة، وتسير الزيارة وفق راحة الطفل."),
 ("أحجز إزاي؟", "كيف أحجز موعدًا؟"),
 ("على واتساب أو تليفون 010 33522085، وهنأكدلك الموعد.", "عبر واتساب أو الهاتف على 010 33522085، وسنؤكد لك الموعد."),
]

bad, linked = [], 0
for folder, old, new, least in ((root, AR_OLD, AR_NEW, 14), (root / "en", EN_OLD, EN_NEW, 13)):
    n = 0
    for p in sorted(folder.glob("*.html")):
        s = p.read_text(encoding="utf-8")
        if p.name == "dentist-6th-of-october.html": continue
        if old in s: s = s.replace(old, new); p.write_text(s, encoding="utf-8")
        n += new in s
    if n < least: bad.append(f"{folder}: only {n} pages linked")
    linked += n

RELATED = {  # target: (Arabic label, English label, pages that gain the link)
 "root-canal-retreatment": ("إعادة حشو العصب", "Root canal retreatment", ["tooth-nerve-inflammation", "toothache-at-night", "replace-old-crown", "broken-tooth"]),
 "dental-bridges": ("كوبري الأسنان", "Dental bridges", ["replace-old-crown", "how-long-do-implants-last", "bone-grafting-for-implants", "do-dental-implants-hurt", "broken-tooth"]),
}
for target, (ar, en, pages) in RELATED.items():
    for folder, label, head in ((root, ar, "اقرأ أيضًا"), (root / "en", en, "Read next")):
        for name in pages:
            f = folder / f"{name}.html"; s = f.read_text(encoding="utf-8")
            item = f'<li><a href="{target}.html">{label}</a></li>'
            body = re.sub(r"<(footer|header|nav).*?</\1>", "", s, flags=re.S)
            if f'href="{target}.html"' in body: continue
            new = re.sub(rf"(<h2>{head}</h2><ul>.*?)(</ul>)", lambda m: m[1] + item + m[2], s, count=1, flags=re.S)
            if new == s: bad.append(f"{f}: no related list"); continue
            f.write_text(new, encoding="utf-8")

p = root / "dentist-6th-of-october.html"
s = p.read_text(encoding="utf-8")
for a, b in CITY:
    if a in s: s = s.replace(a, b)
    elif b not in s: bad.append(a)
for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, flags=re.S): json.loads(m[1])
p.write_text(s, encoding="utf-8")
if bad: raise SystemExit("city-page: line not found\n" + "\n".join(bad))
print("city-page: ok,", linked, "treatment pages link to the 6th of October page")

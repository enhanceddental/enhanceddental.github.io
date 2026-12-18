"""Arabic treatment pages: the shared "visit the clinic" list and the quick-facts box were
formal Arabic, while headings and FAQs on the same pages speak Egyptian Arabic. Same facts
reworded in Egyptian Arabic. Exact-string replacements on Arabic pages only (root *.html),
skipping the two pages another workstream edits. Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
SKIP = {"hollywood-smile.html", "dental-care-for-visitors-to-egypt.html"}
R = [
("تقع العيادة في ويست جيت بيزنس هب، الدور الثاني، عيادة 317، الحي الأول، 6 أكتوبر، ويتوفر مكان لركن السيارة. وهي قريبة من الشيخ زايد.",
 "العيادة في ويست جيت بيزنس هب، الدور الثاني، عيادة 317، الحي الأول، 6 أكتوبر، وفيه مكان تركن فيه العربية. وقريبة من الشيخ زايد."),
("خرائط جوجل</a>، واطّلع على <a href=\"dentist-sheikh-zayed.html\" style=\"color:var(--gold)\">كيف تصل من الشيخ زايد</a>.",
 "خرائط جوجل</a>، وشوف <a href=\"dentist-sheikh-zayed.html\" style=\"color:var(--gold)\">إزاي توصل لنا من الشيخ زايد</a>."),
("نستقبلكم من السبت إلى الخميس من 2 ظهرًا حتى 10 مساءً، ويتوفر <a href=\"emergency-dental-care.html\" style=\"color:var(--gold)\">خط طوارئ على مدار 24 ساعة</a>.",
 "مفتوحين من السبت للخميس من 2 الظهر لحد 10 بالليل، وفيه <a href=\"emergency-dental-care.html\" style=\"color:var(--gold)\">خط طوارئ شغال 24 ساعة</a>."),
("الكشف أولًا، ثم خطة مكتوبة تتضمن الخطوات والمدة والتكلفة قبل أن تقرر.",
 "الكشف الأول، وبعده خطة مكتوبة فيها الخطوات والمدة والتكلفة قبل ما تقرر."),
("الكشف والأشعة أولًا، ثم خطة مكتوبة تتضمن الخطوات والمدة والتكلفة قبل أن تقرر.",
 "الكشف والأشعة الأول، وبعدها خطة مكتوبة فيها الخطوات والمدة والتكلفة قبل ما تقرر."),
("<dt>أين</dt>", "<dt>فين</dt>"),
("6 أكتوبر (قريبًا من الشيخ زايد)</dd>", "6 أكتوبر (قريب من الشيخ زايد)</dd>"),
("، ونستقبلكم من السبت إلى الخميس من 2 حتى 10 مساءً</dd>", "، ومفتوحين من السبت للخميس من 2 لـ 10 مساءً</dd>"),
("سعر مكتوب بعد الكشف، قبل أن نبدأ أي خطوة", "سعر مكتوب بعد الكشف، قبل ما نبدأ أي خطوة"),
]
files = changed = 0
for p in sorted(root.glob("*.html")):
    if p.name in SKIP: continue
    s = p.read_text(encoding="utf-8"); o = s
    for old, new in R: s = s.replace(old, new)
    if s != o:
        p.write_text(s, encoding="utf-8"); changed += 1
    files += 1
print(f"treatment template AR Egyptian: {changed} pages changed of {files}")

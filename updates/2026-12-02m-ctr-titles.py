#!/usr/bin/env python3
"""CTR fixes from Search Console (19-30 Nov): pages with many impressions and a
low click rate get clearer titles/descriptions (title, og:title, description,
og:description, twitter where present). Idempotent."""
import html, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"
NEW = {
 "en/dentist-6th-of-october.html": (
   "Dentist in 6th of October City | Enhanced Dental Clinic",
   "Dentist in 6th of October at Westgate Business Hub: a specialist for every treatment, a written plan and price before you start, open daily 2–10 PM. Book on WhatsApp."),
 "treatments.html": (
   "علاج الأسنان في 6 أكتوبر | أخصائي لكل علاج – إنهانسد",
   "كل علاجات الأسنان في 6 أكتوبر مع أخصائي في كل تخصص: تبييض، فينير إيماكس، زراعة، حشو عصب، تنظيف جير، تقويم وأسنان أطفال. خطة وسعر مكتوبين قبل البدء."),
 "en/treatments.html": (
   "Dental Treatments in 6th of October | A Specialist for Each",
   "Every dental treatment in 6th of October with a specialist for each: whitening, E.max veneers, implants, root canal, scaling, braces and kids. Written plan and price first."),
}
for page, (t, d) in NEW.items():
    p = os.path.join(root, page)
    if not os.path.exists(p):
        continue
    s = open(p, encoding="utf-8").read()
    et, ed = html.escape(t, quote=True), html.escape(d, quote=True)
    s = re.sub(r"<title>.*?</title>", "<title>%s</title>" % et, s, count=1, flags=re.S)
    for attr in ('property="og:title"', 'name="twitter:title"'):
        s = re.sub(r'(<meta %s content=")[^"]*(")' % re.escape(attr), lambda m: m.group(1) + et + m.group(2), s, count=1)
    for attr in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
        s = re.sub(r'(<meta %s content=")[^"]*(")' % re.escape(attr), lambda m: m.group(1) + ed + m.group(2), s, count=1)
    open(p, "w", encoding="utf-8").write(s)

"""Home pages (AR/EN): search and share titles say what the clinic is and where,
and the description carries the rating, review count and hours. AI answers and
Google quote these lines; the old title gave only the brand and a slogan.
Headings and page text unchanged."""
import os, sys, html
root = sys.argv[1]
PAGES = {
 "index.html": (
   "Enhanced Dental Clinic | طب وتجميل وزراعة الأسنان في 6 أكتوبر",
   "عيادة إنهانسد لطب الأسنان في ويست جيت بيزنس هب، 6 أكتوبر، قريب من الشيخ زايد: زراعة، حشو عصب، تبييض، فينير وتنظيف جير. تقييم 5.0 من 319 تقييم على جوجل."),
 "en/index.html": (
   "Enhanced Dental Clinic | Dentistry in 6th of October, Egypt",
   "Dentist at Westgate Business Hub, 6th of October, near Sheikh Zayed: implants, root canal, whitening, veneers. 5.0 from 319 Google reviews. Sat–Thu 2–10 PM."),
}
import re
n = 0
for rel, (title, desc) in PAGES.items():
    p = os.path.join(root, rel)
    s = open(p, encoding="utf-8").read(); o = s
    t = html.escape(title, quote=True); d = html.escape(desc, quote=True)
    s = re.sub(r"<title>[^<]*</title>", f"<title>{t}</title>", s, count=1)
    s = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + d + m.group(2), s, count=1)
    for k in ('property="og:title"', 'name="twitter:title"'):
        s = re.sub(r'(<meta ' + k + r' content=")[^"]*(")', lambda m: m.group(1) + t + m.group(2), s, count=1)
    for k in ('property="og:description"', 'name="twitter:description"'):
        s = re.sub(r'(<meta ' + k + r' content=")[^"]*(")', lambda m: m.group(1) + d + m.group(2), s, count=1)
    if s != o: open(p, "w", encoding="utf-8").write(s); n += 1
print(f"home titles for AI and search: {n} pages")

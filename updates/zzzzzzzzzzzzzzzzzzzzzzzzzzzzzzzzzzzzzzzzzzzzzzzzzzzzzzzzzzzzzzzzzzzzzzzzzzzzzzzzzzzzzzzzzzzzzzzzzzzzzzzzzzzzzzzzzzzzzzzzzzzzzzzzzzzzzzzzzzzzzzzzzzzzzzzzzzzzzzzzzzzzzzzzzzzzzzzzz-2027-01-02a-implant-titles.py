#!/usr/bin/env python3
"""Implant search titles (Search Console, 28 days to Jan 2 2027): "full mouth dental implants cost"
searches reach the full-mouth page, which has a cost table but no cost in its title; "عيادة زراعة اسنان
في 6 اكتوبر" reaches the implant dentist page at position 10, whose title says only doctor; the English
international-patients title had no brand. Only <title> and og:title change. No price in any H1."""
import sys, re, pathlib
root = pathlib.Path(sys.argv[1])
NEW = {
    "full-mouth-dental-implants.html": "زراعة الأسنان بالكامل في 6 أكتوبر: المراحل والتكلفة | Enhanced",
    "en/full-mouth-dental-implants.html": "Full-Mouth Dental Implants: Stages and Cost in Egypt | Enhanced",
    "implant-dentist-6th-of-october.html": "دكتور وعيادة زراعة أسنان في 6 أكتوبر | د. محمود عاطف",
    "en/dental-implants-egypt-international-patients.html": "Dental Implants in Egypt for International Patients | Enhanced",
}
n = 0
for rel, title in NEW.items():
    p = root / rel; t = p.read_text(encoding="utf-8"); o = t
    t = re.sub(r"<title>[^<]*</title>", f"<title>{title}</title>", t, count=1)
    t = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + title + m.group(2), t, count=1)
    if t != o:
        p.write_text(t, encoding="utf-8"); n += 1
print(f"implant titles: {n} pages")

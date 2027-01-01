#!/usr/bin/env python3
"""Search titles for pages that show on page 1 but get few clicks (Search Console, 28 days to Jan 1 2027):
treatments (149 impressions, pos 5.6), Korean vs Swiss implants EN (167, pos 13), fixed vs removable
Hollywood smile (46, pos 7.9). Titles now say the place or what the searcher gets; Arabic in Egyptian Arabic.
Only <title> and og:title change."""
import sys, re, pathlib
root = pathlib.Path(sys.argv[1])
NEW = {
    "treatments.html": "علاجات الأسنان في 6 أكتوبر قرب الشيخ زايد | Enhanced",
    "en/treatments.html": "Dental Treatments in 6th of October, near Sheikh Zayed | Enhanced",
    "en/korean-vs-swiss-implants.html": "Korean, Swiss or Egyptian Implants: Cost Compared | Enhanced",
    "fixed-vs-removable-hollywood-smile.html": "ابتسامة هوليود الثابتة ولا المتحركة؟ الفرق | Enhanced",
    "en/fixed-vs-removable-hollywood-smile.html": "Fixed vs Removable Hollywood Smile: The Differences | Enhanced",
}
n = 0
for rel, title in NEW.items():
    p = root / rel
    t = p.read_text(encoding="utf-8"); o = t
    t = re.sub(r"<title>[^<]*</title>", f"<title>{title}</title>", t, count=1)
    t = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + title + m.group(2), t, count=1)
    if t != o:
        p.write_text(t, encoding="utf-8"); n += 1
print(f"CTR titles: {n} pages")

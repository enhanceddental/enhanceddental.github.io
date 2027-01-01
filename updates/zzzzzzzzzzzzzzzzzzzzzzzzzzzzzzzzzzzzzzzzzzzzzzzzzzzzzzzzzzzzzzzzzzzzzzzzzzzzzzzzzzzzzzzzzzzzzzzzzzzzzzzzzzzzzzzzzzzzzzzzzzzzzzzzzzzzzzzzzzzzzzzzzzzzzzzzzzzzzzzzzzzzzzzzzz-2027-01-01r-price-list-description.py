#!/usr/bin/env python3
"""Arabic price list: search description under 160 characters so Google shows it whole
(it ranks 11th for "اسعار علاج الاسنان"); same prices, now says 2027. Only the meta description changes."""
import sys, re, pathlib
p = pathlib.Path(sys.argv[1]) / "dental-prices.html"
t = p.read_text(encoding="utf-8")
NEW = "أسعار علاج الأسنان 2027 في 6 أكتوبر: كشف بالأشعة 500، تنظيف جير 700–1,000، حشو عصب من 3,000، فينير من 2,500، وزرعة من 6,000 جنيه."
m = re.search(r'<meta name="description" content="([^"]*)"', t)
changed = False
if m and m.group(1) != NEW and len(m.group(1)) > 158:
    t = t.replace(m.group(0), f'<meta name="description" content="{NEW}"', 1)
    p.write_text(t, encoding="utf-8"); changed = True
print(f"price list description shortened: {changed} ({len(NEW)} chars)")

#!/usr/bin/env python3
"""Sheikh Zayed implant pages (AR/EN): add the implant systems and prices section, copied from the
6th of October implant page (same clinic, same doctor, prices as on dental-implant-cost.html), so a
Zayed patient sees the options and cost without leaving the page. Title now says systems and prices.
No price in the H1. Straumann carries no country. Exits non-zero if the 6 October source section is missing."""
import sys, re, pathlib
root = pathlib.Path(sys.argv[1])
PAIRS = [
    ("implant-dentist-6th-of-october.html", "dental-implants-sheikh-zayed.html",
     "أنظمة الزراعة والأسعار", "<h2>الطريق من الشيخ زايد</h2>",
     "زراعة أسنان قريب من الشيخ زايد: الأنظمة والأسعار | Enhanced"),
    ("en/implant-dentist-6th-of-october.html", "en/dental-implants-sheikh-zayed.html",
     "Implant systems and prices", "<h2>Getting here from Sheikh Zayed</h2>",
     "Dental Implants near Sheikh Zayed: Systems and Prices | Enhanced"),
]
for src, dst, head, anchor, title in PAIRS:
    s = (root / src).read_text(encoding="utf-8")
    m = re.search(r"<h2>" + re.escape(head) + r"</h2>.*?(?=<h2>)", s, re.S)
    if not m:
        print("source section missing in", src); sys.exit(1)
    section = "<!--zayed-implant-systems-->" + m.group(0)
    p = root / dst; t = p.read_text(encoding="utf-8"); o = t
    if "<!--zayed-implant-systems-->" not in t:
        if anchor not in t:
            print("anchor missing in", dst); sys.exit(1)
        t = t.replace(anchor, section + anchor, 1)
    t = re.sub(r"<title>[^<]*</title>", f"<title>{title}</title>", t, count=1)
    t = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda mm: mm.group(1) + title + mm.group(2), t, count=1)
    if t != o:
        p.write_text(t, encoding="utf-8")
    print("zayed implant systems:", dst, "changed" if t != o else "unchanged")

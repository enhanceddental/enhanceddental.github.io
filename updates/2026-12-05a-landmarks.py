#!/usr/bin/env python3
"""Location signals: nearby landmarks (as shown around the clinic's pin on
Google Maps) on the contact and 6th of October pages (AR+EN). Idempotent."""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else "public"
AR = " ويست جيت قريب من محور 26 يوليو وفاميلي مول وجامعة 6 أكتوبر."
EN = " Westgate is close to the 26th of July Corridor, Family Mall and 6th of October University."
EDITS = {
 "contact.html": ("تعالى ويست جيت بيزنس هب في الحي الأول، 6 أكتوبر.", AR),
 "en/contact.html": ("Come to Westgate Business Hub in the 1st District, 6th of October.", EN),
 "dentist-6th-of-october.html": ("مرضى كتير بييجوا لنا من الشيخ زايد وحدائق أكتوبر والمناطق القريبة.", AR),
 "en/dentist-6th-of-october.html": ("Many of our patients come from Sheikh Zayed, Hadayek October and nearby areas.", EN),
}
for page, (anchor, add) in EDITS.items():
    p = os.path.join(root, page)
    if not os.path.exists(p):
        continue
    s = open(p, encoding="utf-8").read()
    if add.strip() in s or anchor not in s:
        continue
    s = s.replace(anchor, anchor + add, 1)
    open(p, "w", encoding="utf-8").write(s)

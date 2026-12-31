#!/usr/bin/env python3
"""Sheikh Zayed: footer links the root canal page for Zayed patients (AR/EN),
and the Arabic Zayed dentist page title also answers "عيادة أسنان" searches."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
AR_A = '<li><a href="endodontist-6th-of-october.html">أخصائي علاج الجذور</a></li>'
AR_B = AR_A + '<li><a href="root-canal-sheikh-zayed.html">حشو عصب قريب من الشيخ زايد</a></li>'
EN_A = '<li><a href="endodontist-6th-of-october.html">Our endodontist</a></li>'
EN_B = EN_A + '<li><a href="root-canal-sheikh-zayed.html">Root canal near Sheikh Zayed</a></li>'
n_ar = n_en = 0
for p in root.glob('*.html'):
    t = p.read_text(encoding='utf-8')
    if AR_A in t and AR_B not in t:
        p.write_text(t.replace(AR_A, AR_B, 1), encoding='utf-8'); n_ar += 1
for p in (root / 'en').glob('*.html'):
    t = p.read_text(encoding='utf-8')
    if EN_A in t and EN_B not in t:
        p.write_text(t.replace(EN_A, EN_B, 1), encoding='utf-8'); n_en += 1
OLD = '<title>دكتور أسنان قريب من الشيخ زايد | Enhanced – 6 أكتوبر</title>'
NEW = '<title>عيادة ودكتور أسنان قريب من الشيخ زايد | Enhanced</title>'
z = root / 'dentist-sheikh-zayed.html'
t = z.read_text(encoding='utf-8')
title = OLD in t
if title:
    z.write_text(t.replace(OLD, NEW), encoding='utf-8')
print(f"zayed root canal footer link: {n_ar} AR, {n_en} EN pages; AR zayed title changed: {title}")

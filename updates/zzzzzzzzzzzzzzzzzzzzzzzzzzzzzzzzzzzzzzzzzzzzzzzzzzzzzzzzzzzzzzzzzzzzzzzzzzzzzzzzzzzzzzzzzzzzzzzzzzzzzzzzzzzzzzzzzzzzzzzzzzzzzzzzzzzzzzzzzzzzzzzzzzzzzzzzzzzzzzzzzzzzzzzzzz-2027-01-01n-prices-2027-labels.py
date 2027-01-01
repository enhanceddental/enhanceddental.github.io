#!/usr/bin/env python3
"""Owner, 1 Jan 2027: "Update our treatment prices to 2027 with them being the same".
Every price label, title and heading that says 2026 now says 2027. No amount changes.
Left as they are: review dates, privacy 'last updated', map distance dates, customs,
visa and exchange-rate source dates, and the copyright line."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
R = [
    # Arabic
    ("أسعار ديسمبر 2026", "أسعار 2027"),
    ("الأسعار سارية في ديسمبر 2026", "الأسعار سارية في 2027"),
    ("الأسعار المذكورة سارية في ديسمبر 2026", "الأسعار المذكورة سارية في 2027"),
    ("قائمة الأسعار (ديسمبر 2026)", "قائمة الأسعار (2027)"),
    ("أسعارنا الحالية (ديسمبر 2026)", "أسعارنا الحالية (2027)"),
    ("للسنة (ديسمبر 2026)", "للسنة (2027)"),
    ("الأسعار حسب ديسمبر 2026", "الأسعار حسب 2027"),
    ("السعر المنشور، ديسمبر 2026", "السعر المنشور، 2027"),
    ("محدّث ديسمبر 2026", "محدّث 2027"),
    ("سعر حشو العصب في مصر 2026", "سعر حشو العصب في مصر 2027"),
    ("سعر زراعة الأسنان في مصر 2026", "سعر زراعة الأسنان في مصر 2027"),
    ("سعر الفينير في 6 أكتوبر 2026", "سعر الفينير في 6 أكتوبر 2027"),
    ("سعر تبييض الأسنان في 6 أكتوبر 2026", "سعر تبييض الأسنان في 6 أكتوبر 2027"),
    ("أسعار علاج الأسنان 2026", "أسعار علاج الأسنان 2027"),
    ("دليل 2026", "دليل 2027"),
    ("(ديسمبر 2026، بالجنيه المصري", "(2027، بالجنيه المصري"),
    # English
    ("Prices valid December 2026", "Prices valid in 2027"),
    ("December 2026 prices.", "2027 prices."),
    ("Price list (December 2026)", "Price list (2027)"),
    ("Prices (December 2026, EGP)", "Prices (2027, EGP)"),
    ("Published price, December 2026", "Published price, 2027"),
    ("updated December 2026", "updated for 2027"),
    ("Root Canal Pricing in Egypt 2026", "Root Canal Pricing in Egypt 2027"),
    ("Dental Prices in Egypt 2026", "Dental Prices in Egypt 2027"),
    ("Dental Prices in 6th of October (2026)", "Dental Prices in 6th of October (2027)"),
    ("Veneer Cost in 6th of October (2026)", "Veneer Cost in 6th of October (2027)"),
    ("Teeth Whitening Cost in 6th of October (2026)", "Teeth Whitening Cost in 6th of October (2027)"),
    ("Teeth Scaling Cost in 6th of October (2026)", "Teeth Scaling Cost in 6th of October (2027)"),
    ("How to Choose a Dentist: 2026 Guide", "How to Choose a Dentist: 2027 Guide"),
    ("(2026 Checklist)", "(2027 Checklist)"),
    ("(Dec 2026, subject to change)", "(2027, subject to change)"),
    ("Verified prices (December 2026, EGP", "Verified prices (2027, EGP"),
    # Body text and FAQ answers
    ("(December 2026, EGP)", "(2027, EGP)"),
    ("(December 2026)", "(2027)"),
    ("(ديسمبر 2026)", "(2027)"),
    ("In December 2026, composite veneers", "In 2027, composite veneers"),
    ("في ديسمبر 2026، الفينير", "في 2027، الفينير"),
    ("Prices are valid in December 2026", "Prices are valid in 2027"),
    ("from our December 2026 price list", "from our 2027 price list"),
    ("صفحة سعر التبييض</a>، ديسمبر 2026.", "صفحة سعر التبييض</a>، 2027."),
    ("Enhanced price list</a>, December 2026", "Enhanced price list</a>, 2027"),
    ("أسعارنا الحالية (ديسمبر 2026، بالجنيه)", "أسعارنا الحالية (2027، بالجنيه)"),
    # Other languages
    ("Preisliste, Dezember 2026", "Preisliste 2027"),
    ("Lista de precios, diciembre de 2026", "Lista de precios 2027"),
    ("Прайс-лист, декабрь 2026 г.", "Прайс-лист 2027 г."),
    ("कीमतों की सूची, दिसंबर 2026", "कीमतों की सूची 2027"),
    ("2026 埃及看牙价格表", "2027 埃及看牙价格表"),
    ("价格更新于 2026 年 12 月", "价格适用于 2027 年"),
]
counts = {}
files = 0
for p in list(root.rglob("*.html")) + list(root.glob("*.txt")):
    t = p.read_text(encoding="utf-8")
    o = t
    for a, b in R:
        n = t.count(a)
        if n:
            t = t.replace(a, b); counts[a] = counts.get(a, 0) + n
    if t != o:
        p.write_text(t, encoding="utf-8"); files += 1
print(f"2027 price labels: {sum(counts.values())} replacements in {files} files; unused: {len([a for a,_ in R if a not in counts])}")

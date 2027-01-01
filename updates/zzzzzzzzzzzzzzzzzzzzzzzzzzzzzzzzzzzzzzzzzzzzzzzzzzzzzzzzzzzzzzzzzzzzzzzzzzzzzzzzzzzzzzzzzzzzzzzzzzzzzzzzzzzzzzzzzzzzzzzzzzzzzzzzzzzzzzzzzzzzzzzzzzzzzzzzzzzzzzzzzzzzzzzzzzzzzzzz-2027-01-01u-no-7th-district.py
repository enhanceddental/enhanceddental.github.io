#!/usr/bin/env python3
"""Owner, 1 Jan 2027: "Remove way from 7th district / Leave mall of Arabia" and
"Remove الحي الأول from location" (the 1st District goes from every address; the rest stays). The Mall of Arabia
directions stay; the 7th District route section and every mention of the 7th District go, in
titles, headings, descriptions, links, structured data and llms.txt (AR/EN). The Sheikh Zayed
pointer that sat in the removed paragraph is kept as its own line. Exits non-zero if any mention is left."""
import sys, re, pathlib
root = pathlib.Path(sys.argv[1])
SECTION = [
    (re.compile(r'<h2>جاي من الحي السابع</h2>\s*<p>من مناطق <strong>الحي السابع</strong>.*?</p>', re.S),
     '<p>ولو جاي من <strong>الشيخ زايد</strong>، شوف <a href="dentist-sheikh-zayed.html">الطريق من الشيخ زايد</a>.</p>'),
    (re.compile(r'<h2>Coming from the 7th District</h2>\s*<p>From the residential neighbourhoods of the <strong>7th District</strong>.*?</p>', re.S),
     '<p>If you are coming from <strong>Sheikh Zayed</strong>, see <a href="dentist-sheikh-zayed.html">directions from Sheikh Zayed</a>.</p>'),
]
TEXT = [
    ("دكتور أسنان قريب من مول العرب والحي السابع، أكتوبر", "دكتور أسنان قريب من مول العرب، 6 أكتوبر"),
    ("Dentist near Mall of Arabia &amp; 7th District, October", "Dentist near Mall of Arabia, 6th of October"),
    ("Dentist near Mall of Arabia & 7th District, October", "Dentist near Mall of Arabia, 6th of October"),
    ("جاي من مول العرب أو الحي السابع أو الكمبوندات اللي حواليه؟", "جاي من مول العرب أو الكمبوندات اللي حواليه؟"),
    ("Coming from Mall of Arabia or the 7th District?", "Coming from Mall of Arabia?"),
    ("Mall of Arabia and the 7th District", "Mall of Arabia"),
    ("مول العرب والحي السابع", "مول العرب"),
    # 1st District out of every address
    ("، الحي الأول،", "،"),
    ("<br>الحي الأول، ", "<br>"),
    (" بالحي الأول في 6 أكتوبر", " في 6 أكتوبر"),
    (", 1st District,", ","),
    ("<br>1st District, ", "<br>"),
    (" in the 1st District of 6th of October", " in 6th of October"),
    (", First District,", ","),
    ("（吉萨省十月六日城第一区）", "（吉萨省十月六日城）"),
    (" in the 1st District, 6th of October", " in 6th of October"),
    (" in the 1st District, next to Family Mall", ", next to Family Mall"),
    (" just off it in the 1st District.", " just off it."),
    (" in the 1st District. ", ". "),
    (" (also written as Clinic CL317, 1st District)", ""),
    ("Westgate Business Hub, 1st District.", "Westgate Business Hub, 6th of October."),
    (" liegt im 1st District von 6th of October City", " liegt in 6th of October City"),
    (" está en el 1st District de 6th of October City", " está en 6th of October City"),
    (" находится в 1st District города 6th of October", " находится в городе 6th of October"),
    ("6th of October City के 1st District में है", "6th of October City में है"),
    (" في الحي الأول، 6 أكتوبر", " في 6 أكتوبر"),
    ("، في الحي الأول، جنب فاميلي مول", "، جنب فاميلي مول"),
    (" في الحي الأول، جنب فاميلي مول", "، جنب فاميلي مول"),
    (" على جنبه في الحي الأول.", " على جنبه."),
    ("ويست جيت بيزنس هب، الحي الأول.", "ويست جيت بيزنس هب، 6 أكتوبر."),
]
files = 0
for p in list(root.rglob("*.html")) + list(root.glob("*.txt")):
    t = p.read_text(encoding="utf-8"); o = t
    for rx, rep in SECTION:
        t = rx.sub(rep, t)
    for a, b in TEXT:
        t = t.replace(a, b)
    if t != o:
        p.write_text(t, encoding="utf-8"); files += 1
left = [str(p.relative_to(root)) for p in list(root.rglob("*.html")) + list(root.glob("*.txt"))
        if re.search(r"الحي السابع|7th [Dd]istrict|الحي الأول|الحي الاول|1st District|First District|第一区", p.read_text(encoding="utf-8"))]
print(f"7th District and 1st District removed: {files} files; left: {len(left)} {left[:5]}")
if left:
    sys.exit(1)

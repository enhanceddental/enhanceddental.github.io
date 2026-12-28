"""Arabic page titles: the brand in Latin letters, "Enhanced Dental Clinic", as on
the Google profile. Browsers that translate an Arabic page turned the Arabic brand
into "Inhansd", which showed in Analytics and in translated tabs (owner's ask).
Only <title>, og:title and twitter:title change; Arabic text on the pages keeps
the Arabic brand name."""
import os, re, sys
root = sys.argv[1]
SUBS = [("عيادة إنهانسد – 6 أكتوبر", "Enhanced – 6 أكتوبر"),
        ("عيادة إنهانسد لطب الأسنان", "Enhanced Dental Clinic"),
        ("إنهانسد لطب الأسنان", "Enhanced Dental Clinic"),
        ("عيادة إنهانسد", "Enhanced Dental Clinic"),
        ("إنهانسد", "Enhanced")]
def fix(t):
    if "إنهانسد" not in t: return t
    if "Enhanced" in t:  # already has the Latin name: drop the Arabic one only
        t = re.sub(r"\s*إنهانسد\s*", " ", t).replace("  ", " ").strip()
        return t
    for a, b in SUBS: t = t.replace(a, b)
    return t
pats = [re.compile(r'(<title>)([^<]*)(</title>)'),
        re.compile(r'(<meta property="og:title" content=")([^"]*)(")'),
        re.compile(r'(<meta name="twitter:title" content=")([^"]*)(")')]
n = 0
for d, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith(".html"): continue
        p = os.path.join(d, f); s = open(p, encoding="utf-8").read(); o = s
        for rx in pats: s = rx.sub(lambda m: m.group(1) + fix(m.group(2)) + m.group(3), s)
        if s != o: open(p, "w", encoding="utf-8").write(s); n += 1
print(f"latin brand in Arabic titles: {n} pages")

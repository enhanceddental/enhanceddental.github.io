"""28 Dec 2026: night guard page pair: every WhatsApp button names the night guard (the template's buttons said root canal
retreatment), and the side picture's alt text describes the clinic, not a broken tooth. Idempotent."""
import sys, re, pathlib, urllib.parse
root = pathlib.Path(sys.argv[1]); SLUG = "night-guard-bruxism-6-october"
FIX = {"": ("أهلاً، عايز أحجز ميعاد – واقي الأسنان الليلي", "غرفة العلاج في عيادة إنهانسد لطب الأسنان، 6 أكتوبر"),
       "en/": ("Hello, I'd like to book an appointment – night guard", "Treatment room at Enhanced Dental Clinic, 6th of October")}
n = 0
for pre, (msg, alt) in FIX.items():
    p = root / f"{pre}{SLUG}.html"
    if not p.exists(): continue
    s = p.read_text(encoding="utf-8"); o = s
    s = re.sub(r'(wa\.me/201033522085\?text=)[^"]*', lambda m: m[1] + urllib.parse.quote(msg, safe=""), s)
    m = re.search(r"<aside.*?</aside>", s, re.S)
    if m: s = s.replace(m[0], re.sub(r'alt="[^"]*"', f'alt="{alt}"', m[0], count=1))
    if s != o: p.write_text(s, encoding="utf-8"); n += 1
print("night-guard fix:", n, "pages")

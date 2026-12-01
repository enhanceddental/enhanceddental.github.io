#!/usr/bin/env python3
"""1) Bing Webmaster Tools verification meta tag on the homepages.
2) Shorter <title>s (and og:title) for pages whose titles get cut in results.
Idempotent."""
import html, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"
BING = '<meta name="msvalidate.01" content="C10D54919A3095D0A570FA79382B62B8">'

for page in ("index.html", "en/index.html"):
    p = os.path.join(root, page)
    s = open(p, encoding="utf-8").read()
    if "msvalidate.01" not in s:
        s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + BING, 1)
        open(p, "w", encoding="utf-8").write(s)

TITLES = {
    "cosmetic-dentistry.html": "تجميل الأسنان في 6 أكتوبر | فينير وتبييض – إنهانسد",
    "dental-implant-cost.html": "سعر زراعة الأسنان في 6 أكتوبر 2026 | إنهانسد",
    "emergency-dental-care.html": "طوارئ أسنان 24 ساعة في 6 أكتوبر | إنهانسد",
    "en/clear-aligners.html": "Invisalign & Clear Aligners in 6th of October | Enhanced",
    "en/cosmetic-dentistry.html": "Cosmetic Dentist in 6th of October | Enhanced Dental",
    "en/cosmetic-fillings.html": "Tooth-Coloured Fillings in 6th of October | Enhanced",
    "en/dental-implant-cost.html": "Dental Implant Cost in 6th of October (2026) | Enhanced",
    "en/dental-implants.html": "Dental Implants in 6th of October | Enhanced Dental",
    "en/dentist-6th-of-october.html": "Dental Clinic in 6th of October City | Enhanced Dental",
    "en/dentist-sheikh-zayed.html": "Dentist near Sheikh Zayed | Enhanced Dental Clinic",
    "en/fixed-vs-removable-hollywood-smile.html": "Fixed vs Removable Hollywood Smile | Enhanced Dental",
    "en/scaling-and-polishing.html": "Teeth Scaling & Polishing in 6th of October | Enhanced",
    "en/teeth-whitening.html": "Teeth Whitening in 6th of October | Enhanced Dental",
    "en/gum-treatment.html": "Gum Treatment & Bleeding Gums in 6th of October | Enhanced",
}
for page, t in TITLES.items():
    p = os.path.join(root, page)
    if not os.path.exists(p):
        continue
    s = open(p, encoding="utf-8").read()
    old = re.search(r"<title>(.*?)</title>", s, re.S).group(1)
    new = html.escape(t, quote=True)
    if old == new:
        continue
    s = s.replace("<title>%s</title>" % old, "<title>%s</title>" % new, 1)
    s = s.replace('<meta property="og:title" content="%s">' % old, '<meta property="og:title" content="%s">' % new, 1)
    open(p, "w", encoding="utf-8").write(s)

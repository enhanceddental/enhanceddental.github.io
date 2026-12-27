#!/usr/bin/env python3
"""Owner's ask (27 Dec 2026): don't mention the year the clinic opened; Arabic home intro in Egyptian Arabic.
Idempotent: each replacement runs only if the old text is still there."""
import sys, os, re
root = sys.argv[1]

AR_HOME_OLD1 = "افتُتحت عيادة إنهانسد لطب الأسنان عام 2025 في ويست جيت بيزنس هب في 6 أكتوبر، بفكرة بسيطة: أن تكون زيارة طبيب الأسنان هادئة وواضحة ومصمّمة لك."
AR_HOME_NEW1 = "عيادة إنهانسد لطب الأسنان في ويست جيت بيزنس هب في 6 أكتوبر، وفكرتها بسيطة: إن زيارة دكتور الأسنان تبقى هادية وواضحة ومعمولة عشانك."
AR_HOME_OLD2 = "يبدأ كل علاج بالشرح: ما الذي نراه، وبماذا ننصح، ولماذا. والقرار لك بعد أن تتضح لك الصورة كاملة."
AR_HOME_NEW2 = "كل علاج بيبدأ بالشرح: بنشوف إيه، وبننصح بإيه، وليه. والقرار في الآخر قرارك، بعد ما الصورة كلها تبقى واضحة قدامك."

R = {
 "index.html": [(AR_HOME_OLD1, AR_HOME_NEW1), (AR_HOME_OLD2, AR_HOME_NEW2)],
 "en/index.html": [("Enhanced Dental Clinic opened in 2025 in Westgate Business Hub, 6th of October, with a simple idea:",
                    "Enhanced Dental Clinic in Westgate Business Hub, 6th of October, is built on a simple idea:")],
 "about.html": [("افتُتحت عيادة إنهانسد لطب الأسنان عام 2025 بهدف واحد:", "افتُتحت عيادة إنهانسد لطب الأسنان بهدف واحد:"),
                ("إنهانسد لطب الأسنان، افتُتحت عام 2025 في ويست جيت بيزنس هب، 6 أكتوبر:", "إنهانسد لطب الأسنان في ويست جيت بيزنس هب، 6 أكتوبر:")],
 "en/about.html": [("Enhanced Dental Clinic opened in 2025 with one goal:", "Enhanced Dental Clinic was built around one goal:"),
                   ("Enhanced Dental Clinic, opened in 2025 at Westgate Business Hub, 6th of October:", "Enhanced Dental Clinic at Westgate Business Hub, 6th of October:")],
 "llms.txt": [("Enhanced Dental Clinic, opened in 2025 at Westgate Business Hub, 6th of October:", "Enhanced Dental Clinic at Westgate Business Hub, 6th of October:")],
 "de/index.html": [("Die Enhanced Dental Clinic wurde 2025 im Westgate Business Hub eröffnet.", "Die Enhanced Dental Clinic liegt im Westgate Business Hub.")],
 "de/klinik.html": [("Die Enhanced Dental Clinic wurde 2025 eröffnet.", "Die Enhanced Dental Clinic liegt im Westgate Business Hub.")],
 "es/index.html": [("Enhanced Dental Clinic abrió en 2025 en Westgate Business Hub con", "Enhanced Dental Clinic abrió en Westgate Business Hub con")],
 "es/clinica.html": [("Enhanced Dental Clinic abrió en 2025.", "Enhanced Dental Clinic está en Westgate Business Hub.")],
 "ru/index.html": [("Enhanced Dental Clinic открылась в 2025 году в Westgate Business Hub.", "Enhanced Dental Clinic открылась в Westgate Business Hub.")],
 "ru/klinika.html": [("Enhanced Dental Clinic открылась в 2025 году.", "Enhanced Dental Clinic находится в Westgate Business Hub.")],
 "hi/index.html": [("Enhanced Dental Clinic 2025 में Westgate Business Hub में खुला।", "Enhanced Dental Clinic Westgate Business Hub में है।")],
 "hi/clinic.html": [("Enhanced Dental Clinic 2025 में खुला।", "Enhanced Dental Clinic Westgate Business Hub में है।")],
}
n = 0
for rel, pairs in R.items():
    p = os.path.join(root, rel)
    if not os.path.exists(p):
        continue
    s = open(p, encoding="utf-8").read(); o = s
    for old, new in pairs:
        if old in s:
            s = s.replace(old, new); n += s.count(new) and 1
    if s != o:
        open(p, "w", encoding="utf-8").write(s)
# founding year out of structured data
fd = 0
for d, _, files in os.walk(root):
    for f in files:
        if not f.endswith(".html"):
            continue
        p = os.path.join(d, f)
        s = open(p, encoding="utf-8").read()
        t = re.sub(r'"foundingDate":\s*"\d{4}",\s*', "", s)
        t = re.sub(r',\s*"foundingDate":\s*"\d{4}"', "", t)
        if t != s:
            open(p, "w", encoding="utf-8").write(t); fd += 1
print(f"no-founding-year: {n} text replacements, foundingDate removed from {fd} pages")

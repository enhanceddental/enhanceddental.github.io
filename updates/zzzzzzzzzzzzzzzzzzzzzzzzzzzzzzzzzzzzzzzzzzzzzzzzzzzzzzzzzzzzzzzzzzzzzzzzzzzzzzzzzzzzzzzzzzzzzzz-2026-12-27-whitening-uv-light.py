#!/usr/bin/env python3
"""Owner's fact (Dec 2026): in-clinic whitening is activated with a UV light, not a laser.
Replaces "laser whitening" wording in every language. Leaves the "laser filling"
explanations alone (they already say the curing light is not a laser).
Skips the emergency and children's pages, which another project is redrafting.
The whitening pages' search descriptions keep the words people search for, honestly:
"often called laser whitening". Idempotent."""
import sys, os, re
root = sys.argv[1]
SKIP = {"emergency-dental-care.html", "en/emergency-dental-care.html",
        "kids-dentistry.html", "en/kids-dentistry.html"}

def fix(s):
    s = re.sub(r"\b[Ll]aser( teeth)? whitening", lambda m: "UV-light" + (m.group(1) or "") + " whitening", s)
    s = s.replace("activated with a laser", "activated with a UV light")
    s = s.replace("Laser teeth whitening", "UV-light teeth whitening")
    # Arabic: every "بالليزر" except the laser-filling explainer heading
    s = s.replace("حشو الأسنان بالليزر", "\x00KEEP\x00")
    s = s.replace("بالليزر", "بضوء UV")
    s = s.replace("\x00KEEP\x00", "حشو الأسنان بالليزر")
    # German, Spanish, Russian, Chinese
    s = s.replace("Laser-Bleaching", "UV-Bleaching").replace("mit einem Laser aktiviert", "mit UV-Licht aktiviert")
    s = s.replace("Blanqueamiento dental con láser", "Blanqueamiento dental con luz UV")
    s = s.replace("Blanqueamiento con láser", "Blanqueamiento con luz UV").replace("se activa con láser", "se activa con luz UV")
    s = s.replace("активируют лазером", "активируют УФ-светом").replace("Лазерное отбеливание", "Отбеливание УФ-светом")
    s = s.replace("并用激光激活", "并用紫外线灯激活")
    return s

changed = 0
for d, _, files in os.walk(root):
    for f in files:
        if not f.endswith((".html", ".txt", ".xml", ".json")):
            continue
        p = os.path.join(d, f)
        rel = os.path.relpath(p, root).replace(os.sep, "/")
        if rel in SKIP:
            continue
        s = open(p, encoding="utf-8").read()
        t = fix(s)
        if t != s:
            open(p, "w", encoding="utf-8").write(t); changed += 1

DESC = {
 "en/teeth-whitening.html": ("In-clinic UV-light teeth whitening from EGP 3,000, supervised by the dentist. Westgate Business Hub, 6th of October, near Sheikh Zayed. See a real before &amp; after.",
                             "In-clinic UV-light whitening (often called laser whitening) from EGP 3,000, supervised by the dentist. Westgate Business Hub, 6th of October, near Sheikh Zayed."),
 "teeth-whitening.html": ("تبييض الأسنان بضوء UV في العيادة تحت إشراف الطبيب، يبدأ من 3,000 جنيه. ويست جيت بيزنس هب، 6 أكتوبر، قرب الشيخ زايد. شاهد حالة قبل وبعد واحجز عبر واتساب.",
                          "تبييض الأسنان بضوء UV في العيادة (اللي ناس كتير بتسميه تبييض بالليزر) تحت إشراف الطبيب، يبدأ من 3,000 جنيه. ويست جيت بيزنس هب، 6 أكتوبر، قرب الشيخ زايد."),
}
for rel, (old, new) in DESC.items():
    p = os.path.join(root, rel)
    if os.path.exists(p):
        s = open(p, encoding="utf-8").read()
        t = s.replace(f'name="description" content="{old}"', f'name="description" content="{new}"')
        if t != s:
            open(p, "w", encoding="utf-8").write(t)
print(f"whitening-uv-light: {changed} files updated")

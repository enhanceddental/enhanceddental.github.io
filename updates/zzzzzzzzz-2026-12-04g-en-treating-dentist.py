#!/usr/bin/env python3
"""English root canal and implant pages: show the treating dentist, as their
Arabic versions already do (Dr. Momen Gabr performs all root canal treatment;
Dr. Mahmoud Atef places implants). Inserted before the at-a-glance block.
Idempotent."""
import os, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"
LINE = ('<p class="lead" style="margin:0 0 28px"><a href="doctors.html" style="color:var(--gold)">'
        'Your dentist: Dr. %s</a></p>')
PAGES = {
    "en/root-canal-treatment.html": "Momen Gabr, endodontist (MSc and PhD, Ain Shams University; Lecturer of Endodontics)",
    "en/dental-implants.html": "Mahmoud Atef, oral surgeon &amp; implantologist",
}
for page, who in PAGES.items():
    p = os.path.join(root, page)
    if not os.path.exists(p):
        continue
    s = open(p, encoding="utf-8").read()
    if "Your dentist: Dr." in s or "<!--aeo-glance-->" not in s:
        continue
    s = s.replace("<!--aeo-glance-->", (LINE % who) + "<!--aeo-glance-->", 1)
    open(p, "w", encoding="utf-8").write(s)
    print("treating dentist added:", page)

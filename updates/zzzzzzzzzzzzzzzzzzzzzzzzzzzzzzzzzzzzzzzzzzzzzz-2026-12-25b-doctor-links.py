#!/usr/bin/env python3
"""Point the "who treats you" lines at the treating doctor's own profile page.

Only links that went to the general doctors page are moved. Links to the local
specialist pages stay as they are. The root canal price page has no such line,
so the doctor's name in its first FAQ answer becomes a link. Safe to run twice.
"""
import re
import sys
from pathlib import Path

PUB = Path(sys.argv[1])
DOCTORS = {
    "dr-momen-gabr.html": ("مؤمن جبر", "Momen Gabr"),
    "dr-mahmoud-atef.html": ("محمود عاطف", "Mahmoud Atef"),
}
OTHERS = ("أحمد ناصر", "Ahmed Nasser")
LINK = re.compile(r'<a href="doctors\.html"([^>]*)>([^<]*)</a>')


def retarget(m):
    attrs, text = m.group(1), m.group(2)
    hits = [page for page, names in DOCTORS.items() if any(n in text for n in names)]
    if len(hits) != 1 or any(n in text for n in OTHERS):
        return m.group(0)
    return f'<a href="{hits[0]}"{attrs}>{text}</a>'


changed = 0
for path in sorted(PUB.glob("*.html")) + sorted(PUB.glob("en/*.html")):
    old = path.read_text(encoding="utf-8")
    new = LINK.sub(retarget, old)
    if path.name == "root-canal-cost.html":
        name = "Dr. Momen Gabr" if path.parent.name == "en" else "د. مؤمن جبر"
        head, mark, faq = new.partition("<!--momen-faq-->")
        first = faq.split("</details>")[0]
        if mark and 'href="dr-momen-gabr.html"' not in first:
            # the question itself must stay plain text
            q, sep, a = first.partition("</summary>")
            if sep and name in a:
                linked = q + sep + a.replace(
                    name, f'<a href="dr-momen-gabr.html" style="color:var(--gold)">{name}</a>', 1)
                new = head + mark + faq.replace(first, linked, 1)
    if new != old:
        path.write_text(new, encoding="utf-8")
        changed += 1

for page in DOCTORS:
    for folder in (PUB, PUB / "en"):
        linked = sum(
            f'<a href="{page}" style' in p.read_text(encoding="utf-8")
            for p in folder.glob("*.html") if p.name != page
        )
        if linked < 3:
            sys.exit(f"doctor links: only {linked} pages link {folder.name}/{page}")
print(f"doctor links: {changed} pages changed")

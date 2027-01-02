#!/usr/bin/env python3
"""English Hollywood smile page: a line for patients travelling to Egypt (Search Console shows
English "hollywood smile" searches from Kuwait at position 16), linking to the existing Gulf FAQ and
visitors pages. Links only; no Gulf prices. Placed before "Visiting the clinic". Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
p = root / "en/hollywood-smile.html"
t = p.read_text(encoding="utf-8")
MARK = "<!--hollywood-visitors-->"
ANCHOR = "<h2>Visiting the clinic</h2>"
if MARK not in t:
    if ANCHOR not in t:
        print("anchor missing"); sys.exit(1)
    line = (MARK + '<p>Travelling to Egypt for your smile? Planning starts with photos and, where needed, X-rays, '
            'and the veneers are fitted over more than one visit. See <a href="dental-treatment-egypt-gulf-faq.html">'
            'questions from Gulf patients</a> and <a href="dental-care-for-visitors-to-egypt.html">dental care for '
            'visitors to Egypt</a>.</p>')
    t = t.replace(ANCHOR, line + ANCHOR, 1)
    p.write_text(t, encoding="utf-8")
    print("hollywood visitors line: added")
else:
    print("hollywood visitors line: already there")

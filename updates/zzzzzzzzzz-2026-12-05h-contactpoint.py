#!/usr/bin/env python3
"""Clinic schema: add a ContactPoint (phone, WhatsApp-reachable reservations line, Arabic + English).
Same facts as the visible contact details. Idempotent."""
import json, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"
CP = {"@type": "ContactPoint", "telephone": "+201033522085", "contactType": "reservations",
      "availableLanguage": ["ar", "en"], "areaServed": "EG"}


def fix(m):
    try:
        d = json.loads(m.group(1))
    except ValueError:
        return m.group(0)
    t = d.get("@type")
    if not ((isinstance(t, list) and "Dentist" in t) or t == "Dentist") or "contactPoint" in d:
        return m.group(0)
    d["contactPoint"] = CP
    return '<script type="application/ld+json">%s</script>' % json.dumps(d, ensure_ascii=False)


n = 0
for dp, _, fs in os.walk(root):
    for f in fs:
        if f.endswith(".html"):
            p = os.path.join(dp, f)
            s = open(p, encoding="utf-8").read()
            if '"Dentist"' not in s:
                continue
            t = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix, s, flags=re.S)
            if t != s:
                open(p, "w", encoding="utf-8").write(t); n += 1
print("contactPoint added in", n, "files")

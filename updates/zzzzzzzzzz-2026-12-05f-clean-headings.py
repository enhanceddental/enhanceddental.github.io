#!/usr/bin/env python3
"""Clean, professional headings (owner request, 5 Dec 2026). Idempotent.
The location is removed from the big H1 ("Dental Implants in 6th of October" -> "Dental Implants")
and from the breadcrumb, and shown instead as a small gold label above the heading, using the
site's existing .eyebrow style. The location stays in the <title>, meta description and
structured data. The 6th of October location page keeps its heading (the location is its topic)."""
import os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"
KEEP = {"dentist-6th-of-october.html"}
LABEL = {"ar": "6 أكتوبر · ويست جيت بيزنس هب", "en": "6th of October · Westgate Business Hub"}
PHRASES = [" في 6 أكتوبر", " in 6th of October"]
# main treatment pages get the small label too, so every treatment page looks the same
CORE = {"teeth-whitening", "veneers", "dental-implants", "root-canal-treatment", "scaling-and-polishing", "cosmetic-fillings",
        "extractions-wisdom-teeth", "kids-dentistry", "orthodontics", "emergency-dental-care", "dental-crowns",
        "hollywood-smile", "cosmetic-dentistry", "clear-aligners", "gum-treatment", "general-dentistry"}


def strip(text):
    for ph in PHRASES:
        text = text.replace(ph, "")
    return text


n = 0
for dp, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith(".html") or f in KEEP:
            continue
        p = os.path.join(dp, f)
        s = open(p, encoding="utf-8").read()
        m = re.search(r'<h1 class="display h1">([^<]*)</h1>', s)
        if not m or '<p class="eyebrow" style="margin:0 0 18px">' in s[max(0, m.start() - 120):m.start()]:
            continue
        if not any(ph in m.group(1) for ph in PHRASES) and f[:-5] not in CORE:
            continue
        lang = "ar" if re.search(r'<html[^>]*lang="ar"', s) else "en"
        h1 = '<p class="eyebrow" style="margin:0 0 18px">%s</p><h1 class="display h1">%s</h1>' % (LABEL[lang], strip(m.group(1)))
        t = s[:m.start()] + h1 + s[m.end():]
        # breadcrumb: current page name without the location
        t = re.sub(r'(<span aria-current="page">)([^<]*)(</span></nav>)', lambda x: x.group(1) + strip(x.group(2)) + x.group(3), t, count=1)
        open(p, "w", encoding="utf-8").write(t); n += 1
print("clean headings on", n, "pages")

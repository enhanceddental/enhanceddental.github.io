#!/usr/bin/env python3
"""Owner, 1 Jan 2027: "I don't want any 2026 on my website". Runs after every other patch.
- 'Last updated' lines: these pages change today (this patch), so they read 1 January 2027.
- Privacy page: its revision date line is removed rather than moved.
- Review labels: the month and year are dropped ("Google review").
- Exchange-rate, customs, visa and map source dates: the year is dropped, day and month kept.
- Copyright line: 2027. Structured data dateModified: 2027-01-01 (changed today); datePublished kept.
No price or other figure changes. tools/qa_check.py is not touched; the patch exits non-zero if a
visible 2026 is left."""
import sys, re, html, pathlib
root = pathlib.Path(sys.argv[1])
AR_M = "يناير|فبراير|مارس|أبريل|مايو|يونيو|يوليو|أغسطس|سبتمبر|أكتوبر|نوفمبر|ديسمبر"
EN_M = "January|February|March|April|May|June|July|August|September|October|November|December"
LAST = [
    (rf"(آخر تحديث(?: للأسعار)?|آخر مراجعة): \d{{1,2}} (?:{AR_M}) 2026", r"\1: 1 يناير 2027"),
    (rf"Last updated: \d{{1,2}} (?:{EN_M}) 2026", "Last updated: 1 January 2027"),
    (r"Stand: \d{1,2}\. (?:November|Dezember) 2026", "Stand: 1. Januar 2027"),
    (r"Actualizado el \d{1,2} de (?:noviembre|diciembre) de 2026", "Actualizado el 1 de enero de 2027"),
    (r"Обновлено: \d{1,2} (?:ноября|декабря) 2026 г\.", "Обновлено: 1 января 2027 г."),
    (r"अपडेट: \d{1,2} (?:नवंबर|दिसंबर) 2026", "अपडेट: 1 जनवरी 2027"),
]
REVIEW = [
    (rf" · (?:{AR_M}) 2026", ""),
    (rf" · (?:{EN_M}) 2026", ""),
    (r"Google · 2026 年 \d{1,2} 月", "Google"),
]
DROP = [
    (rf"(\d{{1,2}} )?({AR_M}) 2026", r"\1\2"),
    (rf"(\d{{1,2}} )?({EN_M}) 2026", r"\1\2"),
    (r"(\d{1,2}\. )?(November|Dezember) 2026", r"\1\2"),
    (r"(\d{1,2} de )?(noviembre|diciembre) de 2026", r"\1\2"),
    (r"(\d{1,2} )?(ноября|декабря|декабрь) 2026 г\.", r"\1\2"),
    (r"(\d{1,2} )?(नवंबर|दिसंबर) 2026", r"\1\2"),
    (r"2026 年 (\d{1,2} 月(?: \d{1,2} 日)?)", r"\1"),
]
COPY = [(r"(©\s*(?:<span data-year[^>]*>)?)2026", r"\g<1>2027")]
MOD = [(r'("dateModified":\s*")2026-\d\d-\d\d', r"\g<1>2027-01-01")]
PRIV = [(r'<p class="updated">[^<]*2026[^<]*</p>', "")]
def visible(t):
    body = re.sub(r"<script[^>]*>.*?</script>|<style[^>]*>.*?</style>", "", t, flags=re.S)
    metas = " ".join(re.findall(r"<(?:title|meta)[^>]*>", body))
    return html.unescape(re.sub(r"<[^>]+>", " ", body)) + metas
files = 0; left = []
for p in list(root.rglob("*.html")) + list(root.glob("*.txt")):
    t = p.read_text(encoding="utf-8"); o = t
    rules = PRIV + LAST + REVIEW + DROP + COPY + MOD if p.name == "privacy.html" else LAST + REVIEW + DROP + COPY + MOD
    for a, b in rules:
        t = re.sub(a, b, t)
    if t != o:
        p.write_text(t, encoding="utf-8"); files += 1
    if "2026" in visible(t):
        left.append(str(p.relative_to(root)))
print(f"no visible 2026: {files} files changed; left: {len(left)} {left[:5]}")
if left:
    sys.exit(1)

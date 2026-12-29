#!/usr/bin/env python3
"""Owner confirmed on 29 Dec 2026 that whitening and scaling prices stay the same for 2027:
date the two whitening price statements January 2027 and move the scaling price pages to 2027. Idempotent."""
import pathlib, re, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
if not (root / "whitening-cost.html").exists():
    sys.exit(0)
DAY = "2026-12-29"


def edit(path, fn):
    p = root / path
    s = p.read_text(encoding="utf-8")
    t = fn(s)
    if t != s:
        p.write_text(t, encoding="utf-8")


for path, old, new in (("whitening-cost.html", "(ديسمبر 2026)", "(يناير 2027)"),
                       ("en/whitening-cost.html", "(December 2026)", "(January 2027)")):
    edit(path, lambda s: s.replace(old, new))
    s = (root / path).read_text(encoding="utf-8")
    if new not in s or old in s:
        raise SystemExit(f"price-year: {path}: price date not updated")

for path, updated in (("scaling-cost.html", "آخر تحديث: 29 ديسمبر 2026"),
                      ("en/scaling-cost.html", "Last updated: 29 December 2026")):
    def fn(s):
        # titles (page and share title), never the publish dates
        s = re.sub(r'(<title>|property="og:title" content=")([^<"]*?)2026', r"\g<1>\g<2>2027", s)
        s = re.sub(r'"dateModified": "[0-9-]+"', f'"dateModified": "{DAY}"', s)
        return re.sub(r'<time datetime="[0-9-]+">(?:آخر تحديث|Last updated): [^<]*</time>',
                      f'<time datetime="{DAY}">{updated}</time>', s)
    edit(path, fn)
    s = (root / path).read_text(encoding="utf-8")
    if "2027" not in re.search(r"<title>.*?</title>", s, re.S).group(0) or updated not in s:
        raise SystemExit(f"price-year: {path}: not updated")

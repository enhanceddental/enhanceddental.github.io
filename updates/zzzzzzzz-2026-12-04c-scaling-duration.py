#!/usr/bin/env python3
"""Scaling session length: 15 to 30 minutes (owner, 4 Dec 2026). Replaces the
older "30 to 60 minutes" wording on the scaling pages, the scaling cost guide
and their FAQ schema (AR + EN). Idempotent."""
import os, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"
REPL = [
    ("الجلسة غالبًا بتاخد من نص ساعة لساعة حسب", "الجلسة غالبًا بتاخد من 15 لـ 30 دقيقة حسب"),
    ("غالبًا من نص ساعة لساعة حسب كمية الجير", "غالبًا من 15 لـ 30 دقيقة حسب كمية الجير"),
    ("الجلسة غالبًا من نص ساعة لساعة،", "الجلسة غالبًا من 15 لـ 30 دقيقة،"),
    ("المدة: من نص ساعة لساعة غالبًا.", "المدة: من 15 لـ 30 دقيقة غالبًا."),
    ("Usually between 30 minutes and an hour, depending", "Usually 15 to 30 minutes, depending"),
    ("A visit usually takes 30 to 60 minutes", "A visit usually takes 15 to 30 minutes"),
    ("Usually 30 to 60 minutes, depending", "Usually 15 to 30 minutes, depending"),
    ("Time: usually 30 to 60 minutes.", "Time: usually 15 to 30 minutes."),
]
n = 0
for dp, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith(".html"):
            continue
        p = os.path.join(dp, f)
        s = t = open(p, encoding="utf-8").read()
        for a, b in REPL:
            t = t.replace(a, b)
        if t != s:
            open(p, "w", encoding="utf-8").write(t)
            n += 1
print("scaling duration updated in", n, "files")

#!/usr/bin/env python3
"""Whitening card blurb: say laser whitening (matches the whitening page and Google profile)."""
import glob, os, sys
root = sys.argv[1] if len(sys.argv) > 1 else "public"
REPL = [
 ("جلسة تبييض في العيادة بمادة تبييض طبية تحت إشراف الطبيب، مع حماية كاملة للثة.",
  "جلسة تبييض بالليزر في العيادة بمادة تبييض طبية تحت إشراف الطبيب، مع حماية كاملة للثة."),
 ("In-clinic whitening with a professional whitening gel, supervised by the dentist, with your gums fully protected.",
  "In-clinic laser whitening with a professional whitening gel, supervised by the dentist, with your gums fully protected."),
]
n = 0
for p in glob.glob(os.path.join(root, "**", "*.html"), recursive=True):
    s = open(p, encoding="utf-8").read()
    t = s
    for a, b in REPL:
        t = t.replace(a, b)
    if t != s:
        open(p, "w", encoding="utf-8").write(t); n += 1
print("laser blurb updated in", n, "files")

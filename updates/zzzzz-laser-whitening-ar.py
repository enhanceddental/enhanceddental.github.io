#!/usr/bin/env python3
"""Runs after the zzz Arabic scripts: Arabic whitening card says laser (matches page + Google profile)."""
import glob, os, sys
root = sys.argv[1] if len(sys.argv) > 1 else "public"
A = "جلسة تبييض في العيادة بمادة تبييض طبية"
B = "جلسة تبييض بالليزر في العيادة بمادة تبييض طبية"
n = 0
for p in glob.glob(os.path.join(root, "**", "*.html"), recursive=True):
    s = open(p, encoding="utf-8").read()
    if A in s:
        open(p, "w", encoding="utf-8").write(s.replace(A, B)); n += 1
print("arabic laser blurb updated in", n, "files")

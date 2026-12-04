#!/usr/bin/env python3
"""WhatsApp prefill without a source tag (owner, 4 Dec 2026): drops "(من الموقع)"
and "(via website)" from every wa.me link and from the booking form message
(assets/js/site.js). Handles URL-encoded and plain forms. Idempotent."""
import os, sys
from urllib.parse import quote

root = sys.argv[1] if len(sys.argv) > 1 else "public"
TAGS = [" (من الموقع)", " (via website)"]
REPL = []
for t in TAGS:
    REPL.append(t)                                    # plain text / JS string
    REPL.append(quote(t, safe=""))                    # %20%28...%29
    REPL.append(quote(t, safe="()"))                  # %20(...)
    REPL.append(quote(t, safe="").replace("%20", "+"))
n = 0
for dp, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith((".html", ".js")):
            continue
        p = os.path.join(dp, f)
        s = t = open(p, encoding="utf-8").read()
        for a in REPL:
            t = t.replace(a, "")
        if t != s:
            open(p, "w", encoding="utf-8").write(t)
            n += 1
print("whatsapp source tag removed in", n, "files")

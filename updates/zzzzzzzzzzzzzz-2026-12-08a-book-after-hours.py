#!/usr/bin/env python3
"""Book pages, 8 Dec 2026 (owner: "If they WhatsApp we reply 24/7").
1. /book.html and /en/book.html: add the after-hours WhatsApp line under the
   opening hours, the same wording the contact pages already use.
2. Book pages: the "message ready" heading was an H3 straight after the H1
   (heading skip). Make it an H2 and give it the same styling. Idempotent."""
import os, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"

ADD = {
    "book.html": ("<dt>المواعيد</dt><dd>السبت – الخميس · من 2 ظهرًا حتى 10 مساءً</dd></div>",
                  '<div><dt>بعد 10 مساءً</dt><dd>ابعتلنا واتساب على <span class="ltr">010 33522085</span> وهنرد عليك، '
                  'خط طوارئ الأسنان شغال 24 ساعة. <a href="emergency-dental-care.html">طوارئ الأسنان</a></dd></div>'),
    os.path.join("en", "book.html"): ("<dt>Opening hours</dt><dd>Sat–Thu · 2:00 PM – 10:00 PM</dd></div>",
                  '<div><dt>After 10 PM</dt><dd>WhatsApp us on <span class="ltr">010 33522085</span>; '
                  'our dental emergency line answers 24/7. <a href="emergency-dental-care.html">Emergency dental care</a></dd></div>'),
}
HEAD = [("<h3>رسالتك جاهزة</h3>", "<h2>رسالتك جاهزة</h2>"),
        ("<h3>Your message is ready</h3>", "<h2>Your message is ready</h2>")]

n = 0
for rel, (anchor, block) in ADD.items():
    p = os.path.join(root, rel)
    if not os.path.exists(p):
        continue
    s = t = open(p, encoding="utf-8").read()
    if block not in t and anchor in t:
        t = t.replace(anchor, anchor + block, 1)
    for a, b in HEAD:
        t = t.replace(a, b)
    if t != s:
        open(p, "w", encoding="utf-8").write(t); n += 1

css = os.path.join(root, "assets", "css", "site.css")
if os.path.exists(css):
    s = t = open(css, encoding="utf-8").read()
    if ".result h2," not in t:
        t = t.replace(".result h3{", ".result h2,.result h3{", 1)
        t = t.replace("html[lang=ar] .result h3{", "html[lang=ar] .result h2,html[lang=ar] .result h3{", 1)
    if t != s:
        open(css, "w", encoding="utf-8").write(t); n += 1
print("book after-hours + heading:", n, "files")

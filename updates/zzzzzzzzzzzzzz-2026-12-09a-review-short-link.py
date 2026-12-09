#!/usr/bin/env python3
"""Short review link, 9 Dec 2026: enhanceddentalclinic.com/review opens the
clinic's Google review form. For WhatsApp messages, cards and receipts, so
patients see the clinic's own address instead of a long Google URL.
noindex (kept out of search and the sitemap). Idempotent."""
import os, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"
URL = "https://search.google.com/local/writereview?placeid=ChIJvfYyawBXWBQRUVuQn_mC864"
PAGE = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, follow">
<meta name="description" content="اكتب تقييمك لعيادة إنهانسد لطب الأسنان على جوجل.">
<title>قيّم تجربتك | Enhanced Dental Clinic</title>
<link rel="canonical" href="https://enhanceddentalclinic.com/review.html">
<meta http-equiv="refresh" content="0; url=%(u)s">
<link rel="icon" href="favicon.ico">
<style>
body{margin:0;min-height:100vh;display:grid;place-items:center;background:#12100E;color:#EDE6DA;font-family:"Noto Naskh Arabic",Tahoma,serif;text-align:center;padding:24px}
h1{font-weight:600;font-size:26px;margin:0 0 10px}
p{margin:0 0 22px;color:#cfc6b8;line-height:1.7}
a{display:inline-block;background:#C8A97E;color:#12100E;text-decoration:none;padding:12px 26px;border-radius:2px;font-weight:600}
small{display:block;margin-top:18px;color:#a89f92;font-family:Georgia,serif;direction:ltr}
</style>
</head>
<body>
<main>
<h1>قيّم تجربتك مع إنهانسد</h1>
<p>بنفتح لك صفحة التقييم على جوجل… قول رأيك بصراحة.</p>
<a href="%(u)s">اكتب تقييمك على جوجل</a>
<small>Opening Google reviews for Enhanced Dental Clinic…</small>
</main>
<script>location.replace(%(j)r);</script>
</body>
</html>
""" % {"u": URL.replace("&", "&amp;"), "j": URL}

p = os.path.join(root, "review.html")
old = open(p, encoding="utf-8").read() if os.path.exists(p) else None
if old != PAGE:
    open(p, "w", encoding="utf-8").write(PAGE)
    print("review.html written")
else:
    print("review.html unchanged")

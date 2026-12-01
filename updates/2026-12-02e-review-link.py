# Cycle 4 (2 Dec 2026): short review link https://enhanceddentalclinic.com/review
# Redirects to the clinic's official Google review form (from Business Profile > Ask for reviews).
# Using our own URL on QR codes and WhatsApp messages means the destination can be changed later
# without reprinting anything. noindex, and not listed in the sitemap. Idempotent.
import pathlib, sys
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
G = "https://g.page/r/CVFbkJ_5gvOuEBM/review"
page = f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>قيّم عيادة إنهانسد على جوجل | Review Enhanced Dental Clinic</title>
<link rel="canonical" href="{G}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<meta http-equiv="refresh" content="0; url={G}">
<style>body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#14100D;color:#EFE6D8;font:16px/1.7 system-ui,-apple-system,"Segoe UI",Tahoma,sans-serif;text-align:center;padding:24px}}a{{color:#D5B583}}</style>
<script>location.replace({G!r});</script>
</head>
<body>
<main><p>شكرًا إنك اخترت إنهانسد ❤️<br>بنحوّلك لصفحة التقييم على جوجل…</p>
<p lang="en" dir="ltr">Thank you for choosing Enhanced. Taking you to Google reviews…</p>
<p><a href="{G}">اضغط هنا لو الصفحة ماتفتحتش · Tap here if it doesn't open</a></p></main>
</body>
</html>
"""
for rel in ("review.html", "review/index.html"):
    f = root / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    if not f.exists() or f.read_text(encoding="utf-8") != page:
        f.write_text(page, encoding="utf-8")
print("review link ready")

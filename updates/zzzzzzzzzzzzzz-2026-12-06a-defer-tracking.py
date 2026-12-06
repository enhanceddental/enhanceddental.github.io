# Idempotent patch (6 Dec 2026, owner-approved): load Google Tag Manager and the Meta Pixel
# library after the page has painted, on the visitor's first interaction or 3 s after load,
# whichever comes first. Mobile PSI showed LCP 5.0 s with ~2 s "element render delay"
# while GTM (180 KB) and fbevents.js (100 KB) competed with the hero image.
# Nothing about tracking logic changes: dataLayer/gtag() and the fbq() stub still exist
# from the first byte, so PageView, click_call, click_whatsapp, generate_lead, Contact and
# ClickBook events are queued and sent once the libraries arrive.
# Trade-off accepted by the owner: visitors who leave within ~3 s without touching
# the page are no longer counted. Rollback: delete this file and redeploy.
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
MARK = "<!-- deferred-tracking v1 -->"
GTM_TAG = '<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-W9J4NVNS"></script>'
FB_INSERT = "t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)"
LOADER = MARK + """<script>(function(){var d=0,E=['pointerdown','keydown','scroll','touchstart'];function go(){if(d)return;d=1;E.forEach(function(e){removeEventListener(e,go,{passive:true})});['https://www.googletagmanager.com/gtm.js?id=GTM-W9J4NVNS','https://connect.facebook.net/en_US/fbevents.js'].forEach(function(u){var s=document.createElement('script');s.async=true;s.src=u;document.head.appendChild(s)})}E.forEach(function(e){addEventListener(e,go,{passive:true})});if(document.readyState==='complete')setTimeout(go,3000);else addEventListener('load',function(){setTimeout(go,3000)})})();</script>"""

changed = skipped = 0
for p in root.rglob("*.html"):
    s = p.read_text(encoding="utf-8")
    if MARK in s or "</head>" not in s:
        skipped += 1
        continue
    t = s.replace(GTM_TAG, "", 1)
    had_gtm = t != s
    u = t.replace(FB_INSERT, "", 1)
    had_fb = u != t
    if not (had_gtm or had_fb):
        skipped += 1
        continue
    u = u.replace("</head>", LOADER + "</head>", 1)
    p.write_text(u, encoding="utf-8")
    changed += 1
print("deferred tracking on", changed, "pages; skipped", skipped)

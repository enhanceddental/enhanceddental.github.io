"""31 Dec 2026: on the booking pages a WhatsApp, call or form lead carries the treatment picked in the form, as treatment pages
already do. The small page-path links get a taller tap area; nothing moves on screen.
Idempotent; stops the build if the tracking script changes."""
import sys, pathlib

root = pathlib.Path(sys.argv[1])
PICK = "treatment:(document.getElementById('treatment')||{}).value||''"
for f in ("book.html", "en/book.html"):
    p = root / f; s = p.read_text(encoding="utf-8")
    for old, new in (("{link_url:h.split('?')[0]}", "{link_url:h.split('?')[0]," + PICK + "}"), ("{method:ev.slice(6)}", "{method:ev.slice(6)," + PICK + "}")):
        if new in s: continue
        if s.count("gtag('event'," + ("ev," if "link" in old else "'generate_lead',") + old) != 1: raise SystemExit(f"lead treatment: {f}: event not found")
        s = s.replace(old, new, 1)
    p.write_text(s, encoding="utf-8")
css = root / "assets/css/site.css"; s = css.read_text(encoding="utf-8")
RULE = '.crumbs a{position:relative}.crumbs a:after{content:"";position:absolute;inset:-14px -4px}'
if RULE not in s: css.write_text(s + "\n" + RULE + "\n", encoding="utf-8")
print("lead treatment: booking pages and tap area done")

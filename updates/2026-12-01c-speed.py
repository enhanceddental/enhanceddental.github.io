# Faster first screen (Core Web Vitals) without changing the look:
# hero text and photo paint immediately (no opacity fade), no 280 ms delay on link clicks.
import pathlib, sys
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
css = root / "assets/css/site.css"; js = root / "assets/js/site.js"
c = css.read_text(encoding="utf-8")
pairs = [
    (".page-fade{animation:fadein .6s var(--ease) both}", ".page-fade{}"),
    (".hero-media{animation:fadein 1.8s var(--ease) both}", ".hero-media{}"),
    (".enter{animation:rise 1.2s var(--ease) both}", ".enter{animation:riseT .7s var(--ease) both}"),
]
for a, b in pairs:
    if a in c: c = c.replace(a, b)
if "@keyframes riseT" not in c:
    c += "\n@keyframes riseT{from{transform:translateY(14px)}to{transform:none}}\n"
css.write_text(c, encoding="utf-8")
j = js.read_text(encoding="utf-8")
a = "/* Gentle page transition for internal links */\n  if (!reduce) {"
if a in j:
    js.write_text(j.replace(a, "/* Gentle page transition for internal links (off: faster navigation) */\n  if (false) {"), encoding="utf-8")
print("speed: css+js updated")

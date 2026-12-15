"""Owner asked (15 Dec) for the reception photo to be the clinic's main photo everywhere,
and noted Google now shows 307 reviews (checked on the Google profile the same day).
1. Schema "image": plain reception photo (hero.jpg) first, then the existing og.jpg card.
2. Review count 306 -> 307 in visible text, FAQ answers and llms.txt.
Only exact phrases are touched (SVG paths and other numbers are left alone). Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
OG = "https://enhanceddentalclinic.com/assets/img/og.jpg"
HERO = "https://enhanceddentalclinic.com/assets/img/hero.jpg"
OLD_IMG = f'"image": "{OG}"'
NEW_IMG = f'"image": ["{HERO}", "{OG}"]'
PAIRS = [
    ("from 306 ", "from 307 "), ("by 306 ", "by 307 "), ("من 306 ", "من 307 "),
    ("<strong>306</strong>", "<strong>307</strong>"), ("<br>306 reviews", "<br>307 reviews"),
]
img = cnt = 0
for p in sorted(list(root.rglob("*.html")) + list(root.rglob("*.txt"))):
    s = p.read_text(encoding="utf-8")
    t = s
    if p.suffix == ".html" and OLD_IMG in t:
        img += t.count(OLD_IMG); t = t.replace(OLD_IMG, NEW_IMG)
    for a, b in PAIRS:
        if a in t:
            cnt += t.count(a); t = t.replace(a, b)
    if t != s:
        p.write_text(t, encoding="utf-8")
print("schema image swaps:", img, "| review count swaps:", cnt)

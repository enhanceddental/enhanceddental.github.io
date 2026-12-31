#!/usr/bin/env python3
"""One Google review count on every page, plus price wording that cannot be misread. Runs last. Idempotent.

TO UPDATE THE REVIEW COUNT: change REVIEWS below and nothing else. tools/qa_check.py stops the deploy
if any two pages still show different counts.
31 Dec 2026, owner: "We're 322 reviews update that everywhere on website" (was 321 on 30 Dec). The Arabic 6 October page still said 318 in one answer.
Prices themselves are unchanged and follow dental-prices.html."""
import sys, re, pathlib

REVIEWS = "322"
root = pathlib.Path(sys.argv[1])
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
from review_count import COUNT

n = 0
for p in sorted(list(root.rglob("*.html")) + list(root.rglob("*.txt"))):
    s = p.read_text(encoding="utf-8")
    t, k = COUNT.subn(REVIEWS, s)
    if t != s:
        p.write_text(t, encoding="utf-8")
    n += k

# An implant "from 6,000" is the implant alone; say so, and give the total with its crown.
# "Veneers from 2,500" is the composite price; E.max is EGP 5,000.
WORDING = {
    "index.html": [("(و6,500 على الزرعة)، والزراعة من 6,000 جنيه.",
                    "(و6,500 على الزرعة)، والزرعة وحدها من 6,000 جنيه، أو من 12,500 جنيه مع تاجها.")],
    "en/index.html": [("(6,500 on an implant) and implants from EGP 6,000.",
                       "(6,500 on an implant), and implants from EGP 6,000 for the implant alone or from EGP 12,500 with its crown.")],
    "dental-prices.html": [("فينير من 2,500 للسن، وزراعة من 6,000 جنيه.",
                            "فينير كومبوزيت من 2,500، والزرعة من 6,000 بدون التاج.")],
    "en/dental-prices.html": [("veneers from 2,500 per tooth, implants from 6,000.",
                               "composite veneers from 2,500, implants from 6,000 without crown."),
                              ("Dental prices in 6th of October: check-up with X-ray 500,", "Dental prices in 6th of October: check-up 500,")],
    "dr-shada-gamal.html": [("فينير من 2,500 جنيه", "فينير كومبوزيت من 2,500 جنيه")],
    "en/dr-shada-gamal.html": [(": veneers from EGP 2,500 per tooth", ": composite veneers from EGP 2,500")],
}
for name, pairs in WORDING.items():
    p = root / name
    s = p.read_text(encoding="utf-8")
    for old, new in pairs:
        if old in s:
            s = s.replace(old, new)
        elif new not in s:
            raise SystemExit("price wording: text not found in %s: %s" % (name, old))
    p.write_text(s, encoding="utf-8")
print("review count %s set in %d places; price wording: %d pages" % (REVIEWS, n, len(WORDING)))

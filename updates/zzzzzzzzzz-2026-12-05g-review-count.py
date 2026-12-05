#!/usr/bin/env python3
"""Google review count on the site = 301 (owner, 5 Dec 2026; matches the profile: 301 reviews, 5.0).
Replaces "300" / "300+" / "more than 300" wherever it states the clinic's review count, AR + EN,
in pages and llms.txt. Leaves the generic example in the "how to choose a dentist" guide
("4.8 from 300 reviews tells you more than 5.0 from 10") untouched. Idempotent.
To update later: change COUNT and redeploy."""
import os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"
COUNT = "301"

RULES = [
    # numbers in the hero / badges
    (r"<strong>300</strong>(تقييم على جوجل|Google reviews)", r"<strong>%s</strong>\1" % COUNT),
    (r"<br>300 (reviews|تقييم)</span>", r"<br>%s \1</span>" % COUNT),
    # English sentences
    (r"(from|by) more than 300 (patient reviews|reviews)", r"\1 %s \2" % COUNT),
    (r"(from|by) 300\+ (reviews|patients|patient reviews)", r"\1 %s \2" % COUNT),
    (r"(?<!4\.8 )from 300 (Google reviews|reviews)", r"from %s \1" % COUNT),
    (r"Google rating 5\.0 from 300 reviews", "Google rating 5.0 from %s reviews" % COUNT),
    # Arabic sentences
    (r"من أكتر من 300 (مريض|تقييم)", r"من %s \1" % COUNT),
    (r"(?<!4\.8 )من 300 (تقييم|مريض)", r"من %s \1" % COUNT),
    (r"(^|[^\d.])300 تقييم(?! بتقولك)", r"\g<1>%s تقييم" % COUNT),
]

n = 0
for d, _, fs in os.walk(root):
    for f in fs:
        if not (f.endswith(".html") or f == "llms.txt"):
            continue
        p = os.path.join(d, f)
        s = t = open(p, encoding="utf-8").read()
        for pat, rep in RULES:
            t = re.sub(pat, rep, t)
        if t != s:
            open(p, "w", encoding="utf-8").write(t); n += 1
print("review count set to", COUNT, "in", n, "files")

"""Short 'coming from abroad' section on the English root canal cost page, the page that
shows for root canal price searches from Germany, Spain, Switzerland and other countries.
Built only from facts already on the site (same prices for visitors, payment methods,
one visit or more, crown on back teeth priced separately). Links the visitors page. Idempotent."""
import sys, os
root = sys.argv[1]
V = "dental-care-for-visitors-to-egypt.html"
MARK = 'id="from-abroad"'
REL = "en/root-canal-cost.html"
ANCHOR = "<h2>Common questions</h2>"
HTML = ('<h2 id="from-abroad">Coming from abroad for a root canal</h2>'
        '<p>Visitors to Egypt pay the same prices as Egyptian patients, shown above in Egyptian pounds. '
        'You can pay by card, or in cash in Egyptian pounds, US dollars or euros.</p>'
        '<p>A root canal can take one visit or more, depending on the tooth and any infection, and a back tooth '
        'usually needs a crown afterwards. Book your first visit early in your stay, and the dentist will tell you '
        'after the X-ray how many visits your tooth needs.</p>'
        '<p><a href="%s">More for visitors to Egypt</a></p>' % V)

p = os.path.join(root, REL)
if not os.path.exists(p):
    print("skip missing", REL)
else:
    s = open(p, encoding="utf-8").read()
    if MARK in s:
        print("already", REL)
    else:
        i = s.find(ANCHOR)
        if i == -1:
            print("WARN no anchor", REL)
        else:
            open(p, "w", encoding="utf-8").write(s[:i] + HTML + s[i:])
            print("updated", REL)

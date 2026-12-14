"""Arabic Hollywood smile page: one short line for visitors to Egypt at the end of the
'your visit to the clinic' list, linking the visitors page. Searchers in Saudi Arabia,
the UAE, Kuwait and Qatar see this page. Facts already on the site only (same prices for
visitors, send travel dates on WhatsApp). Same link style as the list's other links. Idempotent."""
import sys, os
root = sys.argv[1]
REL = "hollywood-smile.html"
V = "dental-care-for-visitors-to-egypt.html"
ANCHOR = "</ul><!--case-photos--><h2>نتائج حقيقية من عيادتنا</h2>"
LI = ('<li>قادم من خارج مصر؟ يدفع الزوار نفس أسعار المرضى المصريين، وأرسل لنا مواعيد إقامتك على واتساب عند الحجز. '
      '<a href="%s" style="color:var(--gold)">معلومات لزوار مصر</a>.</li>' % V)

p = os.path.join(root, REL)
if not os.path.exists(p):
    print("skip missing", REL)
else:
    s = open(p, encoding="utf-8").read()
    if V in s:
        print("already", REL)
    else:
        i = s.find(ANCHOR)
        if i == -1:
            print("WARN no anchor", REL)
        else:
            open(p, "w", encoding="utf-8").write(s[:i] + LI + s[i:])
            print("updated", REL)

#!/usr/bin/env python3
"""Owner, Dec 26: "I want gulf prices on their own not in my main pricelist page". The Arabic Hollywood
smile page still showed 10-tooth totals in riyal, dirham and dinar; they are replaced by the same short
link line the price list uses, pointing to the Gulf page. Gulf pages untouched. Exits non-zero if any
Gulf currency amount is left on the price lists or Hollywood smile pages."""
import sys, re, pathlib
root = pathlib.Path(sys.argv[1])
p = root / "hollywood-smile.html"
t = p.read_text(encoding="utf-8"); o = t
LINK = ('<p>جاي من الخليج؟ <a href="dental-treatment-egypt-gulf-faq.html#currency" style="color:var(--gold)">'
        'الأسعار بالريال والدرهم والدينار</a>.</p>')
t = re.sub(r'(<!--gulf-fx-2026-12-26-->)<p>جاي من الخليج؟.*?</p>', lambda m: m.group(1) + LINK, t, count=1, flags=re.S)
if t != o:
    p.write_text(t, encoding="utf-8")
print("hollywood gulf amounts:", "replaced by link" if t != o else "already link only")
bad = []
for rel in ["dental-prices.html", "en/dental-prices.html", "hollywood-smile.html", "en/hollywood-smile.html"]:
    s = re.sub(r"<script.*?</script>", "", (root / rel).read_text(encoding="utf-8"), flags=re.S)
    if re.search(r"\d[\d,]*\s*(ريال|درهم|دينار)|\b(SAR|AED|KWD|QAR)\s*\d|\d\s*(riyals?|dirhams?|dinars?)\b", s):
        bad.append(rel)
if bad:
    print("Gulf currency amounts left:", bad); sys.exit(1)

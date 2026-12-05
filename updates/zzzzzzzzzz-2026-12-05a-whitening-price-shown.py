#!/usr/bin/env python3
"""Whitening price shown again: owner, 5 Dec 2026, "Whitening from 3000 EGP".
Reverses part 1 of zzzzzz-2026-12-04-seo-whitening-price-scaling-cost.py (which hid it
on 4 Dec), sentence by sentence, so nothing else changes. Restores the price in the
whitening pages, the homepage line, both price tables, llms.txt and the whitening
Service schema. Idempotent."""
import json, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"

# (file name it applies to, or None for any file; text now; text with the price)
SHOW = [
    ("teeth-whitening.html", "The in-clinic whitening price is confirmed after a quick check",
     "In-clinic whitening starts from EGP 3,000. The final price is confirmed after a quick check"),
    ("teeth-whitening.html", "سعر تبييض الأسنان في العيادة بيتحدد بعد الكشف",
     "تبييض الأسنان في العيادة بيبدأ من 3,000 جنيه. والسعر النهائي بيتحدد بعد الكشف"),
    ("teeth-whitening.html", "<dd>Depends on your teeth; ask us on WhatsApp</dd>", "<dd>From EGP 3,000 for in-clinic whitening</dd>"),
    ("teeth-whitening.html", "<dd>حسب الحالة بعد كشف سريع، واسألنا على واتساب</dd>", "<dd>من 3,000 جنيه للتبييض في العيادة</dd>"),
    ("teeth-whitening.html", "In-clinic laser teeth whitening, supervised", "In-clinic laser teeth whitening from EGP 3,000, supervised"),
    ("teeth-whitening.html", "تبييض الأسنان بالليزر في العيادة تحت إشراف الطبيب.", "تبييض الأسنان بالليزر في العيادة تحت إشراف الطبيب، يبدأ من 3,000 جنيه."),
    ("index.html", "In-clinic whitening is done under", "In-clinic whitening starts from EGP 3,000 and is done under"),
    ("index.html", "التبييض في العيادة بيتعمل تحت إشراف", "التبييض في العيادة بيبدأ من 3,000 جنيه، تحت إشراف"),
    ("llms.txt", "- Teeth whitening (in-clinic): price after a quick check (ask on WhatsApp)", "- Teeth whitening (in-clinic): from 3,000"),
]
ROW = re.compile(r'(teeth-whitening\.html"[^>]*>(?:تبييض الأسنان|Teeth whitening)</a>[^<]*</td><td[^>]*>)'
                 r'(?:اسأل على واتساب|Ask on WhatsApp)(</td><td[^>]*>)(?:السعر بعد كشف سريع|Price after a quick check)')

OFFER = {"@type": "Offer", "priceCurrency": "EGP",
         "priceSpecification": {"@type": "PriceSpecification", "priceCurrency": "EGP", "minPrice": 3000},
         "validFrom": "2026-12-05"}


def add_offer(s):
    def rep(m):
        try:
            d = json.loads(m.group(1))
        except ValueError:
            return m.group(0)
        if d.get("@type") == "Service" and d.get("serviceType") == "Teeth Whitening" and "offers" not in d:
            d["offers"] = OFFER
            return '<script type="application/ld+json">%s</script>' % json.dumps(d, ensure_ascii=False)
        return m.group(0)
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', rep, s, flags=re.S)


n = 0
for dp, _, fs in os.walk(root):
    for f in fs:
        if not (f.endswith(".html") or f == "llms.txt"):
            continue
        p = os.path.join(dp, f)
        s = t = open(p, encoding="utf-8").read()
        for only, now, shown in SHOW:
            if only == f and shown not in t:
                t = t.replace(now, shown, 1 if only == "teeth-whitening.html" and "إشراف الطبيب." in now else -1)
        if f == "dental-prices.html":
            t = ROW.sub(lambda m: m.group(1) + ("من 3,000 جنيه" if "تبييض" in m.group(1) else "From EGP 3,000")
                        + m.group(2) + ("السعر النهائي بعد كشف سريع" if "تبييض" in m.group(1) else "Final price after a quick check"), t)
        if f == "teeth-whitening.html":
            t = add_offer(t)
        if t != s:
            open(p, "w", encoding="utf-8").write(t); n += 1
print("whitening price shown:", n, "files")

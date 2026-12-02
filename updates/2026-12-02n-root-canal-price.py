#!/usr/bin/env python3
"""Root canal starting price (owner-confirmed: from 3,000 EGP) on the root
canal and root canal cost pages (AR+EN): title/meta, lead, FAQ (HTML and
FAQPage JSON-LD) and a Service schema with a minimum price. Idempotent."""
import html, json, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"
BASE = "https://enhanceddentalclinic.com/"
MARK = "<!--rc-price-->"

def esc(t):
    return html.escape(t, quote=True)

def set_meta(s, attr, name, val):
    return re.sub(r'(<meta %s="%s" content=")[^"]*(")' % (attr, re.escape(name)),
                  lambda m: m.group(1) + esc(val) + m.group(2), s, count=1)

def set_title(s, t):
    s = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(t), s, count=1, flags=re.S)
    s = set_meta(s, "property", "og:title", t)
    return set_meta(s, "name", "twitter:title", t)

def set_desc(s, d):
    for a, n in (("name", "description"), ("property", "og:description"), ("name", "twitter:description")):
        s = set_meta(s, a, n, d)
    return s

def jsonld_edit(s, typ, fn):
    def rep(m):
        try:
            d = json.loads(m.group(1))
        except ValueError:
            return m.group(0)
        if d.get("@type") != typ:
            return m.group(0)
        fn(d)
        return '<script type="application/ld+json">%s</script>' % json.dumps(d, ensure_ascii=False)
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', rep, s, flags=re.S)

def faq_answer(s, q, a):
    """Replace the answer to question q (HTML + JSON) or add it first."""
    qh = esc(q).replace("&#x27;", "&#x27;")
    pat = r'(<details><summary>%s</summary><p>)[^<]*(</p></details>)' % re.escape(html.escape(q, quote=False))
    if re.search(pat, s):
        s = re.sub(pat, lambda m: m.group(1) + html.escape(a, quote=False) + m.group(2), s, count=1)
    else:
        s = s.replace('<div class="faq">', '<div class="faq"><details><summary>%s</summary><p>%s</p></details>' % (html.escape(q, quote=False), html.escape(a, quote=False)), 1)
    def fn(d):
        items = d.setdefault("mainEntity", [])
        for it in items:
            if it.get("name") == q:
                it["acceptedAnswer"]["text"] = a
                return
        items.insert(0, {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
    return jsonld_edit(s, "FAQPage", fn)

def service(lang, page, name, desc):
    return ('<script type="application/ld+json">%s</script>' % json.dumps({
        "@context": "https://schema.org", "@type": "Service", "name": name, "description": desc,
        "serviceType": "Root canal treatment", "url": BASE + page, "inLanguage": lang,
        "provider": {"@id": BASE + "#clinic"},
        "areaServed": [{"@type": "City", "name": "6th of October City"}, {"@type": "City", "name": "Sheikh Zayed City"}],
        "offers": {"@type": "Offer", "priceCurrency": "EGP", "url": BASE + page,
                   "priceSpecification": {"@type": "PriceSpecification", "minPrice": 3000, "priceCurrency": "EGP"}}},
        ensure_ascii=False))

AR_A = "حشو العصب في إنهانسد بيبدأ من 3,000 جنيه. السعر النهائي بيعتمد على السنة (أمامية ولا ضرس) وعدد القنوات ولو ده إعادة علاج، والتلبيسة بعده بتتحسب لوحدها. بعد الأشعة بتاخد السعر مكتوب قبل ما تبدأ."
EN_A = "Root canal treatment at Enhanced starts from 3,000 EGP. The final price depends on the tooth (front tooth or molar), the number of canals and whether it is a retreatment; a crown afterwards is priced separately. After the X-ray you get the price in writing before you start."

PAGES = {
 "root-canal-treatment.html": dict(lang="ar",
   desc="حشو العصب في 6 أكتوبر والشيخ زايد مع أخصائي علاج جذور، يبدأ من 3,000 جنيه: تشخيص بالأشعة، بنج موضعي، والسعر مكتوب قبل ما تبدأ.",
   faq=[("حشو العصب بكام؟", AR_A)], svc=("حشو العصب وعلاج الجذور", "حشو العصب في 6 أكتوبر مع أخصائي علاج جذور، يبدأ من 3,000 جنيه.")),
 "en/root-canal-treatment.html": dict(lang="en",
   desc="Root canal treatment in 6th of October & Sheikh Zayed with an endodontist, from 3,000 EGP: X-ray diagnosis, local anaesthesia and the price in writing first.",
   faq=[("How much does root canal treatment cost?", EN_A)], svc=("Root canal treatment", "Root canal treatment in 6th of October with an endodontist, from 3,000 EGP.")),
 "root-canal-cost.html": dict(lang="ar",
   title="سعر حشو العصب في 6 أكتوبر 2026: يبدأ من 3,000 جنيه | إنهانسد",
   desc="حشو العصب في إنهانسد، 6 أكتوبر، بيبدأ من 3,000 جنيه. اعرف إيه اللي بيغيّر السعر: نوع السنة، عدد القنوات، إعادة العلاج والتلبيسة بعده.",
   h1=("حشو العصب بكام؟ إيه اللي بيحدد السعر", "حشو العصب بكام؟ يبدأ من 3,000 جنيه"),
   lead=("باختصار: مفيش سعر واحد لحشو العصب.", "باختصار: حشو العصب في إنهانسد بيبدأ من 3,000 جنيه، والسعر النهائي بيختلف من سنة للتانية."),
   faq=[("حشو العصب بكام في إنهانسد؟", AR_A)], svc=("حشو العصب وعلاج الجذور", "سعر حشو العصب في 6 أكتوبر يبدأ من 3,000 جنيه.")),
 "en/root-canal-cost.html": dict(lang="en",
   title="Root Canal Cost in 6th of October (2026): From 3,000 EGP",
   desc="Root canal treatment at Enhanced, 6th of October, starts from 3,000 EGP. What changes the price: the tooth, number of canals, retreatment and a crown afterwards.",
   h1=("How Much Does a Root Canal Cost? What Sets the Price", "How Much Does a Root Canal Cost? From 3,000 EGP"),
   lead=("In short: there is no single price for a root canal.", "In short: a root canal at Enhanced starts from 3,000 EGP, and the final price varies from tooth to tooth."),
   faq=[("How much is a root canal at Enhanced?", EN_A)], svc=("Root canal treatment", "Root canal cost in 6th of October starts from 3,000 EGP.")),
}

for page, c in PAGES.items():
    p = os.path.join(root, page)
    if not os.path.exists(p):
        continue
    s = open(p, encoding="utf-8").read()
    if MARK in s:
        continue
    if "title" in c:
        s = set_title(s, c["title"])
        s = jsonld_edit(s, "Article", lambda d: d.update(headline=c["title"].split(" | ")[0], description=c["desc"]))
        s = jsonld_edit(s, "BreadcrumbList", lambda d: d["itemListElement"][-1].update(name=c["h1"][1]) if d.get("itemListElement") else None)
    s = set_desc(s, c["desc"])
    if "h1" in c:
        o, n = (esc(x).replace("&#x27;", "&#x27;") for x in c["h1"])
        s = s.replace('<h1 class="display h1">%s</h1>' % html.escape(c["h1"][0], quote=False), '<h1 class="display h1">%s</h1>' % html.escape(c["h1"][1], quote=False), 1)
        s = s.replace('<span aria-current="page">%s</span>' % html.escape(c["h1"][0], quote=False), '<span aria-current="page">%s</span>' % html.escape(c["h1"][1], quote=False), 1)
    if "lead" in c:
        s = s.replace(html.escape(c["lead"][0], quote=False), html.escape(c["lead"][1], quote=False), 1)
    for q, a in c["faq"]:
        s = faq_answer(s, q, a)
    s = s.replace("</head>", service(c["lang"], page, *c["svc"]) + MARK + "</head>", 1)
    open(p, "w", encoding="utf-8").write(s)

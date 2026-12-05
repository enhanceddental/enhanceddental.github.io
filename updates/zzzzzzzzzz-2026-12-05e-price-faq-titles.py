#!/usr/bin/env python3
"""Price pages answer the way Egyptians search (owner-approved SEO work, 5 Dec 2026). Idempotent.
1. A first FAQ "... بكام؟" / "How much ...?" (visible + FAQPage schema) on the implant-cost and
   veneers-cost pages, AR + EN. Prices are the published ones (Dec 2026).
2. The price in the <title> of implant cost, veneers cost and whitening cost, AR + EN."""
import html, json, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"

FAQ = {
    "dental-implant-cost.html": ("زراعة الأسنان بكام في 6 أكتوبر؟",
        "في عيادة إنهانسد الزرعة نفسها من 6,000 جنيه (مصري)، و11,000 (كوري)، و13,000 (سويسري)، وتاج الزيركون الألماني على الزرعة 6,500 جنيه (ديسمبر 2026). السعر النهائي بيتأكد بعد الكشف والأشعة."),
    "en/dental-implant-cost.html": ("How much is a dental implant in 6th of October?",
        "At Enhanced Dental Clinic the implant itself is EGP 6,000 (Egyptian), 11,000 (Korean) or 13,000 (Swiss), and the German zirconia crown on the implant is EGP 6,500 (December 2026). The final price is confirmed after the examination and X-ray."),
    "veneers-cost.html": ("الفينير بكام في 6 أكتوبر؟",
        "في عيادة إنهانسد الفينير 5,000 جنيه للسنة الواحدة (ديسمبر 2026)، وعدد السنان بيتحدد بعد الكشف ودراسة الابتسامة."),
    "en/veneers-cost.html": ("How much are veneers in 6th of October?",
        "At Enhanced Dental Clinic veneers are EGP 5,000 per tooth (December 2026). How many teeth you need is decided after the examination and smile assessment."),
}
TITLES = {
    "dental-implant-cost.html": ("سعر زراعة الأسنان في 6 أكتوبر 2026 | إنهانسد", "سعر زراعة الأسنان في 6 أكتوبر 2026: من 6,000 جنيه | إنهانسد"),
    "veneers-cost.html": ("سعر الفينير في 6 أكتوبر 2026 – إنهانسد لطب الأسنان", "سعر الفينير في 6 أكتوبر 2026: 5,000 جنيه للسنة | إنهانسد"),
    "whitening-cost.html": ("سعر تبييض الأسنان في 6 أكتوبر 2026 | إنهانسد", "سعر تبييض الأسنان في 6 أكتوبر 2026: من 3,000 جنيه | إنهانسد"),
    "en/dental-implant-cost.html": ("Dental Implant Cost in 6th of October (2026) | Enhanced", "Dental Implant Cost in 6th of October: From EGP 6,000 | Enhanced"),
    "en/veneers-cost.html": ("Veneer Cost in 6th of October (2026) – Enhanced Dental Clinic", "Veneer Cost in 6th of October: EGP 5,000 per Tooth | Enhanced"),
    "en/whitening-cost.html": ("Teeth Whitening Price in 6th of October (2026) | Enhanced", "Teeth Whitening Price, 6th of October: From EGP 3,000 | Enhanced"),
}

for _old, _new in TITLES.values():
    assert len(_new) <= 65, (_new, len(_new))  # check everything before touching any file

n = 0
for rel in sorted(set(FAQ) | set(TITLES)):
    p = os.path.join(root, rel)
    if not os.path.exists(p):
        continue
    s = t = open(p, encoding="utf-8").read()
    if rel in TITLES:
        old, new = TITLES[rel]
        for o, nw in ((old, new), (html.escape(old, quote=True), html.escape(new, quote=True))):
            t = t.replace(o, nw)
    if rel in FAQ:
        q, a = FAQ[rel]
        if html.escape(q) not in t:
            t = t.replace('<div class="faq">', '<div class="faq"><details><summary>%s</summary><p>%s</p></details>' % (html.escape(q), html.escape(a)), 1)

            def rep(m):
                try:
                    d = json.loads(m.group(1))
                except ValueError:
                    return m.group(0)
                if d.get("@type") != "FAQPage":
                    return m.group(0)
                d["mainEntity"].insert(0, {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
                return '<script type="application/ld+json">%s</script>' % json.dumps(d, ensure_ascii=False)
            t = re.sub(r'<script type="application/ld\+json">(.*?)</script>', rep, t, flags=re.S)
    if t != s:
        open(p, "w", encoding="utf-8").write(t); n += 1
print("price FAQ / titles updated in", n, "files")

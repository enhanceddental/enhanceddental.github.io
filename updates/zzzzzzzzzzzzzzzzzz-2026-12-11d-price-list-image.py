#!/usr/bin/env python3
"""Price list page image (owner, 11 Dec 2026: "I want an elite picture").
Replaces the stock close-up of a scaler in a mouth on dental-prices.html (AR + EN)
with a graded photo of the clinic's own reception and gold signage, titled
"The Price List" in the brand fonts. Also gives both price pages their own
share image (WhatsApp/Facebook/X preview) instead of the generic og.jpg.
Images live in updates/: price-list-{ar,en}.jpg (+ -480.webp) and og-prices-{ar,en}.jpg.
Idempotent."""
import html, pathlib, re, shutil, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
src = pathlib.Path(__file__).resolve().parent
dst = root / "assets" / "img"
dst.mkdir(parents=True, exist_ok=True)
for name in ["price-list-ar.jpg", "price-list-en.jpg", "price-list-ar-480.webp",
             "price-list-en-480.webp", "og-prices-ar.jpg", "og-prices-en.jpg"]:
    shutil.copyfile(src / name, dst / name)

SITE = "https://enhanceddentalclinic.com"
PAGES = {
    "dental-prices.html": ("ar", "", "قائمة أسعار عيادة إنهانسد لطب الأسنان، مع استقبال العيادة وشعارها الذهبي في ويست جيت، 6 أكتوبر",
                           "قائمة أسعار عيادة إنهانسد لطب الأسنان في ويست جيت، 6 أكتوبر"),
    "en/dental-prices.html": ("en", "../", "Enhanced Dental Clinic price list, shown over the clinic's reception and gold signage at Westgate, 6th of October",
                              "Enhanced Dental Clinic price list, Westgate Business Hub, 6th of October"),
}
ASIDE = '<aside class="aside rv"><div class="frame outlined"><picture>'

for rel, (lang, up, alt, og_alt) in PAGES.items():
    p = root / rel
    if not p.exists():
        print("missing", rel); continue
    s = p.read_text(encoding="utf-8"); t = s
    i = t.find(ASIDE)
    if i >= 0:
        a = i + len(ASIDE) - len("<picture>")
        j = t.find("</picture></div>", a) + len("</picture></div>")
        tail = re.match(r'<p class="muted"[^>]*>[^<]*</p>', t[j:])
        if tail:
            j += tail.end()
        pic = ('<picture><source type="image/webp" srcset="{u}assets/img/price-list-{l}-480.webp 480w, {u}assets/img/price-list-{l}.webp 1000w" '
               'sizes="(max-width: 700px) 50vw, 33vw"><img src="{u}assets/img/price-list-{l}.jpg" alt="{a}" '
               'loading="lazy" decoding="async" width="1000" height="1250"></picture></div>').format(u=up, l=lang, a=html.escape(alt, quote=True))
        t = t[:a] + pic + t[j:]
    og = "%s/assets/img/og-prices-%s.jpg" % (SITE, lang)
    t = re.sub(r'(<meta property="og:image" content=")[^"]*(")', r'\g<1>' + og + r'\g<2>', t)
    t = re.sub(r'(<meta name="twitter:image" content=")[^"]*(")', r'\g<1>' + og + r'\g<2>', t)
    t = re.sub(r'(<meta property="og:image:alt" content=")[^"]*(")', lambda m: m.group(1) + html.escape(og_alt, quote=True) + m.group(2), t)
    if t != s:
        p.write_text(t, encoding="utf-8"); print("price list image:", rel)

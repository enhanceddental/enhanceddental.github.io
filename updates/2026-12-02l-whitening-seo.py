#!/usr/bin/env python3
"""Teeth whitening local SEO + conversion (AR+EN). No new pages.

1. Whitening page titles/meta/OG name both 6th of October and Sheikh Zayed;
   laser whitening and the starting price (3,000 EGP, owner-confirmed) added.
2. The clinic's own consented whitening before/after photo (case-2) is shown
   on the whitening pages (it was only in the gallery).
3. A short 'visiting the clinic' block (same pattern as implants/veneers/root
   canal pages) so the page says where the clinic is and how to book.
4. Service schema linking whitening to the clinic entity (#clinic), with
   areaServed and the before/after image.
5. Home page: the Hollywood smile row was previewing the whitening case
   photo; it now previews the smile design case (case-4).
6. Descriptive alt text on the whitening case photo (AR).
7. Image sitemap entries for the whitening photo.
Idempotent."""
import json, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"
BASE = "https://enhanceddentalclinic.com/"
MAPS = "https://maps.google.com/?cid=12606563790575655761"
MARK = "<!--whitening-seo-->"


def rd(p):
    with open(os.path.join(root, p), encoding="utf-8") as f:
        return f.read()


def wr(p, s):
    with open(os.path.join(root, p), "w", encoding="utf-8") as f:
        f.write(s)


def set_meta(h, attr, key, val):
    pat = r'(<meta %s="%s" content=")[^"]*(")' % (attr, re.escape(key))
    return re.sub(pat, lambda m: m.group(1) + val + m.group(2), h, count=1)


GOLD = 'style="color:var(--gold)"'

PAGES = {
    "teeth-whitening.html": dict(
        title="تبييض الأسنان في 6 أكتوبر والشيخ زايد | إنهانسد",
        desc="تبييض الأسنان بالليزر في العيادة تحت إشراف الدكتور، يبدأ من 3,000 جنيه. ويست جيت بيزنس هب، 6 أكتوبر، قريب من الشيخ زايد. شوف حالة قبل وبعد واحجز على واتساب.",
        before="<h2>تبييض في العيادة ولا في البيت؟</h2>",
        figure=('<figure style="margin:8px 0 36px;max-width:440px">'
                '<picture><source type="image/webp" srcset="assets/img/case-2.webp">'
                '<img src="assets/img/case-2.jpg" alt="قبل وبعد تبييض الأسنان لمريض في عيادة إنهانسد، 6 أكتوبر" '
                'loading="lazy" decoding="async" width="1080" height="1349" style="width:100%;height:auto;border-radius:14px"></picture>'
                '<figcaption class="note" style="margin-top:10px">حالة تبييض حقيقية من العيادة، معروضة بموافقة المريض. '
                '<a href="gallery.html" ' + GOLD + '>شوف حالات تانية</a>.</figcaption></figure>'),
        faq="<h2>أسئلة بتتسأل كتير</h2>",
        local=('<h2>زيارتك للعيادة</h2><ul>'
               '<li>العيادة في ويست جيت بيزنس هب، الدور الثاني، عيادة 317، الحي الأول، 6 أكتوبر، وفيه مكان تركن فيه. قريبة من الشيخ زايد.</li>'
               '<li>بنبدأ بكشف سريع على الأسنان واللثة، وبنقولك قبل الجلسة لو محتاج تنظيف جير الأول.</li>'
               '<li>مفتوحين يوميًا من 2 الظهر لـ 10 بالليل. ابعتلنا على واتساب على 010 33522085 وهنقولك أقرب ميعاد.</li>'
               '<li>اقرا تقييمات المرضى على <a href="' + MAPS + '" target="_blank" rel="noopener" ' + GOLD + '>جوجل ماب</a>، '
               'وشوف <a href="dentist-sheikh-zayed.html" ' + GOLD + '>إزاي توصل من الشيخ زايد</a>.</li></ul>'),
        repl=[("وضع مادة التبييض الطبية على مراحل تحت متابعة الدكتور.", "وضع مادة التبييض الطبية على مراحل وتنشيطها بالليزر تحت متابعة الدكتور."),
              ("<strong>تبييض في العيادة:</strong>", "<strong>تبييض في العيادة بالليزر:</strong>"),
              ("السعر بيتحدد بعد الكشف، لأنه", "تبييض الأسنان في العيادة بيبدأ من 3,000 جنيه. السعر النهائي بيتحدد بعد الكشف، لأنه")],
        alt_name="تبييض الأسنان بالليزر",
        svc_name="تبييض الأسنان",
        svc_desc="تبييض الأسنان في العيادة تحت إشراف الدكتور مع حماية اللثة، لمرضى 6 أكتوبر والشيخ زايد.",
        img_alt="قبل وبعد تبييض الأسنان في عيادة إنهانسد",
        lang="ar",
    ),
    "en/teeth-whitening.html": dict(
        title="Teeth Whitening in 6th of October &amp; Sheikh Zayed | Enhanced",
        desc="In-clinic laser teeth whitening from EGP 3,000, supervised by the dentist. Westgate Business Hub, 6th of October, near Sheikh Zayed. See a real before and after.",
        before="<h2>In-clinic or at-home whitening?</h2>",
        figure=('<figure style="margin:8px 0 36px;max-width:440px">'
                '<picture><source type="image/webp" srcset="../assets/img/case-2.webp">'
                '<img src="../assets/img/case-2.jpg" alt="Before and after professional teeth whitening at Enhanced Dental Clinic, 6th of October" '
                'loading="lazy" decoding="async" width="1080" height="1349" style="width:100%;height:auto;border-radius:14px"></picture>'
                '<figcaption class="note" style="margin-top:10px">A real whitening case from our clinic, shown with the patient&#x27;s consent. '
                '<a href="gallery.html" ' + GOLD + '>See more cases</a>.</figcaption></figure>'),
        faq="<h2>Questions patients ask</h2>",
        local=('<h2>Visiting the clinic</h2><ul>'
               '<li>We are at Westgate Business Hub, 2nd floor, Clinic 317, 1st District, 6th of October, with parking on site and close to Sheikh Zayed.</li>'
               '<li>We start with a quick check of your teeth and gums, and tell you before the session if you need scaling first.</li>'
               '<li>Open daily from 2 PM to 10 PM. Message us on WhatsApp at +20 10 33522085 for the next available slot.</li>'
               '<li>Read patient reviews on <a href="' + MAPS + '" target="_blank" rel="noopener" ' + GOLD + '>Google Maps</a>, '
               'or see <a href="dentist-sheikh-zayed.html" ' + GOLD + '>how to reach us from Sheikh Zayed</a>.</li></ul>'),
        repl=[("The professional whitening gel is applied and refreshed in cycles while the dentist monitors.", "The professional whitening gel is applied in cycles and activated with a laser while the dentist monitors."),
              ("<strong>In-clinic whitening:</strong>", "<strong>In-clinic laser whitening:</strong>"),
              ("The price is confirmed after a quick check, because", "In-clinic whitening starts from EGP 3,000. The final price is confirmed after a quick check, because")],
        alt_name="Laser teeth whitening",
        svc_name="Teeth Whitening",
        svc_desc="In-clinic teeth whitening supervised by the dentist with gum protection, for patients in 6th of October and Sheikh Zayed.",
        img_alt="Before and after teeth whitening at Enhanced Dental Clinic",
        lang="en",
    ),
}

for page, c in PAGES.items():
    p = os.path.join(root, page)
    if not os.path.exists(p):
        continue
    h = rd(page)
    if MARK in h:
        continue
    url = BASE + page
    h = re.sub(r"<title>.*?</title>", "<title>%s</title>" % c["title"], h, count=1, flags=re.S)
    h = set_meta(h, "name", "description", c["desc"])
    h = set_meta(h, "property", "og:title", c["title"])
    h = set_meta(h, "property", "og:description", c["desc"])
    # keep MedicalWebPage name in step with the title
    h = re.sub(r'("@type": "MedicalWebPage", "url": "[^"]*", "name": ")[^"]*(")',
               lambda m: m.group(1) + c["title"].replace("&amp;", "&") + m.group(2), h, count=1)
    for a, b in c["repl"]:
        h = h.replace(a, b)
    if c["before"] in h:
        h = h.replace(c["before"], c["figure"] + c["before"], 1)
    if c["faq"] in h:
        h = h.replace(c["faq"], c["local"] + c["faq"], 1)
    svc = {
        "@context": "https://schema.org",
        "@type": "Service",
        "@id": url + "#service",
        "name": c["svc_name"],
        "alternateName": c["alt_name"],
        "serviceType": "Teeth Whitening",
        "description": c["svc_desc"],
        "url": url,
        "inLanguage": c["lang"],
        "provider": {"@id": BASE + "#clinic"},
        "offers": {"@type": "Offer", "priceCurrency": "EGP",
                   "priceSpecification": {"@type": "PriceSpecification", "minPrice": 3000, "priceCurrency": "EGP"}},
        "areaServed": [
            {"@type": "City", "name": "6th of October City"},
            {"@type": "City", "name": "Sheikh Zayed City"},
        ],
        "image": {"@type": "ImageObject", "url": BASE + "assets/img/case-2.jpg",
                  "width": 1080, "height": 1349, "caption": c["img_alt"]},
    }
    tag = '<script type="application/ld+json">' + json.dumps(svc, ensure_ascii=False) + "</script>"
    h = h.replace("</head>", MARK + tag + "</head>", 1)
    wr(page, h)
    print("whitening seo:", page)

# Home page: Hollywood smile preview should show smile design, not whitening
for page, alt in (("index.html", "ابتسامة هوليود (تصميم الابتسامة)"),
                  ("en/index.html", "Hollywood Smile (Smile Design)")):
    if not os.path.exists(os.path.join(root, page)):
        continue
    h = rd(page)
    pref = "" if page == "index.html" else "../"
    pat = re.compile(r'(<span class="peek" aria-hidden="true"><picture><source type="image/webp" srcset=")([^"]*)case-2\.webp("><img src=")([^"]*)case-2\.jpg(" alt="' + re.escape(alt) + r'")')
    h2 = pat.sub(lambda m: m.group(1) + m.group(2) + "case-4.webp" + m.group(3) + m.group(4) + "case-4.jpg" + m.group(5), h)
    if h2 != h:
        wr(page, h2)
        print("hollywood peek fixed:", page)

# Descriptive alt for the whitening case photo (Arabic pages)
OLD_ALT = 'alt="قبل وبعد: تبييض الأسنان"'
NEW_ALT = 'alt="قبل وبعد: تبييض الأسنان في عيادة إنهانسد، 6 أكتوبر"'
for page in ("index.html", "gallery.html"):
    p = os.path.join(root, page)
    if os.path.exists(p):
        h = rd(page)
        if OLD_ALT in h:
            wr(page, h.replace(OLD_ALT, NEW_ALT))

# Image sitemap entries
sm = "sitemap.xml"
if os.path.exists(os.path.join(root, sm)):
    s = rd(sm)
    NS = 'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1"'
    if NS not in s:
        s = s.replace("<urlset ", "<urlset " + NS + " ", 1)
    IMG = "<image:image><image:loc>" + BASE + "assets/img/case-2.jpg</image:loc></image:image>"
    for page in ("teeth-whitening.html", "en/teeth-whitening.html", "gallery.html", "en/gallery.html"):
        loc = "<loc>" + BASE + page + "</loc>"
        m = re.search(re.escape(loc) + r".*?</url>", s, re.S)
        if m and IMG not in m.group(0):
            block = m.group(0)
            s = s.replace(block, block[:-len("</url>")] + IMG + "</url>", 1)
    s = re.sub(r"(<loc>" + re.escape(BASE) + r"(?:en/)?teeth-whitening\.html</loc><lastmod>)[^<]*", r"\g<1>2026-12-02", s)
    wr(sm, s)

# Shorter titles + check-up price first (11 Dec 2026). Idempotent.
# 1. 14 page titles over 60 characters shortened (<title>, og:title,
#    twitter:title and any JSON-LD "name" that repeated the old title).
# 2. Price list starts with the check-up including X-ray (EGP 500, per
#    Dr. Ahmed), then scaling, then whitening, then the rest as before.
#    The same check-up price replaces "300–500" wherever the site quoted it,
#    and is added to the home-page price FAQ, price-page descriptions and
#    llms.txt.
import html, pathlib, re, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")

TITLES = {
    "index.html": ("دكتور أسنان في 6 أكتوبر | عيادة إنهانسد لطب الأسنان – ويست جيت",
                   "دكتور أسنان في 6 أكتوبر | عيادة إنهانسد لطب الأسنان"),
    "doctors.html": ("أطباء الأسنان في عيادة إنهانسد – 6 أكتوبر | أخصائيون في كل تخصص",
                     "أطباء عيادة إنهانسد لطب الأسنان – 6 أكتوبر"),
    "do-dental-implants-hurt.html": ("هل زراعة الأسنان مؤلمة؟ ما الذي تشعر به قبل الإجراء وأثناءه وبعده",
                                     "هل زراعة الأسنان مؤلمة؟ قبل الإجراء وأثناءه وبعده"),
    "does-scaling-damage-enamel.html": ("هل يضر تنظيف الجير بالمينا؟ الحقيقة ببساطة | إنهانسد لطب الأسنان",
                                        "هل يضر تنظيف الجير بالمينا؟ الحقيقة ببساطة | إنهانسد"),
    "hollywood-smile.html": ("ابتسامة هوليود في 6 أكتوبر | تصميم الابتسامة بالفينير – إنهانسد",
                             "ابتسامة هوليود في 6 أكتوبر | فينير – إنهانسد"),
    "root-canal-treatment.html": ("حشو العصب وعلاج الجذور في 6 أكتوبر | أخصائي علاج جذور – إنهانسد",
                                  "حشو العصب في 6 أكتوبر | أخصائي علاج جذور – إنهانسد"),
    "veneers-vs-lumineers.html": ("فينير أم لومينير؟ ما الفرق وأيهما يناسبك | إنهانسد لطب الأسنان",
                                  "فينير أم لومينير؟ الفرق وأيهما يناسبك | إنهانسد"),
    "en/about.html": ("About the Clinic | Enhanced Dental Clinic, Westgate Business Hub",
                      "About Enhanced Dental Clinic | Westgate, 6th of October"),
    "en/contact.html": ("Contact & Directions | Enhanced Dental Clinic, 6th of October",
                        "Contact & Directions | Enhanced Dental, 6th of October"),
    "en/extractions-wisdom-teeth.html": ("Wisdom Tooth Removal in 6th of October | Oral Surgeon – Enhanced",
                                         "Wisdom Tooth Removal in 6th of October | Enhanced"),
    "en/gallery.html": ("Before & After Smiles | Enhanced Dental Clinic, 6th of October",
                        "Before & After Smiles | Enhanced Dental, 6th of October"),
    "en/kids-dentistry.html": ("Children's Dentist in 6th of October | Gentle Visits – Enhanced",
                               "Children's Dentist in 6th of October | Enhanced"),
    "en/orthodontics.html": ("Orthodontist in 6th of October | Braces – Enhanced Dental Clinic",
                             "Orthodontist & Braces in 6th of October | Enhanced"),
    "en/root-canal-treatment.html": ("Root Canal Treatment in 6th of October | Endodontist – Enhanced",
                                     "Root Canal Treatment in 6th of October | Enhanced"),
}

LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)


def retitle(s, old, new):
    for o, n in ((html.escape(old), html.escape(new)), (html.escape(old, quote=False), html.escape(new, quote=False))):
        s = s.replace("<title>%s</title>" % o, "<title>%s</title>" % n)
        s = re.sub(r'((?:property|name)="(?:og:title|twitter:title)" content=")%s"' % re.escape(o),
                   lambda m: m.group(1) + n + '"', s)
    s = LD.sub(lambda m: m.group(1) + m.group(2).replace('"name": "%s"' % old, '"name": "%s"' % new) + m.group(3), s)
    return s


ROW = ('<tr><td style="padding:10px 12px;border-bottom:1px solid var(--line)">%s</td>'
       '<td style="padding:10px 12px;border-bottom:1px solid var(--line)">%s</td>'
       '<td style="padding:10px 12px;border-bottom:1px solid var(--line)">%s</td></tr>')
ROW_RE = r'<tr><td style="padding:10px 12px;border-bottom:1px solid var\(--line\)"><a href="%s"[^<]*</a>.*?</tr>'


def reorder_table(s, checkup_row, whitening_href, scaling_href, marker):
    if marker in s:
        return s
    w = re.search(ROW_RE % re.escape(whitening_href), s, re.S)
    c = re.search(ROW_RE % re.escape(scaling_href), s, re.S)
    if not (w and c and w.end() == c.start()):
        return s
    return s[:w.start()] + checkup_row + c.group(0) + w.group(0) + s[c.end():]


# (file, [(old, new), ...]) plain text swaps, applied once
SWAPS = {
    "dental-prices.html": [
        ("سعر الكشف داخل في الأسعار دي؟", "الكشف بكام؟"),
        ("اسألنا على واتساب وإنت بتحجز وهنقولك سعر الكشف من الأول، وسعر العلاج بتاخده مكتوب بعد الكشف.",
         "الكشف مع الأشعة بـ 500 جنيه، وسعر العلاج بتاخده مكتوب بعد الكشف."),
        ("آخر تحديث للأسعار: 2 ديسمبر 2026", "آخر تحديث للأسعار: 11 ديسمبر 2026"),
        ('"dateModified": "2026-12-02"', '"dateModified": "2026-12-11"'),
        ("أسعار عيادة إنهانسد لطب الأسنان في 6 أكتوبر: تنظيف جير 700–1,000،",
         "أسعار عيادة إنهانسد لطب الأسنان في 6 أكتوبر: كشف بالأشعة 500، وتنظيف جير 700–1,000،"),
    ],
    "en/dental-prices.html": [
        ("Is the examination price included?", "How much is the check-up?"),
        ("Ask us on WhatsApp when you book; we tell you the examination fee upfront, and the treatment price is given in writing after the examination.",
         "The check-up, including the X-ray, is EGP 500. The treatment price is given in writing after the examination."),
        ("Prices updated: 2 December 2026", "Prices updated: 11 December 2026"),
        ('"dateModified": "2026-12-02"', '"dateModified": "2026-12-11"'),
        ("Dental prices in 6th of October: scaling 700–1,000,",
         "Dental prices in 6th of October: check-up with X-ray 500, scaling 700–1,000,"),
    ],
    "index.html": [
        ("تنظيف الجير من 700 لـ 1,000، والحشو من 1,500",
         "الكشف مع الأشعة بـ 500 جنيه، وتنظيف الجير من 700 لـ 1,000، والتبييض من 3,000، والحشو من 1,500"),
    ],
    "en/index.html": [
        ("Scaling EGP 700–1,000, fillings from EGP 1,500",
         "Check-up with X-ray EGP 500, scaling EGP 700–1,000, whitening from EGP 3,000, fillings from EGP 1,500"),
    ],
    "how-to-choose-a-dentist-6th-of-october.html": [
        ("في عيادة إنهانسد الكشف من 300 لـ 500 جنيه،", "في عيادة إنهانسد الكشف مع الأشعة بـ 500 جنيه،"),
    ],
    "en/how-to-choose-a-dentist-6th-of-october.html": [
        ("At Enhanced Dental Clinic a consultation costs EGP 300–500.",
         "At Enhanced Dental Clinic a check-up, including the X-ray, costs EGP 500."),
    ],
    "en/english-speaking-dentist-6th-of-october.html": [
        ("Consultation 300–500; in-clinic whitening from 3,000; scaling 700–1,000;",
         "Check-up with X-ray 500; scaling 700–1,000; in-clinic whitening from 3,000;"),
    ],
}

changed = []
for rel in sorted(set(TITLES) | set(SWAPS) | {"dental-prices.html", "en/dental-prices.html"}):
    f = root / rel
    if not f.exists():
        continue
    s = f.read_text(encoding="utf-8")
    new = s
    if rel in TITLES:
        new = retitle(new, *TITLES[rel])
    for old, rep in SWAPS.get(rel, []):
        if rep not in new:
            new = new.replace(old, rep)
    if rel == "dental-prices.html":
        new = reorder_table(new, ROW % ('<a href="general-dentistry.html" style="color:var(--gold)">كشف مع أشعة</a>',
                                        "500 جنيه", "شامل الأشعة"),
                            "teeth-whitening.html", "scaling-and-polishing.html", ">كشف مع أشعة</a>")
    if rel == "en/dental-prices.html":
        new = reorder_table(new, ROW % ('<a href="general-dentistry.html" style="color:var(--gold)">Check-up with X-ray</a>',
                                        "EGP 500", "Includes the X-ray"),
                            "teeth-whitening.html", "scaling-and-polishing.html", ">Check-up with X-ray</a>")
    if new != s:
        f.write_text(new, encoding="utf-8")
        changed.append(rel)

llms = root / "llms.txt"
if llms.exists():
    t = llms.read_text(encoding="utf-8")
    old = "- Teeth whitening (in-clinic): from 3,000\n- Scaling and polishing: 700–1,000\n"
    if "- Check-up with X-ray: 500\n" not in t and old in t:
        t = t.replace(old, "- Check-up with X-ray: 500\n- Scaling and polishing: 700–1,000\n"
                           "- Teeth whitening (in-clinic): from 3,000\n")
        llms.write_text(t, encoding="utf-8")
        changed.append("llms.txt")

print("titles-checkup-price:", len(changed), "files", changed)

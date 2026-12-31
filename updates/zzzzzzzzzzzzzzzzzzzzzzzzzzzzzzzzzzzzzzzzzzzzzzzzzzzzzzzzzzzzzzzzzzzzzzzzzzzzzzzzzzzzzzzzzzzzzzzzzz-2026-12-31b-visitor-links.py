"""31 Dec 2026: visitor and whitening guide pages had two to five pages linking to them. Adds each to the reading list of
the pages where a reader would want it. Idempotent: a page that already links to the target in its text is left alone."""
import sys, re, pathlib

root = pathlib.Path(sys.argv[1])
PLAN = {  # target: (words, pages that link to it), Arabic and English lists differ because the page sets differ
    "": {
        "dental-treatment-egypt-uk-patients.html": ("علاج الأسنان في مصر للمقيمين في بريطانيا",
            "dental-care-for-visitors-to-egypt dental-implants-egypt-international-patients english-speaking-dentist-6th-of-october dental-implant-cost veneers-cost full-mouth-dental-implants"),
        "dental-treatment-egypt-gulf-faq.html": ("أسئلة المرضى القادمين من الخليج",
            "dental-care-for-visitors-to-egypt dental-implants-egypt-international-patients full-mouth-dental-implants hollywood-smile"),
        "dental-treatment-egypt-saudi-arabia.html": ("علاج الأسنان في مصر للمقيمين في السعودية", "dental-care-for-visitors-to-egypt dental-implants-egypt-international-patients dental-implant-cost"),
        "dental-treatment-egypt-uae.html": ("علاج الأسنان في مصر للمقيمين في الإمارات", "dental-care-for-visitors-to-egypt dental-implants-egypt-international-patients veneers-cost"),
        "dental-treatment-egypt-kuwait.html": ("علاج الأسنان في مصر للمقيمين في الكويت", "dental-care-for-visitors-to-egypt dental-implants-egypt-international-patients"),
        "dental-treatment-egypt-qatar.html": ("علاج الأسنان في مصر للمقيمين في قطر", "dental-care-for-visitors-to-egypt dental-implants-egypt-international-patients"),
        "dental-treatment-egypt-bahrain.html": ("علاج الأسنان في مصر للمقيمين في البحرين", "dental-care-for-visitors-to-egypt dental-implants-egypt-international-patients"),
        "dental-treatment-egypt-oman.html": ("علاج الأسنان في مصر للمقيمين في عُمان", "dental-care-for-visitors-to-egypt dental-implants-egypt-international-patients"),
        "english-speaking-dentist-6th-of-october.html": ("دكتور أسنان بيتكلم إنجليزي في 6 أكتوبر", "how-to-choose-a-dentist-6th-of-october dentist-near-mall-of-arabia-6th-of-october dental-treatment-egypt-uk-patients dentist-sheikh-zayed"),
        "compare-whitening-offers.html": ("إزاي تقارن عروض تبييض الأسنان؟", "teeth-whitening whitening-cost teeth-whitening-what-to-expect whitening-before-wedding scaling-or-whitening"),
        "whitening-before-wedding.html": ("تبييض الأسنان قبل الفرح", "teeth-whitening hollywood-smile veneers cosmetic-dentistry teeth-whitening-what-to-expect"),
        "fixed-vs-removable-hollywood-smile.html": ("ابتسامة هوليود الثابتة أم المتحركة؟", "hollywood-smile veneers veneers-cost cosmetic-dentistry veneers-vs-lumineers"),
    },
    "en": {
        "dental-treatment-egypt-uk-patients.html": ("Dental treatment in Egypt for UK patients",
            "dental-care-for-visitors-to-egypt dental-implants-egypt-international-patients english-speaking-dentist-6th-of-october dental-implant-cost veneers-cost full-mouth-dental-implants"),
        "safe-teeth-whitening-abroad.html": ("Is it safe to whiten your teeth abroad?", "teeth-whitening whitening-cost dental-care-for-visitors-to-egypt teeth-whitening-egypt-visitors teeth-whitening-what-to-expect"),
        "when-to-whiten-teeth-on-a-trip.html": ("Teeth whitening on a trip: which day to choose", "teeth-whitening dental-care-for-visitors-to-egypt teeth-whitening-egypt-visitors sensitivity-after-teeth-whitening"),
        "whitening-or-veneers.html": ("Teeth whitening or veneers: how to choose", "teeth-whitening veneers cosmetic-dentistry hollywood-smile veneers-cost whitening-cost"),
        "fixed-vs-removable-hollywood-smile.html": ("Fixed or removable Hollywood smile?", "hollywood-smile veneers veneers-cost cosmetic-dentistry veneers-vs-lumineers"),
    },
}
HEAD = re.compile(r'<h2[^>]*>(?:اقرأ أيضًا|Read next|Related)[^<]*</h2>\s*(?:<p[^>]*>.*?</p>)?\s*<ul[^>]*>')
added = 0
for folder, targets in PLAN.items():
    for target, (words, sources) in targets.items():
        if not (root / folder / target).exists(): raise SystemExit(f"visitor links: {folder}/{target} is missing")
        for name in sources.split():
            p = root / folder / f"{name}.html"
            if not p.exists(): raise SystemExit(f"visitor links: {p} is missing")
            s = p.read_text(encoding="utf-8")
            body = s.split("<footer", 1)[0]
            if f'href="{target}"' in body: continue
            m = HEAD.search(body)
            if not m: raise SystemExit(f"visitor links: {folder}/{name}.html has no reading list")
            end = s.index("</ul>", m.end())
            p.write_text(s[:end] + f'<li><a href="{target}">{words}</a></li>' + s[end:], encoding="utf-8"); added += 1
print(f"visitor links: {added} added")

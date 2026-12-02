#!/usr/bin/env python3
"""Service pages (AR+EN): 'Visiting the clinic' section (same as 02k, the
specialist line is taken from each page's own 'who treats you' line) and a
Read-next list linking each service to its related pages/guides.
No location wording in visible headings. Idempotent."""
import html, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"
MAPS = "https://maps.google.com/?cid=12606563790575655761"
G = ' style="color:var(--gold)"'
VISIT = {
 "ar": ("<h2>زيارتك للعيادة</h2><ul>"
   "<li>العيادة في ويست جيت بيزنس هب، الدور الثاني، عيادة 317، الحي الأول، 6 أكتوبر، وفيه مكان تركن فيه. قريبة من الشيخ زايد.</li>"
   "<li>{who}</li>"
   "<li>كشف الأول، وبعدها خطة مكتوبة فيها الخطوات والمدة والتكلفة قبل ما تقرر.</li>"
   "<li>مفتوحين يوميًا من 2 الظهر لـ 10 بالليل، وفيه <a href=\"emergency-dental-care.html\"" + G + ">خط طوارئ 24 ساعة</a>.</li>"
   "<li>اقرا تقييمات المرضى على <a href=\"" + MAPS + "\" target=\"_blank\" rel=\"noopener\"" + G + ">جوجل ماب</a>، وشوف <a href=\"dentist-sheikh-zayed.html\"" + G + ">إزاي توصل من الشيخ زايد</a>.</li></ul>"),
 "en": ("<h2>Visiting the clinic</h2><ul>"
   "<li>We are at Westgate Business Hub, 2nd floor, Clinic 317, 1st District, 6th of October, with parking on site and close to Sheikh Zayed.</li>"
   "<li>{who}</li>"
   "<li>Examination first, then a written plan with the steps, timeline and cost before you decide.</li>"
   "<li>Open daily from 2 PM to 10 PM, with a <a href=\"emergency-dental-care.html\"" + G + ">24/7 emergency line</a>.</li>"
   "<li>Read patient reviews on <a href=\"" + MAPS + "\" target=\"_blank\" rel=\"noopener\"" + G + ">Google Maps</a>, or see <a href=\"dentist-sheikh-zayed.html\"" + G + ">how to reach us from Sheikh Zayed</a>.</li></ul>"),
}
FAQ = {"ar": "<h2>أسئلة بتتسأل كتير</h2>", "en": "<h2>Questions patients ask</h2>"}
RN = {"ar": "اقرأ كمان", "en": "Read next"}
PAGES = {
 "teeth-whitening.html": ["teeth-whitening-what-to-expect.html", "sensitivity-after-teeth-whitening.html", "scaling-and-polishing.html", "veneers.html", "cosmetic-dentistry.html"],
 "scaling-and-polishing.html": ["gum-treatment.html", "teeth-whitening.html"],
 "cosmetic-dentistry.html": ["veneers.html", "hollywood-smile.html", "teeth-whitening.html", "cosmetic-fillings.html", "veneers-cost.html"],
 "orthodontics.html": ["clear-aligners.html", "clear-aligners-vs-braces.html"],
 "dental-crowns.html": ["replace-old-crown.html", "veneers-vs-crowns.html", "root-canal-treatment.html", "dental-implants.html"],
 "cosmetic-fillings.html": ["signs-you-need-a-filling.html", "tooth-sensitivity.html", "broken-tooth.html", "root-canal-treatment.html"],
 "kids-dentistry.html": ["toothache-at-night.html", "is-it-a-dental-emergency.html", "orthodontics.html"],
 "clear-aligners.html": ["orthodontics.html"],
 "hollywood-smile.html": ["veneers.html", "veneers-cost.html", "teeth-whitening.html"],
 "extractions-wisdom-teeth.html": ["after-wisdom-tooth-removal.html", "dental-implants.html"],
 "gum-treatment.html": ["scaling-and-polishing.html", "bleeding-gums.html"],
}
MARK = "<!--local-section-->"
SKIP_VISIT = {"teeth-whitening.html"}  # 02l-whitening-seo adds its own visit block

def short_title(path):
    s = open(path, encoding="utf-8").read()
    t = html.unescape(re.search(r"<title>(.*?)</title>", s, re.S).group(1))
    return html.escape(re.split(r"\s[|–]\s", t)[0].strip(), quote=False)

for base, links in PAGES.items():
    for lang, page in (("ar", base), ("en", "en/" + base)):
        p = os.path.join(root, page)
        if not os.path.exists(p):
            continue
        d = os.path.dirname(p)
        s = open(p, encoding="utf-8").read()
        if base not in SKIP_VISIT and MARK not in s and FAQ[lang] in s:
            m = re.search(r'>((?:مين بيعالجك|Who treats you):\s*)([^<]+)</a>', s)
            if m:
                who = ("الدكتور المعالج: " if lang == "ar" else "Your dentist: ") + m.group(2).strip()
                s = s.replace(FAQ[lang], MARK + VISIT[lang].format(who=who) + FAQ[lang], 1)
        items = ""
        rn = re.search(r'(<h2>%s</h2><ul>)(.*?)(</ul>)' % RN[lang], s, re.S)
        have = rn.group(2) if rn else ""
        for href in links:
            tp = os.path.join(d, href)
            if os.path.exists(tp) and 'href="%s"' % href not in have + items:
                items += '<li><a href="%s">%s</a></li>' % (href, short_title(tp))
        if items:
            if rn:
                s = s[:rn.start()] + rn.group(1) + have + items + rn.group(3) + s[rn.end():]
            else:
                anchor = '<p class="muted" style="margin-top:28px"><time'
                if anchor in s:
                    s = s.replace(anchor, "<h2>%s</h2><ul>%s</ul>" % (RN[lang], items) + anchor, 1)
        open(p, "w", encoding="utf-8").write(s)

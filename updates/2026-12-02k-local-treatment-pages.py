#!/usr/bin/env python3
"""Local relevance for the 3 money pages (implants, veneers, root canal), AR+EN:
a short 'visiting the clinic' section (no location wording in visible headings)
built from facts already on the site, and links to every supporting guide.
Idempotent."""
import os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"
MAPS = "https://maps.google.com/?cid=12606563790575655761"

AR_LOCAL = ('<h2>{h}</h2><ul>'
 '<li>العيادة في ويست جيت بيزنس هب، الدور الثاني، عيادة 317، الحي الأول، 6 أكتوبر، وفيه مكان تركن فيه. قريبة من الشيخ زايد.</li>'
 '<li>{who}</li>'
 '<li>كشف وأشعة الأول، وبعدها خطة مكتوبة فيها الخطوات والمدة والتكلفة قبل ما تقرر.</li>'
 '<li>مفتوحين يوميًا من 2 الظهر لـ 10 بالليل، وفيه <a href="emergency-dental-care.html" style="color:var(--gold)">خط طوارئ 24 ساعة</a>.</li>'
 '<li>اقرا تقييمات المرضى على <a href="' + MAPS + '" target="_blank" rel="noopener" style="color:var(--gold)">جوجل ماب</a>، وشوف <a href="dentist-sheikh-zayed.html" style="color:var(--gold)">إزاي توصل من الشيخ زايد</a>.</li>'
 '</ul>')
EN_LOCAL = ('<h2>{h}</h2><ul>'
 '<li>We are at Westgate Business Hub, 2nd floor, Clinic 317, 1st District, 6th of October, with parking on site and close to Sheikh Zayed.</li>'
 '<li>{who}</li>'
 '<li>Examination and X-rays first, then a written plan with the steps, timeline and cost before you decide.</li>'
 '<li>Open daily from 2 PM to 10 PM, with a <a href="emergency-dental-care.html" style="color:var(--gold)">24/7 emergency line</a>.</li>'
 '<li>Read patient reviews on <a href="' + MAPS + '" target="_blank" rel="noopener" style="color:var(--gold)">Google Maps</a>, or see <a href="dentist-sheikh-zayed.html" style="color:var(--gold)">how to reach us from Sheikh Zayed</a>.</li>'
 '</ul>')

PAGES = {
 "dental-implants.html": dict(
   tpl=AR_LOCAL, faq="<h2>أسئلة بتتسأل كتير</h2>",
   h="زيارتك للعيادة",
   who="الزراعة بيعملها د. محمود عاطف، جراح فم وأخصائي زراعة الأسنان. الأسعار المنشورة لكل نوع زرعة موجودة في <a href=\"dental-implant-cost.html\" style=\"color:var(--gold)\">صفحة سعر الزراعة</a>.",
   links=[]),
 "veneers.html": dict(
   tpl=AR_LOCAL, faq="<h2>أسئلة بتتسأل كتير</h2>",
   h="زيارتك للعيادة",
   who="الفينير بتعمله د. شذى جمال، أخصائية التركيبات وتجميل الأسنان، وبتختار معاك الشكل واللون قبل البدء. شوف <a href=\"veneers-cost.html\" style=\"color:var(--gold)\">سعر الفينير</a>.",
   links=[("veneers-cost.html", "سعر الفينير في 6 أكتوبر"), ("hollywood-smile.html", "ابتسامة هوليود"), ("fixed-vs-removable-hollywood-smile.html", "ابتسامة هوليود ثابتة ولا متحركة؟")]),
 "root-canal-treatment.html": dict(
   tpl=AR_LOCAL, faq="<h2>أسئلة بتتسأل كتير</h2>",
   h="زيارتك للعيادة",
   who="حشو العصب بيعمله د. مؤمن جبر، أخصائي علاج الجذور (دكتوراه)، والتشخيص بالأشعة قبل أي خطوة.",
   links=[("toothache-at-night.html", "ألم الأسنان بالليل: تعمل إيه؟"), ("broken-tooth.html", "سنة مكسورة: تعمل إيه؟"), ("dental-crowns.html", "الطرابيش (التيجان) بعد حشو العصب")]),
 "en/dental-implants.html": dict(
   tpl=EN_LOCAL, faq="<h2>Questions patients ask</h2>",
   h="Visiting the clinic",
   who="Implants are placed by Dr. Mahmoud Atef, oral surgeon &amp; implantologist. Published prices for each implant type are on our <a href=\"dental-implant-cost.html\" style=\"color:var(--gold)\">implant cost page</a>.",
   links=[]),
 "en/veneers.html": dict(
   tpl=EN_LOCAL, faq="<h2>Questions patients ask</h2>",
   h="Visiting the clinic",
   who="Veneers are done by Dr. Shada Gamal, prosthodontist &amp; aesthetic specialist, who chooses the shape and shade with you before starting. See <a href=\"veneers-cost.html\" style=\"color:var(--gold)\">veneers cost</a>.",
   links=[("veneers-cost.html", "Veneers cost in 6th of October"), ("hollywood-smile.html", "Hollywood smile"), ("fixed-vs-removable-hollywood-smile.html", "Fixed vs removable Hollywood smile")]),
 "en/root-canal-treatment.html": dict(
   tpl=EN_LOCAL, faq="<h2>Questions patients ask</h2>",
   h="Visiting the clinic",
   who="Root canals are done by Dr. Momen Gabr, endodontist (doctorate), with X-ray diagnosis before any step.",
   links=[("toothache-at-night.html", "Toothache at night: what to do"), ("broken-tooth.html", "Broken tooth: what to do"), ("dental-crowns.html", "Crowns after a root canal")]),
}

MARK = "<!--local-section-->"
for page, c in PAGES.items():
    p = os.path.join(root, page)
    if not os.path.exists(p):
        continue
    s = open(p, encoding="utf-8").read()
    if MARK not in s and c["faq"] in s:
        sec = MARK + c["tpl"].format(h=c["h"], who=c["who"])
        s = s.replace(c["faq"], sec + c["faq"], 1)
    m = re.search(r'(<h2>(?:Read next|اقرأ كمان)</h2><ul>)(.*?)(</ul>)', s, re.S)
    if m:
        items = m.group(2)
        for href, text in c["links"]:
            if os.path.exists(os.path.join(os.path.dirname(p), href)) and 'href="%s"' % href not in items:
                items += '<li><a href="%s">%s</a></li>' % (href, text)
        s = s[:m.start()] + m.group(1) + items + m.group(3) + s[m.end():]
    open(p, "w", encoding="utf-8").write(s)

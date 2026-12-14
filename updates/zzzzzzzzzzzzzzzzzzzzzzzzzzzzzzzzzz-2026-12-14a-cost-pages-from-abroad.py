"""Short 'coming from abroad' section on the implant and veneer cost pages (AR + EN),
built only from facts already on the site (same prices for visitors, payment, implant
healing 3-6 months, book early when a treatment needs more than one visit).
Also aligns 'Prices valid November 2026' with the December 2026 prices. Idempotent."""
import sys, os
root = sys.argv[1]
V = "dental-care-for-visitors-to-egypt.html"
MARK = 'id="from-abroad"'

SECTIONS = {
    "en/dental-implant-cost.html": ("<h2>Frequently asked questions</h2>",
        '<h2 id="from-abroad">Coming from abroad for an implant</h2>'
        '<p>Visitors to Egypt pay the same prices as Egyptian patients, shown above in Egyptian pounds. '
        'You can pay by card, or in cash in Egyptian pounds, US dollars or euros.</p>'
        '<p>An implant is done in two stages: the implant is placed first, and the final crown is fitted after '
        '3 to 6 months of healing. If you live abroad, plan for at least two trips. Send us a message on WhatsApp '
        'in English or Arabic before you book your travel, and the dentist will tell you what your case needs '
        'after the examination and X-ray.</p>'
        '<p><a href="%s">More for visitors to Egypt</a></p>' % V),
    "en/veneers-cost.html": ("<h2>Frequently asked questions</h2>",
        '<h2 id="from-abroad">Coming from abroad for veneers</h2>'
        '<p>Visitors to Egypt pay the same prices as Egyptian patients, shown above in Egyptian pounds. '
        'You can pay by card, or in cash in Egyptian pounds, US dollars or euros.</p>'
        '<p>Veneers take more than one visit, as the steps above show, so book your first visit early in your stay. '
        'You get a written plan and price after the examination, before anything starts.</p>'
        '<p><a href="%s">More for visitors to Egypt</a></p>' % V),
    "dental-implant-cost.html": ("<h2>أسئلة شائعة</h2>",
        '<h2 id="from-abroad">جاي من برّه مصر عشان تزرع؟</h2>'
        '<p>زوار مصر بيدفعوا نفس أسعار المرضى المصريين، والأسعار فوق بالجنيه المصري. '
        'تقدر تدفع بالكارت، أو كاش بالجنيه المصري أو الدولار الأمريكي أو اليورو.</p>'
        '<p>الزرعة بتتعمل على مرحلتين: بنركّب الزرعة الأول، والتاج النهائي بيتركّب بعد 3 لـ 6 شهور من الالتئام. '
        'لو عايش برّه مصر، خطّط لرحلتين على الأقل. ابعتلنا على واتساب بالعربي أو الإنجليزي قبل ما تحجز سفرك، '
        'والدكتور هيقولك حالتك محتاجة إيه بعد الكشف والأشعة.</p>'
        '<p><a href="%s">معلومات أكتر لزوار مصر</a></p>' % V),
    "veneers-cost.html": ("<h2>أسئلة شائعة</h2>",
        '<h2 id="from-abroad">جاي من برّه مصر عشان الفينير؟</h2>'
        '<p>زوار مصر بيدفعوا نفس أسعار المرضى المصريين، والأسعار فوق بالجنيه المصري. '
        'تقدر تدفع بالكارت، أو كاش بالجنيه المصري أو الدولار الأمريكي أو اليورو.</p>'
        '<p>الفينير بياخد أكتر من زيارة زي ما الخطوات فوق بتوضّح، فاحجز أول زيارة بدري في إجازتك. '
        'وبتاخد خطة وسعر مكتوبين بعد الكشف، قبل ما نبدأ أي حاجة.</p>'
        '<p><a href="%s">معلومات أكتر لزوار مصر</a></p>' % V),
}
DATES = [("Prices valid November 2026", "Prices valid December 2026"),
         ("الأسعار سارية في نوفمبر 2026", "الأسعار سارية في ديسمبر 2026"),
         ("الأسعار المذكورة سارية في نوفمبر 2026", "الأسعار المذكورة سارية في ديسمبر 2026")]

for rel, (anchor, html) in SECTIONS.items():
    p = os.path.join(root, rel)
    if not os.path.exists(p):
        print("skip missing", rel); continue
    s = open(p, encoding="utf-8").read()
    n = s
    if MARK not in n:
        i = n.find(anchor)
        if i == -1:
            print("WARN no anchor", rel)
        else:
            n = n[:i] + html + n[i:]
    for a, b in DATES:
        n = n.replace(a, b)
    if n != s:
        open(p, "w", encoding="utf-8").write(n)

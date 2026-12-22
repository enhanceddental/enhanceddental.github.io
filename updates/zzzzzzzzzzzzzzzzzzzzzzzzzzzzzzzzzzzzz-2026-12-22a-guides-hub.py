import sys, os
root = sys.argv[1]
UL = '<ul style="columns:2 260px;column-gap:40px;line-height:2.1;margin-top:18px">'
def li(h, t): return f'<li><a href="{h}" style="color:var(--gold)">{t}</a></li>'
AR = [
 ("dental-implant-care.html", "إزاي تحافظ على زراعة الأسنان؟"),
 ("do-dental-implants-hurt.html", "هل زراعة الأسنان بتوجع؟"),
 ("korean-vs-swiss-implants.html", "زرعة كورية ولا سويسرية؟"),
 ("tooth-nerve-inflammation.html", "التهاب عصب الضرس: الأعراض وإمتى تحتاج حشو عصب"),
 ("is-it-a-dental-emergency.html", "دي طوارئ أسنان ولا تستنى؟"),
 ("broken-tooth.html", "سنتي اتكسرت أو اتشطفت: أعمل إيه؟"),
 ("veneers-vs-crowns.html", "فينير ولا تلبيس؟"),
 ("veneers-vs-lumineers.html", "فينير ولا لومينير؟"),
 ("fixed-vs-removable-hollywood-smile.html", "ابتسامة هوليود الثابتة ولا المتحركة؟"),
 ("does-scaling-damage-enamel.html", "هل تنظيف الجير بيضر المينا؟"),
 ("dentist-near-al-hosary-6th-of-october.html", "إزاي توصل لنا من الحصري"),
 ("dentist-near-mall-of-arabia-6th-of-october.html", "إزاي توصل لنا من مول العرب"),
]
EN = [
 ("implant-vs-bridge-vs-denture.html", "Implant, bridge or denture?"),
 ("tooth-nerve-inflammation.html", "Tooth nerve inflammation: when you need a root canal"),
 ("toothache-at-night.html", "Toothache at night: what to do now"),
 ("is-it-a-dental-emergency.html", "Is it a dental emergency?"),
 ("broken-tooth.html", "Broken or chipped tooth: what to do"),
 ("veneers-vs-crowns.html", "Veneers vs crowns"),
 ("veneers-vs-lumineers.html", "Veneers vs Lumineers"),
 ("fixed-vs-removable-hollywood-smile.html", "Fixed or removable Hollywood smile?"),
 ("teeth-whitening-what-to-expect.html", "Professional whitening: what to expect"),
 ("sensitivity-after-teeth-whitening.html", "Sensitivity after whitening"),
 ("bleeding-gums.html", "Why do my gums bleed when I brush?"),
 ("dental-care-for-visitors-to-egypt.html", "Dental care for visitors to Egypt"),
]
MARK = "<!--guides-hub-->"
ANCH = '<section class="section cta">'
def sec(h2, items, d):
    items = [(h, t) for h, t in items if os.path.exists(os.path.join(root, d, h))]
    return MARK + f'<section class="section"><div class="wrap rv"><h2 class="display h2">{h2}</h2>{UL}' + "".join(li(h, t) for h, t in items) + '</ul></div></section>'
done = already = 0
for f, h2, items, d in [("treatments.html", "أسئلة المرضى قبل العلاج", AR, ""), ("en/treatments.html", "Questions patients ask before treatment", EN, "en")]:
    p = os.path.join(root, f)
    if not os.path.exists(p): continue
    s = open(p, encoding="utf-8").read()
    if MARK in s: already += 1; continue
    if s.count(ANCH) != 1: print("guides hub: anchor not found in", f); continue
    s = s.replace(ANCH, sec(h2, items, d) + ANCH)
    open(p, "w", encoding="utf-8").write(s); done += 1
print(f"guides hub: {done} added, {already} already")

#!/usr/bin/env python3
"""Implant search push (13 Dec 2026). Arabic implant searches in 6 October show Enhanced
outside the Maps top 9 and outside Google page 1, so the implant pages answer three more
questions people search for, in plain words and with no new claims:
  - fixed teeth on implants (تركيب أسنان ثابتة), a single molar implant (زراعة ضرس),
    and where the clinic is from Al Hosary and Sheikh Zayed (distances from the
    existing directions page).
Each answer is added to the visible FAQ and to the page's FAQPage JSON-LD, Arabic and
English. The implant cost pages also get "6 October" in their H1 (no price in the H1).
Idempotent."""
import json, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"

FAQS = {
    "dental-implants.html": [
        ("يعني إيه تركيب أسنان ثابتة على الزراعة؟",
         "التركيبة اللي بتتركب فوق الزرعة، تاج لسن واحدة أو كوبري لأكتر من سن، بتفضل ثابتة في بُقك ومبتتشالش زي الطقم المتحرك. عدد الزرعات ونوع التركيبة بيتحددوا بعد الكشف والأشعة."),
        ("ممكن أزرع ضرس واحد بس؟",
         "أيوه. زرعة واحدة وعليها تاج بتعوّض الضرس الناقص من غير ما نبرد الأسنان اللي جنبه، بشرط إن العظم يكون كفاية أو يتبني بالترقيع."),
        ("العيادة فين بالنسبة للحصري والشيخ زايد؟",
         "العيادة في ويست جيت بيزنس هب، الحي الأول، جنب محور 26 يوليو: حوالي 3 كم بالعربية من مسجد الحصري، وقريبة من الشيخ زايد."),
    ],
    "en/dental-implants.html": [
        ("What does fixed teeth on implants mean?",
         "The crown or bridge placed on top of the implant stays fixed in your mouth and is not taken out like a removable denture. The number of implants and the type of restoration are decided after the examination and X-ray."),
        ("Can I replace just one missing molar with an implant?",
         "Yes. A single implant with a crown replaces the missing molar without filing down the teeth next to it, as long as there is enough bone or the bone can be built up with a graft."),
        ("Where is the clinic from Al Hosary and Sheikh Zayed?",
         "The clinic is in Westgate Business Hub, 1st District, next to the 26th of July Corridor: about 3 km by car from Al Hosary Mosque, and close to Sheikh Zayed."),
    ],
}

H1 = {
    "dental-implant-cost.html": ("سعر زراعة الأسنان: 3 فئات بأسعار واضحة",
                                 "سعر زراعة الأسنان في 6 أكتوبر: 3 فئات بأسعار واضحة"),
    "en/dental-implant-cost.html": ("Dental Implant Cost: 3 Options, Clear Prices",
                                    "Dental Implant Cost in 6th of October: 3 Options, Clear Prices"),
}


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


for rel, items in FAQS.items():
    p = os.path.join(root, rel)
    if not os.path.exists(p):
        print("implant faqs: missing", rel); continue
    s = open(p, encoding="utf-8").read()
    changed = False
    # visible FAQ
    i = s.find('<div class="faq">')
    j = s.find("</div>", i) if i >= 0 else -1
    if j < 0:
        print("implant faqs: no faq block in", rel); continue
    add = "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a))
                  for q, a in items if "<summary>%s</summary>" % esc(q) not in s)
    if add:
        s = s[:j] + add + s[j:]
        changed = True
    # FAQPage JSON-LD
    def fix(m):
        global changed
        try:
            data = json.loads(m.group(1))
        except ValueError:
            return m.group(0)
        if data.get("@type") != "FAQPage":
            return m.group(0)
        have = {q.get("name") for q in data.get("mainEntity", [])}
        new = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
               for q, a in items if q not in have]
        if not new:
            return m.group(0)
        data["mainEntity"].extend(new)
        changed = True
        return '<script type="application/ld+json">%s</script>' % json.dumps(data, ensure_ascii=False)
    s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix, s, flags=re.S)
    if changed:
        open(p, "w", encoding="utf-8").write(s)
        print("implant faqs added to", rel)

for rel, (old, new) in H1.items():
    p = os.path.join(root, rel)
    if not os.path.exists(p):
        print("implant cost h1: missing", rel); continue
    s = open(p, encoding="utf-8").read()
    if re.search(r'<h1[^>]*>%s</h1>' % re.escape(new), s):
        continue
    s2 = re.sub(r'(<h1[^>]*>)%s(</h1>)' % re.escape(old), lambda m: m.group(1) + new + m.group(2), s, count=1)
    if s2 != s:
        open(p, "w", encoding="utf-8").write(s2)
        print("implant cost h1 updated in", rel)
    else:
        print("implant cost h1: old heading not found in", rel)

#!/usr/bin/env python3
"""Step-by-step directions as real page content (not an image) on the contact page, AR + EN
(owner, 5 Dec 2026). Same steps as the owner's directions card: Main Entrance 2, the elevator
behind it to the 2nd floor, then left, left, right, left, right to Clinic 317.
Adds a "How to find us" section above the map, makes the short "How to find us" line in the
info list precise and links it to the new section. Idempotent."""
import os, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"

CSS = """<style id="dir-css">
.dir-steps{list-style:none;margin:34px 0 0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:22px}
.dir-steps li{border:1px solid var(--line);border-radius:18px;padding:24px 22px;display:flex;flex-direction:column;gap:14px}
.dir-n{width:46px;height:46px;border-radius:50%;border:1.5px solid var(--gold);color:var(--gold);display:flex;align-items:center;justify-content:center;font-family:var(--f-body-lat);font-size:20px}
.dir-steps li:last-child .dir-n{background:var(--gold);color:var(--ink)}
.dir-steps h3{margin:0;font-size:1.15rem;line-height:1.35;color:var(--cream)}
.dir-steps p{margin:0;color:var(--muted);line-height:1.6}
.dir-route{direction:ltr;margin:22px 0 0;border:1px solid var(--line);border-radius:18px;padding:22px 18px;display:flex;align-items:center;justify-content:center;gap:clamp(4px,2vw,22px);flex-wrap:wrap}
.dir-turn{display:flex;flex-direction:column;align-items:center;gap:6px;min-width:64px}
.dir-turn svg{width:44px;height:44px;fill:none;stroke:var(--gold);stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.dir-turn b{font-weight:500;color:var(--cream)}
.dir-turn small{color:var(--faint);font-family:var(--f-body-lat)}
.dir-sep{color:var(--gold-deep);font-size:28px;line-height:1}
.dir-help{margin:22px 0 0}
@media (max-width:900px){.dir-steps{grid-template-columns:1fr 1fr}}
@media (max-width:560px){.dir-steps{grid-template-columns:1fr}.dir-sep{display:none}.dir-route{gap:4px;padding:18px 8px;flex-wrap:nowrap;justify-content:space-around}.dir-turn{min-width:0}.dir-turn svg{width:34px;height:34px}.dir-turn b{font-size:.92rem}}
</style>"""

LEFT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16 21V11a5 5 0 0 0-5-5H5"/><path d="M9 2 5 6l4 4"/></svg>'
RIGHT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 21V11a5 5 0 0 1 5-5h6"/><path d="M15 2l4 4-4 4"/></svg>'
ORDER = ["L", "L", "R", "L", "R"]

T = {
    "contact.html": dict(
        eyebrow="ويست جيت بيزنس هب · الدور التاني · عيادة 317",
        h2="طريقة الوصول للعيادة",
        steps=[("ادخل من المدخل الرئيسي رقم (2)", "في ويست جيت بيزنس هب، الحي الأول، 6 أكتوبر."),
               ("اطلع بالأسانسير", "اللي ورا المدخل، لحد الدور التاني."),
               ("امشي في الممر", "بالترتيب اللي تحت: شمال، شمال، يمين، شمال، يمين."),
               ("وصلت!", "عيادة 317 · إنهانسد لطب الأسنان.")],
        turn={"L": "شمال", "R": "يمين"}, route_label="الاتجاهات في الممر بالترتيب",
        help='تايه؟ كلمنا أو ابعت واتساب على <a href="tel:+201033522085"><span class="ltr">010 33522085</span></a> وهنوصفلك الطريق.',
        old_dd="تعال إلى ويست جيت بيزنس هب في الحي الأول، 6 أكتوبر. يوجد موقف سيارات في المبنى إن كنت قادمًا بسيارتك. اصعد إلى الدور الثاني، والعيادة رقم 317. وإن ضللت الطريق، راسلنا على واتساب وسنصف لك الطريق.",
        new_dd='ادخل ويست جيت بيزنس هب من المدخل الرئيسي رقم (2)، واطلع بالأسانسير اللي وراه للدور التاني، وبعدها امشي شمال، شمال، يمين، شمال، يمين لحد عيادة 317. فيه موقف عربيات في المبنى. <a href="#directions">طريقة الوصول خطوة بخطوة</a>'),
    "en/contact.html": dict(
        eyebrow="Westgate Business Hub · 2nd Floor · Clinic 317",
        h2="How to find us",
        steps=[("Enter through Main Entrance 2", "at Westgate Business Hub, 1st District, 6th of October."),
               ("Take the elevator", "right behind the entrance, up to the 2nd floor."),
               ("Follow the corridor", "in the order below: left, left, right, left, right."),
               ("You're here!", "Clinic 317 · Enhanced Dental Clinic.")],
        turn={"L": "Left", "R": "Right"}, route_label="Turns along the corridor, in order",
        help='Lost? Call or WhatsApp us on <a href="tel:+201033522085"><span class="ltr">010 33522085</span></a> and we will guide you.',
        old_dd="Come to Westgate Business Hub in the 1st District, 6th of October. There is parking at the building if you drive. Go up to the 2nd floor; we are Clinic 317. Lost? Message us on WhatsApp and we will guide you.",
        new_dd='Enter Westgate Business Hub through Main Entrance 2, take the elevator behind it to the 2nd floor, then walk left, left, right, left, right to Clinic 317. There is parking at the building. <a href="#directions">Step-by-step directions</a>'),
}

ANCHOR = '<section class="section map-embed" id="map">'

n = 0
for rel, d in T.items():
    p = os.path.join(root, rel)
    if not os.path.exists(p):
        continue
    s = t = open(p, encoding="utf-8").read()
    if 'id="directions"' not in t and ANCHOR in t:
        steps = "".join('<li><span class="dir-n">%d</span><div><h3>%s</h3><p>%s</p></div></li>' % (i + 1, h, x)
                        for i, (h, x) in enumerate(d["steps"]))
        turns = '<span class="dir-sep" aria-hidden="true">›</span>'.join(
            '<div class="dir-turn"><small>%d</small>%s<b>%s</b></div>' % (i + 1, LEFT if k == "L" else RIGHT, d["turn"][k])
            for i, k in enumerate(ORDER))
        sec = ('<section class="section" id="directions"><div class="wrap rv">'
               '<p class="eyebrow" style="margin:0 0 14px">%s</p><h2 class="display h2" style="margin:0">%s</h2>'
               '<ol class="dir-steps">%s</ol>'
               '<div class="dir-route" role="group" aria-label="%s">%s</div>'
               '<p class="muted dir-help">%s</p></div></section>') % (
            d["eyebrow"], d["h2"], steps, d["route_label"], turns, d["help"])
        t = t.replace(ANCHOR, sec + ANCHOR, 1)
    if 'id="dir-css"' not in t:
        t = t.replace("</head>", CSS + "</head>", 1)
    t = t.replace(d["old_dd"], d["new_dd"])
    if t != s:
        open(p, "w", encoding="utf-8").write(t); n += 1
print("directions section added in", n, "files")

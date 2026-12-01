# Cycle 5 (2 Dec 2026), approved by the clinic owner. Idempotent.
# 1. Remove the small gold "eyebrow" labels (and their gold rule) everywhere, as requested.
#    The homepage H1 used to start with "دكتور أسنان في 6 أكتوبر"; that keyword now opens the
#    hero intro sentence instead (title tag and meta description still carry it too).
# 2. Contact page (AR+EN): a "how to find us" block with arrival steps, parking and emergency line,
#    using only facts already published on the site.
# 3. Footer column titles: <h4> -> <p class="foot-h"> (fixes heading order after page H2s).
# 4. Privacy page: the English section title becomes an H2 so the page has one H1.
import pathlib, re, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")

EYEBROW = re.compile(r'<(span|p) class="eyebrow"[^>]*>[^<]*</\1>\s*')

LEADS = {
    "index.html": ('<p class="lead enter d3">عيادة هادية في ويست جيت بيزنس هب.',
                   '<p class="lead enter d3">عيادة أسنان هادية في 6 أكتوبر، في ويست جيت بيزنس هب.'),
    "en/index.html": ('<p class="lead enter d3">A calm, private clinic at Westgate Business Hub.',
                      '<p class="lead enter d3">A calm, private dental clinic in 6th of October, at Westgate Business Hub.'),
}

CONTACT = {
    "contact.html": ('<div><dt>تابعنا</dt>',
        '<div><dt>إزاي توصلنا</dt><dd>تعالى ويست جيت بيزنس هب في الحي الأول، 6 أكتوبر. فيه باركينج في المبنى لو جاي بعربيتك. اطلع الدور الثاني، والعيادة رقم 317. لو تايه، ابعتلنا على واتساب وهنوصفلك الطريق.</dd></div>\n'
        '<div><dt>طوارئ</dt><dd>خط طوارئ الأسنان 24 ساعة بالتليفون أو الواتساب. <a href="emergency-dental-care.html">اعرف أكتر عن طوارئ الأسنان</a></dd></div>\n'
        '<div><dt>تابعنا</dt>'),
    "en/contact.html": ('<div><dt>Follow</dt>',
        '<div><dt>How to find us</dt><dd>Come to Westgate Business Hub in the 1st District, 6th of October. There is parking at the building if you drive. Go up to the 2nd floor; we are Clinic 317. Lost? Message us on WhatsApp and we will guide you.</dd></div>\n'
        '<div><dt>Emergencies</dt><dd>24/7 dental emergency line by phone or WhatsApp. <a href="emergency-dental-care.html">More about emergency dental care</a></dd></div>\n'
        '<div><dt>Follow</dt>'),
}

FOOT_H4 = re.compile(r'(<div class="foot-grid">.*?</footer>)', re.S)
CSS_ADD = ('\n/* footer column titles (were h4) */\n'
           '.foot-grid .foot-h{margin:0 0 22px;font:400 11px/1 var(--f-body-lat);letter-spacing:.24em;text-transform:uppercase;color:var(--gold)}\n'
           'html[lang=ar] .foot-grid .foot-h{font:500 14px/1 var(--f-body-ar);letter-spacing:0}\n')

n = 0
for f in root.rglob("*.html"):
    rel = f.relative_to(root).as_posix()
    s = f.read_text(encoding="utf-8")
    t = EYEBROW.sub("", s)
    if rel in LEADS and LEADS[rel][1] not in t:
        t = t.replace(LEADS[rel][0], LEADS[rel][1], 1)
    if rel in CONTACT and "<dt>إزاي توصلنا</dt>" not in t and "<dt>How to find us</dt>" not in t:
        t = t.replace(CONTACT[rel][0], CONTACT[rel][1], 1)
    t = FOOT_H4.sub(lambda m: m.group(1).replace("<h4>", '<p class="foot-h">').replace("</h4>", "</p>"), t)
    if rel == "privacy.html" and "<h1>Privacy Policy</h1>" in t:
        t = t.replace("<h1>Privacy Policy</h1>", '<h2 class="en-title">Privacy Policy</h2>')
        t = t.replace("</style>", "  .policy h2.en-title{font-family:var(--f-display-lat);font-weight:600;font-size:clamp(2rem,4.2vw,3.1rem);color:var(--cream);margin:0 0 10px;line-height:1.25;padding-top:0;border-top:0}\n</style>", 1)
    if t != s:
        f.write_text(t, encoding="utf-8"); n += 1

css = root / "assets/css/site.css"
c = css.read_text(encoding="utf-8")
if ".foot-grid .foot-h" not in c:
    css.write_text(c + CSS_ADD, encoding="utf-8")
print(f"design/contact fixes: {n} pages updated")

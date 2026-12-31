"""Dr. Ahmed, briefs of 24 and 29 Dec 2026: track which treatments bring enquiries. Call and WhatsApp taps on a treatment page now carry
that treatment to Google Analytics (the page's own booking choice), and a sent booking form carries the treatment picked.
No name, phone or message text is sent, and nothing new goes to Meta. Idempotent; stops the build if the tracking script changes."""
import sys, re, pathlib

root = pathlib.Path(sys.argv[1])
OLD = ("gtag('event',ev,{link_url:h.split('?')[0]});", "gtag('event','generate_lead',{method:ev.slice(6)});")
tagged = 0
for p in sorted(root.rglob("*.html")):
    s = p.read_text(encoding="utf-8")
    picks = set(re.findall(r'href="(?:\.\./)?(?:en/)?book\.html#([a-z-]+)"', s))
    if OLD[0] not in s or len(picks) != 1: continue  # pages about one treatment only
    t = picks.pop()
    if OLD[1] not in s: raise SystemExit(f"enquiry-treatment: {p.name}: lead event not found")
    s = s.replace(OLD[0], OLD[0].replace("[0]}", f"[0],treatment:'{t}'}}")).replace(OLD[1], OLD[1].replace("(6)}", f"(6),treatment:'{t}'}}"))
    p.write_text(s, encoding="utf-8"); tagged += 1
js = root / "assets/js/site.js"; s = js.read_text(encoding="utf-8")
old, new = "gtag('event', 'booking_form_send', { language: ar ? 'ar' : 'en' });", "gtag('event', 'booking_form_send', { language: ar ? 'ar' : 'en', treatment: (form.querySelector('#treatment') || {}).value || '' });"
if new not in s:
    if s.count(old) != 1: raise SystemExit("enquiry-treatment: booking form event not found")
    js.write_text(s.replace(old, new), encoding="utf-8")
print("enquiry-treatment: pages tagged", tagged)

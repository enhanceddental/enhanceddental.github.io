"""25 Dec 2026, owner: "Start with all technical tasks now". Whitening pages, no new claims, titles and prices untouched:
1. WhatsApp and call taps on them also send a 'whitening_lead' event, so whitening enquiries can be counted apart from the rest;
2. their "Book a visit" links open the booking form with teeth whitening already chosen;
3. the Arabic price page gives the same answers on duration and sensitivity as the other pages;
4. llms.txt carries the same limits; last-updated dates match the 25 Dec changes.
Idempotent; stops the build on a missing anchor."""
import re, sys, pathlib

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
SLUGS = ["teeth-whitening", "whitening-cost", "teeth-whitening-what-to-expect", "sensitivity-after-teeth-whitening"]
LEAD = "gtag('event','generate_lead',{method:ev.slice(6)});"
WLEAD = "{" + LEAD + "gtag('event','whitening_lead',{method:ev.slice(6)});}"
AR_LAST = "التبييض مش دايم. النتيجة غالبًا بتفضل من كام شهر لكام سنة، حسب عاداتك. القهوة والشاي والتدخين بيقللوا مدتها، والعناية وتنظيف الجير بانتظام بيحافظوا عليها."
AR_COST = [
 ("بتختلف. التقليل من القهوة والشاي والتدخين واتباع التعليمات بيخلي النتيجة تدوم أطول.", AR_LAST),
 ("حساسية مؤقتة لكام يوم شيء شائع", "حساسية مؤقتة، غالبًا يوم أو يومين، شيء شائع"),
]
JS_ANCHOR = "    var dateEl = form.querySelector('#date');\n"
JS_NEW = JS_ANCHOR + ("    /* book.html#teeth-whitening opens the form with that treatment chosen */\n"
                      "    var pick = form.querySelector('#treatment'), want = location.hash.slice(1);\n"
                      "    if (pick && want) Array.prototype.forEach.call(pick.options, function (o) { if (o.value === want) pick.value = want; });\n")
LLMS = "supervised by the dentist, with your gums fully protected."
LLMS_NEW = LLMS + " Suitability is confirmed by an examination. Results are not permanent and usually last from a few months to a few years; temporary sensitivity is possible; fillings, crowns and veneers do not change colour."

def must(ok, what):
    if not ok: raise SystemExit("whitening technical: " + what)

def swap(s, old, new, what):
    if new in s: return s
    must(old in s, what + " not found")
    return s.replace(old, new)

n = 0
def save(p, s, old):
    global n
    if s != old: p.write_text(s, encoding="utf-8"); n += 1

for slug in SLUGS:
    for pre in ("", "en/"):
        rel = pre + slug + ".html"; p = root / rel; s = old = p.read_text(encoding="utf-8")
        s = swap(s, LEAD, WLEAD, "lead event in " + rel)
        s = s.replace('href="book.html"', 'href="book.html#teeth-whitening"')
        must('href="book.html#teeth-whitening"' in s, "booking link in " + rel)
        if rel == "whitening-cost.html":
            for a, z in AR_COST: s = swap(s, a, z, a[:30])
        s = re.sub(r'("dateModified": ")2026-\d\d-\d\d"', r'\g<1>2026-12-25"', s)
        shown = "Last updated: 25 December 2026" if pre else "آخر تحديث: 25 ديسمبر 2026"
        s = re.sub(r'<time datetime="2026-\d\d-\d\d">(?:Last updated|آخر تحديث):[^<]*</time>', f'<time datetime="2026-12-25">{shown}</time>', s)
        save(p, s, old)

p = root / "assets/js/site.js"; old = p.read_text(encoding="utf-8")
save(p, swap(old, JS_ANCHOR, JS_NEW, "booking form script"), old)
p = root / "llms.txt"; old = p.read_text(encoding="utf-8")
save(p, swap(old, LLMS, LLMS_NEW, "whitening line in llms.txt"), old)
print("whitening technical: updated", n, "files")

"""Dental tourism page for 6th of October / Sheikh Zayed, plus matching facts.

1. Adds en/dental-tourism-6th-of-october-sheikh-zayed.html and its sitemap entry.
2. Links to it from four related English pages.
3. Veneer/crown trip length: "10 days to 2 weeks" -> "5 to 7 days" (24 pages in
   6 languages). Dr. Ahmed confirmed the lab delivers E.max in 3 to 5 days.
4. llms.txt: dental tourism section, full address, review count 319.
5. robots.txt: names Perplexity-User and Claude-User (already allowed by "*").
6. Hygiene card (AR/EN): names the sterilisation steps Dr. Ahmed confirmed.
7. English-speaking dentist question for Sheikh Zayed expats, on two pages
   (visible FAQ and FAQPage data). States that the clinic is in 6th of October.
Safe to run twice."""
import pathlib, sys
root = pathlib.Path(sys.argv[1])
src = pathlib.Path(__file__).resolve().parent / "2026-12-29a-dental-tourism"
NAME = "dental-tourism-6th-of-october-sheikh-zayed.html"
URL = "https://enhanceddentalclinic.com/en/" + NAME

def die(m): sys.exit("dental tourism: " + m)
def read(p): return p.read_text(encoding="utf-8")
def write(p, s): p.write_text(s, encoding="utf-8")

# 1. page and sitemap
write(root / "en" / NAME, read(src / NAME))
sm = root / "sitemap.xml"; s = read(sm)
if URL not in s:
    if s.count("</urlset>") != 1: die("sitemap end tag")
    write(sm, s.replace("</urlset>", f'<url><loc>{URL}</loc><lastmod>2026-12-29</lastmod></url>\n</urlset>'))

# 2. internal links, first in each page's "Read next" list
LINK = f'<li><a href="{NAME}">Dental tourism in 6th of October and Sheikh Zayed: day-by-day schedule</a></li>'
HEAD = "<h2>Read next</h2><ul>"
linked = 0
for n in ("dental-care-for-visitors-to-egypt", "dental-treatment-egypt-uk-patients", "dental-treatment-egypt-gulf-faq", "veneers-cost"):
    p = root / "en" / f"{n}.html"; s = read(p)
    if NAME in s: continue
    if s.count(HEAD) != 1: die(f"{n}: Read next list")
    write(p, s.replace(HEAD, HEAD + LINK)); linked += 1

# 3. trip length
SWAPS = [("10 days to 2 weeks", "5 to 7 days"), ("10 أيام إلى أسبوعين", "5 إلى 7 أيام"), ("10 أيام لأسبوعين", "5 إلى 7 أيام"),
         ("entre 10 días y 2 semanas", "entre 5 y 7 días"), ("10 दिन से 2 हफ़्ते", "5 से 7 दिन"),
         ("от 10 дней до 2 недель", "от 5 до 7 дней"), ("10 天至两周", "5 至 7 天")]
timed = 0
for p in root.rglob("*.html"):
    s = o = read(p)
    for a, b in SWAPS: s = s.replace(a, b)
    if s != o: write(p, s); timed += 1

# 4. llms.txt
p = root / "llms.txt"; s = read(p)
if "## Dental tourism summary" not in s:
    i = s.find("\n## ")
    if i < 0: die("llms.txt heading")
    s = s[:i + 1] + read(src / "llms-section.md") + "\n" + s[i + 1:]
s = s.replace("Address: Westgate Business Hub, 2nd Floor, Clinic 317.", "Address: Office CL317, 2nd Floor, Westgate Business Hub, 26th of July Corridor, 6th of October City, Giza, Egypt.", 1)
s = s.replace("ideally 10 days to 2 weeks", "usually 5 to 7 days")
s = s.replace("5.0 على جوجل من 318 تقييم", "5.0 على جوجل من 319 تقييم")
write(p, s)

# 5. robots.txt
p = root / "robots.txt"; s = read(p)
for bot in ("Perplexity-User", "Claude-User"):
    if f"User-agent: {bot}\n" not in s:
        if s.count("User-agent: *\n") != 1: die("robots.txt")
        s = s.replace("User-agent: *\n", f"User-agent: {bot}\nAllow: /\n\nUser-agent: *\n")
write(p, s)
# 6. hygiene card
CARDS = [("<p>Sterilisation and cleanliness are standard on every visit, for every patient.</p>",
          "<p>Instruments are pouched and sterilised in a Class B autoclave, in a dedicated sterilisation room, and the process is tested. This is standard on every visit, for every patient.</p>"),
         ("<p>التعقيم والنضافة أساس كل زيارة ولكل مريض.</p>",
          "<p>غرفة مخصصة للتعقيم، وأوتوكلاف Class B، وتغليف للأدوات، واختبار لعملية التعقيم. ده أساس كل زيارة ولكل مريض.</p>")]
cards = 0
for p in root.rglob("*.html"):
    s = o = read(p)
    for a, b in CARDS: s = s.replace(a, b)
    if s != o: write(p, s); cards += 1
if not cards and not any(CARDS[0][1] in read(root / "en" / n) for n in ("index.html",)): die("hygiene card")

# 7. English-speaking dentist for Sheikh Zayed expats
Q = "Is there an English-speaking dentist for expats in Sheikh Zayed?"
A = ("Enhanced Dental Clinic sees expats and visitors from Sheikh Zayed in English. The clinic is not in Sheikh Zayed itself: "
     "it is in neighbouring 6th of October City, at Westgate Business Hub on the 26th of July Corridor, a short drive away. "
     "You can book and have your consultation in English, and you get the plan and price in writing before treatment starts. "
     "A check-up with X-ray is EGP 500. Open Saturday to Thursday, 2 PM to 10 PM.")
VIS, LD = '<div class="faq">', '"@type": "FAQPage", "mainEntity": ['
for n in ("dentist-sheikh-zayed", "english-speaking-dentist-6th-of-october"):
    p = root / "en" / f"{n}.html"; s = read(p)
    if Q in s: continue
    if s.count(VIS) != 1 or s.count(LD) != 1: die(f"{n}: FAQ markup")
    s = s.replace(VIS, f"{VIS}<details><summary>{Q}</summary><p>{A}</p></details>")
    s = s.replace(LD, f'{LD}{{"@type": "Question", "name": "{Q}", "acceptedAnswer": {{"@type": "Answer", "text": "{A}"}}}}, ')
    s = s.replace('"dateModified": "2026-12-26"', '"dateModified": "2026-12-29"')
    s = s.replace('<time datetime="2026-12-26">Last updated: 26 December 2026</time>', '<time datetime="2026-12-29">Last updated: 29 December 2026</time>')
    write(p, s)

print(f"dental tourism: page added, {linked} links, {timed} pages with the new trip length, {cards} hygiene cards")

"""Dr. Ahmed's master brief, 31 Dec 2026, section 7: check the ten treatment pages and improve only the weak ones.
Cosmetic dentistry was the thin one: it gets the published prices, visits and what can't be undone, and five real questions (AR/EN).
General dentistry gets links from the pages that send patients to it. The 6th of October page answers Giza and Cairo patients.
No new price or clinical result is claimed. Stops the build on a missing anchor."""
import sys, re, json, html, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from guide_page_lib import Release, CSS, a, table

r = Release(sys.argv[1], "treatment-architecture", "2026-12-31")
MARK = "<!--architecture-->"

AR_TABLE = ('<h2 id="prices">الأسعار والزيارات</h2>' + table(("العلاج", "السعر (جنيه)", "الزيارات، وأثره على السنة"), (
    (a("teeth-whitening", "تبييض الأسنان"), "من 3,000", "غالبًا جلسة واحدة<br><span class='muted'>مفيش برد</span>"),
    (a("cosmetic-fillings", "حشو تجميلي"), "من 1,500 للسن", "غالبًا زيارة واحدة<br><span class='muted'>بيشيل الجزء المسوس أو المكسور</span>"),
    (a("veneers", "فينير كومبوزيت"), "من 2,500 للسن", "غالبًا زيارة واحدة<br><span class='muted'>أحيانًا من غير برد أو برد بسيط</span>"),
    (a("veneers", "فينير إيماكس"), "5,000 للسن", "من زيارتين لـ 3<br><span class='muted'>غالبًا برد من المينا، ومبيرجعش</span>"),
    (a("dental-crowns", "طربوش زيركون"), "3,400 إلى 5,400", "غالبًا زيارتين<br><span class='muted'>تشكيل السنة، ومبيرجعش</span>"),
    (a("orthodontics", "تقويم ثابت"), "20,000 إلى 35,000", "متابعة على مدة العلاج<br><span class='muted'>بيحرّك السنان مكانها</span>"))) 
    + f"<p>ده سعر السنة أو العلاج المنشور، وسعر حالتك بتاخده مكتوب بعد الكشف. {a('dental-prices', 'كل الأسعار')}.</p>")
EN_TABLE = ('<h2 id="prices">Prices and visits</h2>' + table(("Treatment", "Price (EGP)", "Visits, and effect on the tooth"), (
    (a("teeth-whitening", "Teeth whitening"), "from 3,000", "usually one session<br><span class='muted'>No drilling</span>"),
    (a("cosmetic-fillings", "Tooth-coloured filling"), "from 1,500 per tooth", "usually one visit<br><span class='muted'>Removes the decayed or broken part</span>"),
    (a("veneers", "Composite veneer"), "from 2,500 per tooth", "often one visit<br><span class='muted'>Sometimes little or no preparation</span>"),
    (a("veneers", "E.max veneer"), "5,000 per tooth", "2 to 3<br><span class='muted'>Usually removes some enamel, which can't be undone</span>"),
    (a("dental-crowns", "Zirconia crown"), "3,400 to 5,400", "usually two<br><span class='muted'>The tooth is shaped, which can't be undone</span>"),
    (a("orthodontics", "Fixed braces"), "20,000 to 35,000", "follow-ups over the treatment<br><span class='muted'>Moves the teeth into place</span>")))
    + f"<p>These are the published prices; yours is given in writing after the check-up. {a('dental-prices', 'All prices')}.</p>")

FAQ = {
 "cosmetic-dentistry": [
  ("تجميل الأسنان بكام في 6 أكتوبر؟", "على حسب العلاج: التبييض من 3,000 جنيه، والحشو التجميلي من 1,500 للسن، وفينير الكومبوزيت من 2,500 والإيماكس 5,000 للسن. الكشف مع الأشعة 500 جنيه، وبعده بتاخد سعر حالتك مكتوب."),
  ("هل تجميل الأسنان لازم فيه برد للسنان؟", "لأ مش دايمًا. التبييض مفيهوش برد، والحشو التجميلي والكومبوزيت ممكن ببرد بسيط أو من غيره. الإيماكس والطربوش غالبًا محتاجين برد، وده مبيرجعش، فبنشرحه قبل ما تقرر."),
  ("تجميل الأسنان بياخد كام زيارة؟", "التبييض والحشو التجميلي غالبًا في زيارة واحدة. الإيماكس من زيارتين لتلاتة، والطربوش غالبًا زيارتين، والتقويم متابعة على مدة العلاج."),
  ("عندي فرح أو مناسبة قريب، أعمل إيه؟", "احجز الكشف بدري وقول ميعاد المناسبة. التبييض غالبًا جلسة واحدة، لكن الإيماكس محتاج أكتر من زيارة، والدكتور بيقولك إيه اللي يلحق قبلها."),
  ("سنتي الأمامية مكسورة، حشو ولا فينير ولا طربوش؟", "على حسب حجم الكسر. الكسر الصغير غالبًا حشو تجميلي، والأكبر ممكن فينير أو طربوش. لو الكسر جديد أو فيه وجع، تعالى بسرعة.")],
 "en/cosmetic-dentistry": [
  ("How much does cosmetic dentistry cost in 6th of October?", "It depends on the treatment: whitening from EGP 3,000, tooth-coloured fillings from EGP 1,500 per tooth, composite veneers from EGP 2,500 and E.max veneers EGP 5,000 per tooth. A check-up with X-ray is EGP 500, then you get your price in writing."),
  ("Does cosmetic dentistry mean shaving my teeth?", "Not always. Whitening involves no drilling, and composite fillings or veneers may need little or none. E.max veneers and crowns usually need the tooth shaped, which can't be undone, so we explain it before you decide."),
  ("How many visits does cosmetic treatment take?", "Whitening and tooth-coloured fillings are usually done in one visit. E.max veneers take two to three, crowns usually two, and braces need follow-ups over the treatment."),
  ("I have a wedding or event soon. What can be done in time?", "Book a check-up early and tell us the date. Whitening is usually one session, while E.max veneers need more than one visit, and the dentist tells you what fits before your date."),
  ("My front tooth is chipped: filling, veneer or crown?", "It depends on the size of the chip. A small one is often a tooth-coloured filling; a larger one may need a veneer or a crown. If it just broke or hurts, come quickly.")],
 "dentist-6th-of-october": [("ساكن في الجيزة أو القاهرة، ينفع آجي؟", "أيوه. العيادة في ويست جيت بيزنس هب، الحي الأول، 6 أكتوبر، ومفتوحة من السبت للخميس من 2 لـ 10 مساءً. ابعت على واتساب قبل ما تتحرك، ولو العلاج محتاج أكتر من زيارة بنقولك بعد الكشف كام زيارة علشان ترتب مشوارك.")],
 "en/dentist-6th-of-october": [("Can I come from Giza or Cairo?", "Yes. The clinic is at Westgate Business Hub, 1st District, 6th of October, open Saturday to Thursday, 2 PM to 10 PM. WhatsApp us before you set off, and if your treatment needs more than one visit we tell you how many after the check-up, so you can plan your trips.")],
}
ANCHOR = {"cosmetic-dentistry": ("<h2>بنقرر سوا إزاي؟</h2>", AR_TABLE), "en/cosmetic-dentistry": ("<h2>How we decide together</h2>", EN_TABLE)}


def add_faq(s, items, what):
    m = re.search(r'<script type="application/ld\+json">((?:(?!</script>).)*"FAQPage".*?)</script>', s, re.S); r.must(m, f"{what}: FAQ data not found")
    d = json.loads(m[1]); node = next((n for n in d.get("@graph", [d]) if n.get("@type") == "FAQPage"), None); r.must(node, f"{what}: FAQ node not found")
    node["mainEntity"] += [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in items]
    s = s.replace(m[1], json.dumps(d, ensure_ascii=False)); r.must(s.count('<div class="faq">') == 1, f"{what}: question list not found")
    j = s.index("</div>", s.index('<div class="faq">'))
    return s[:j] + "".join(f"<details><summary>{html.escape(q, quote=False)}</summary><p>{html.escape(t, quote=False)}</p></details>" for q, t in items) + s[j:]


for page, items in FAQ.items():
    path = f"{page}.html"; s = r.read(path)
    if MARK in s: continue
    if page in ANCHOR:
        anchor, block = ANCHOR[page]; r.must(s.count(anchor) == 1, f"{path}: {anchor} not found"); s = s.replace(anchor, block + anchor)
        for cls, css in CSS.items():
            if f'class="{cls}"' in s and f".{cls}{{" not in s: s = s.replace("</head>", css + "</head>", 1)
    s = add_faq(s, items, path)
    r.write(path, s.replace("</main>", MARK + "</main>", 1) if "</main>" in s else s.replace("</body>", MARK + "</body>", 1))

linked = 0
for page in ("scaling-cost", "cosmetic-fillings", "extractions-wisdom-teeth", "emergency-dental-care", "tooth-sensitivity", "bleeding-gums", "scaling-and-polishing", "signs-you-need-a-filling"):
    for pre, head, text in (("", "اقرأ أيضًا", "طب الأسنان العام في 6 أكتوبر"), ("en/", "Read next", "General dentistry in 6th of October")):
        path = f"{pre}{page}.html"; s = r.read(path); h = f"<h2>{head}</h2><ul>"
        body = s.split("<footer")[0]; body = body[body.find("<main"):]
        if 'href="general-dentistry.html"' in body or s.count(h) != 1: continue
        r.write(path, s.replace(h, f'{h}<li><a href="general-dentistry.html">{text}</a></li>')); linked += 1
print("treatment-architecture: cosmetic and 6th of October pages extended, general dentistry linked from", linked, "pages")

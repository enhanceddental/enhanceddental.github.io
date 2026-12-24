"""24 Dec 2026: help Google reach the pages it has found but not indexed, and make the 6 October page answer
"which treatment, what price, which dentist" in one place.
1. Every guide gets a "read next" list of closely related pages, built from TOPICS below (AR + EN).
2. dentist-6th-of-october: price and dentist table, links to each dentist, clearer children's answer.
Facts already on the website only. Idempotent; stops the build on a missing anchor."""
import sys, re, json, pathlib

root = pathlib.Path(sys.argv[1])

# page: related pages, most useful first. Only links the page does not already have in its text are added.
TOPICS = {
    "dental-implants": "dental-implant-care do-dental-implants-hurt korean-vs-swiss-implants bone-grafting-for-implants",
    "dental-implant-cost": "dental-implants korean-vs-swiss-implants implant-vs-bridge-vs-denture bone-grafting-for-implants implant-dentist-6th-of-october",
    "do-dental-implants-hurt": "dental-implants dental-implant-care bone-grafting-for-implants dental-implant-cost implant-dentist-6th-of-october",
    "how-long-do-implants-last": "dental-implant-care korean-vs-swiss-implants do-dental-implants-hurt",
    "bone-grafting-for-implants": "do-dental-implants-hurt dental-implant-care",
    "implant-vs-bridge-vs-denture": "korean-vs-swiss-implants dental-implant-care bone-grafting-for-implants",
    "implant-dentist-6th-of-october": "korean-vs-swiss-implants bone-grafting-for-implants dental-implant-care",
    "dental-bridges": "implant-vs-bridge-vs-denture dentures",
    "dentures": "implant-vs-bridge-vs-denture dental-bridges",
    "root-canal-treatment": "tooth-nerve-inflammation root-canal-retreatment toothache-at-night",
    "root-canal-cost": "root-canal-treatment root-canal-retreatment root-canal-vs-extraction tooth-nerve-inflammation endodontist-6th-of-october",
    "does-root-canal-hurt": "tooth-nerve-inflammation root-canal-retreatment",
    "root-canal-vs-extraction": "tooth-nerve-inflammation broken-tooth root-canal-retreatment",
    "endodontist-6th-of-october": "tooth-nerve-inflammation root-canal-retreatment",
    "tooth-nerve-inflammation": "root-canal-treatment toothache-at-night root-canal-vs-extraction does-root-canal-hurt tooth-sensitivity",
    "toothache-at-night": "is-it-a-dental-emergency tooth-nerve-inflammation emergency-dental-care broken-tooth root-canal-treatment",
    "is-it-a-dental-emergency": "emergency-dental-care toothache-at-night broken-tooth tooth-nerve-inflammation bleeding-gums",
    "emergency-dental-care": "is-it-a-dental-emergency toothache-at-night broken-tooth tooth-nerve-inflammation",
    "broken-tooth": "is-it-a-dental-emergency toothache-at-night",
    "tooth-sensitivity": "tooth-nerve-inflammation sensitivity-after-teeth-whitening bleeding-gums",
    "signs-you-need-a-filling": "broken-tooth tooth-nerve-inflammation toothache-at-night",
    "extractions-wisdom-teeth": "after-wisdom-tooth-removal is-it-a-dental-emergency",
    "wisdom-tooth-removal": "after-wisdom-tooth-removal is-it-a-dental-emergency",
    "after-wisdom-tooth-removal": "wisdom-tooth-removal is-it-a-dental-emergency emergency-dental-care toothache-at-night",
    "scaling-and-polishing": "scaling-cost how-often-scaling does-scaling-damage-enamel gum-treatment bleeding-gums",
    "scaling-cost": "does-scaling-damage-enamel gum-treatment",
    "how-often-scaling": "does-scaling-damage-enamel gum-treatment bleeding-gums",
    "does-scaling-damage-enamel": "scaling-and-polishing scaling-cost how-often-scaling gum-treatment bleeding-gums",
    "gum-treatment": "bleeding-gums does-scaling-damage-enamel scaling-and-polishing",
    "bleeding-gums": "gum-treatment does-scaling-damage-enamel scaling-cost",
    "general-dentistry": "bleeding-gums broken-tooth how-often-scaling signs-you-need-a-filling is-it-a-dental-emergency",
    "teeth-whitening": "teeth-whitening-what-to-expect sensitivity-after-teeth-whitening whitening-cost",
    "whitening-cost": "teeth-whitening-what-to-expect sensitivity-after-teeth-whitening",
    "teeth-whitening-what-to-expect": "sensitivity-after-teeth-whitening whitening-cost",
    "sensitivity-after-teeth-whitening": "teeth-whitening teeth-whitening-what-to-expect whitening-cost tooth-sensitivity",
    "cosmetic-dentistry": "veneers-vs-lumineers fixed-vs-removable-hollywood-smile veneers-cost hollywood-smile",
    "hollywood-smile": "cosmetic-dentistry veneers-vs-lumineers veneers-vs-crowns",
    "fixed-vs-removable-hollywood-smile": "hollywood-smile veneers-cost veneers-vs-lumineers cosmetic-dentistry",
    "veneers": "veneers-vs-lumineers hollywood-smile cosmetic-dentistry fixed-vs-removable-hollywood-smile",
    "veneers-cost": "veneers-vs-lumineers hollywood-smile fixed-vs-removable-hollywood-smile",
    "veneers-vs-crowns": "veneers-vs-lumineers replace-old-crown hollywood-smile",
    "veneers-vs-lumineers": "veneers veneers-cost veneers-vs-crowns hollywood-smile cosmetic-dentistry",
    "dental-crowns": "replace-old-crown veneers-vs-crowns",
    "orthodontics": "clear-aligners-vs-braces clear-aligners",
    "clear-aligners": "clear-aligners-vs-braces",
    "clear-aligners-vs-braces": "clear-aligners orthodontics cosmetic-dentistry",
    "dentist-sheikh-zayed": "dentist-6th-of-october dentist-near-mall-of-arabia-6th-of-october dentist-near-al-hosary-6th-of-october doctors how-to-choose-a-dentist-6th-of-october",
    "how-to-choose-a-dentist-6th-of-october": "doctors dentist-near-al-hosary-6th-of-october dentist-near-mall-of-arabia-6th-of-october",
    "dental-treatment-egypt-gulf-faq": "dental-implants-egypt-international-patients dental-care-for-visitors-to-egypt dental-prices doctors",
}
# Arabic only: these country pages have no English version
VISITORS_AR = "dental-treatment-egypt-saudi-arabia dental-treatment-egypt-uae dental-treatment-egypt-kuwait dental-treatment-egypt-qatar dental-treatment-egypt-bahrain dental-treatment-egypt-oman"
HEAD = r'<h2>(?:اقرأ أيضًا|اقرأ كمان|Read next|Read also)</h2>\s*<ul[^>]*>'
ASIDE = r'</div>\s*<aside class="aside'


def must(ok, msg):
    if not ok: raise SystemExit("topic-links: " + msg)


def read(rel):
    p = root / rel
    must(p.exists(), f"{rel} is missing")
    return p.read_text(encoding="utf-8")


def label(rel):
    base = rel.split("/")[-1]
    if base == "doctors.html": return "Meet the dentists" if rel.startswith("en/") else "تعرّف على الأطباء"
    m = re.search(r"<h1[^>]*>(.*?)</h1>", read(rel), re.S)
    must(m, f"{rel} has no h1")
    return re.sub(r"<[^>]+>", "", m[1]).strip()


def add_links(rel, targets):
    s = read(rel)
    body = s[s.index('<main'):s.index("</main>")]
    pre = "en/" if rel.startswith("en/") else ""
    new = [t for t in targets if f'href="{t}.html"' not in body and f'href="{t}.html#' not in body]
    m = re.search(HEAD, s)
    if not m: new = targets          # first list on this page: show the whole group
    items = "".join(f'<li><a href="{t}.html">{label(pre + t + ".html")}</a></li>' for t in new)
    if not items: return
    if m:
        end = s.index("</ul>", m.end())
        s = s[:end] + items + s[end:]
    else:
        found = list(re.finditer(ASIDE, s))
        must(len(found) == 1, f"{rel}: expected one side column, got {len(found)}")
        i = found[0].start()
        s = s[:i] + f'<h2>{"Read next" if pre else "اقرأ أيضًا"}</h2><ul>{items}</ul>' + s[i:]
    (root / rel).write_text(s, encoding="utf-8")


for page, rel in TOPICS.items():
    for pre in ("", "en/"): add_links(f"{pre}{page}.html", rel.split())
for page in ("dental-care-for-visitors-to-egypt", "dental-treatment-egypt-gulf-faq", "dental-implants-egypt-international-patients"):
    add_links(page + ".html", VISITORS_AR.split())

# --- the 6 October page -----------------------------------------------------------------------------------------
CELL = "padding:10px 12px;border-bottom:1px solid var(--line)"
AR = dict(
    rel="dentist-6th-of-october.html", mark="<h2>جاي من الشيخ زايد أو حدائق أكتوبر؟</h2>",
    title="الأسعار والطبيب المسؤول عن كل علاج", heads=("العلاج", "السعر بالجنيه", "الطبيب"),
    rows=[("general-dentistry", "الكشف مع الأشعة", "500", "dr-ahmed-nasser", "د. أحمد ناصر وفريق العيادة"),
          ("dental-implants", "زراعة الأسنان", "من 6,000 للزرعة، والتاج 6,500", "implant-dentist-6th-of-october", "د. محمود عاطف"),
          ("root-canal-treatment", "حشو العصب", "من 3,000", "endodontist-6th-of-october", "د. مؤمن جبر"),
          ("dental-crowns", "تلبيس الأسنان (زيركون)", "من 3,400 إلى 5,400", "dr-shada-gamal", "د. شذى جمال"),
          ("veneers", "الفينير", "كومبوزيت من 2,500، وإيماكس 5,000", "dr-shada-gamal", "د. شذى جمال"),
          ("teeth-whitening", "تبييض الأسنان", "من 3,000", "dr-ahmed-nasser", "د. أحمد ناصر"),
          ("cosmetic-fillings", "حشو الأسنان", "من 1,500", "dr-ahmed-nasser", "د. أحمد ناصر"),
          ("scaling-and-polishing", "تنظيف الجير", "من 700 إلى 1,000", None, "فريق العيادة"),
          ("kids-dentistry", "أسنان الأطفال", "حسب العلاج بعد الكشف", "kids-dentistry", "د. فاطمة هشام"),
          ("orthodontics", "تقويم الأسنان الثابت", "من 20,000 إلى 35,000", "orthodontics", "د. رامي محمد ود. عاصم شرباش")],
    note='الأسعار ممكن تتغير، وسعر حالتك النهائي بتاخده مكتوب بعد الكشف. <a href="dental-prices.html" style="color:var(--gold)">قائمة الأسعار كاملة</a>.',
    old="أيوه، د. فاطمة هشام طبيبة أسنان أطفال، والزيارات بتمشي على راحة الطفل.",
    new="أيوه، عندنا دكتورة أسنان أطفال، د. فاطمة هشام. بتتعامل مع الأطفال بهدوء وخطوة بخطوة، والزيارة بتمشي على راحة الطفل.",
    docs={"د. أحمد ناصر": "dr-ahmed-nasser", "د. مؤمن جبر": "endodontist-6th-of-october", "د. محمود عاطف": "implant-dentist-6th-of-october",
          "د. فاطمة هشام": "kids-dentistry", "د. شذى جمال": "dr-shada-gamal", "د. رامي محمد": "orthodontics", "د. عاصم شرباش": "orthodontics"})
EN = dict(
    rel="en/dentist-6th-of-october.html", mark="<h2>Coming from Sheikh Zayed or Hadayek October?</h2>",
    title="Prices and the dentist for each treatment", heads=("Treatment", "Price (EGP)", "Dentist"),
    rows=[("general-dentistry", "Check-up with X-ray", "500", "dr-ahmed-nasser", "Dr. Ahmed Nasser and the clinic team"),
          ("dental-implants", "Dental implants", "from 6,000 per implant, crown 6,500", "implant-dentist-6th-of-october", "Dr. Mahmoud Atef"),
          ("root-canal-treatment", "Root canal treatment", "from 3,000", "endodontist-6th-of-october", "Dr. Momen Gabr"),
          ("dental-crowns", "Zirconia crowns", "3,400 to 5,400", "dr-shada-gamal", "Dr. Shada Gamal"),
          ("veneers", "Veneers", "composite from 2,500, E.max 5,000", "dr-shada-gamal", "Dr. Shada Gamal"),
          ("teeth-whitening", "Teeth whitening", "from 3,000", "dr-ahmed-nasser", "Dr. Ahmed Nasser"),
          ("cosmetic-fillings", "Tooth fillings", "from 1,500", "dr-ahmed-nasser", "Dr. Ahmed Nasser"),
          ("scaling-and-polishing", "Scaling and polishing", "700 to 1,000", None, "Clinic team"),
          ("kids-dentistry", "Children&#x27;s dentistry", "by treatment, after the check-up", "kids-dentistry", "Dr. Fatma Hesham"),
          ("orthodontics", "Fixed braces", "20,000 to 35,000", "orthodontics", "Dr. Ramy Mohamed and Dr. Assem Sharabash")],
    note='Prices may change, and you get the final price for your case in writing after the check-up. <a href="dental-prices.html" style="color:var(--gold)">Full price list</a>.',
    old="Yes. Dr. Fatma Hesham is a pediatric dentist, and visits go at the child{q}s pace.",
    new="Yes. Our female pediatric dentist, Dr. Fatma Hesham, treats children calmly and step by step, and visits go at the child{q}s pace.",
    docs={"Dr. Ahmed Nasser": "dr-ahmed-nasser", "Dr. Momen Gabr": "endodontist-6th-of-october", "Dr. Mahmoud Atef": "implant-dentist-6th-of-october",
          "Dr. Fatma Hesham": "kids-dentistry", "Dr. Shada Gamal": "dr-shada-gamal", "Dr. Ramy Mohamed": "orthodontics", "Dr. Assem Sharabash": "orthodontics"})

for d in (AR, EN):
    s = read(d["rel"])
    if d["title"] not in s:
        a = lambda href, text: f'<a href="{href}.html" style="color:var(--gold)">{text}</a>' if href else text
        th = "".join(f'<th style="text-align:start;padding:10px 12px;border-bottom:1px solid var(--line);color:var(--gold)">{h}</th>' for h in d["heads"])
        tr = "".join(f'<tr><td style="{CELL}">{a(t, n)}</td><td style="{CELL}">{p}</td><td style="{CELL}">{a(h, doc)}</td></tr>' for t, n, p, h, doc in d["rows"])
        block = (f'<h2>{d["title"]}</h2><div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:15px">'
                 f'<thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div><p>{d["note"]}</p>')
        must(s.count(d["mark"]) == 1, d["rel"] + ": place for the price table not found")
        s = s.replace(d["mark"], block + d["mark"])
    # children's answer, in the visible list and in the FAQ data (the apostrophe is escaped only in the visible one)
    if d["new"].format(q="'") not in s and d["new"].format(q="&#x27;") not in s:
        n = 0
        for q in {"'", "&#x27;"}:
            n += s.count(d["old"].format(q=q))
            s = s.replace(d["old"].format(q=q), d["new"].format(q=q))
        must(n >= 2, f'{d["rel"]}: children answer found {n} times')
    for name, page in d["docs"].items():
        s = re.sub(rf'(<div class="doc-row rv"><h3>){re.escape(name)}(<small)', rf'\1<a href="{page}.html">{name}</a>\2', s)
    must(s.count('<div class="doc-row rv"><h3><a') == len(d["docs"]), d["rel"] + ": dentist list changed")
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S): json.loads(b)
    (root / d["rel"]).write_text(s, encoding="utf-8")
print("topic-links: done")

"""Dr. Ahmed, 28 Dec 2026: be the clinic for implants and root canal. Google reads the home pages every day but the
treatment pages only every few days, so the home pages now link to the implant and root canal pages it has not found yet.
1. Home (AR/EN): a root canal question beside the implant one, and links to implant problems and both Sheikh Zayed pages.
2. Treatments (AR/EN): links to the two Sheikh Zayed pages.
3. Links inside question answers were the same grey as the text, so patients could not see them: gold, like other pages.
4. sitemap-new.xml, named in robots.txt: the pages published or rewritten on 27 December.
Idempotent; stops the build on a missing anchor."""
import sys, re, json, html, pathlib

root = pathlib.Path(sys.argv[1])
SITE, DAY, GOLD = "https://enhanceddentalclinic.com/", "2026-12-28", 'style="color:var(--gold)"'
LANGS = {
 "": dict(
  full='<a href="full-mouth-dental-implants.html">زراعة الأسنان بالكامل</a>.',
  full_new='<a href="full-mouth-dental-implants.html">زراعة الأسنان بالكامل</a>، و<a href="dental-implant-problems.html">مشاكل الزراعة والوقاية منها</a>.',
  zayed='<a href="dentist-sheikh-zayed.html">كيف تصل إلينا من الشيخ زايد</a>.',
  zayed_new='<a href="dentist-sheikh-zayed.html">كيف تصل إلينا من الشيخ زايد</a>، و<a href="dental-implants-sheikh-zayed.html">زراعة الأسنان لسكان الشيخ زايد</a>، و<a href="root-canal-sheikh-zayed.html">حشو العصب لسكان الشيخ زايد</a>.',
  zayed_q="هل توجد عيادة أسنان جيدة قريبة من الشيخ زايد؟",
  q="أين أجد دكتور متخصص في حشو العصب في 6 أكتوبر؟",
  a='يعالج العصب في إنهانسد د. مؤمن جبر، أخصائي علاج الجذور، ماجستير ودكتوراه من جامعة عين شمس. نبدأ بأشعة لتحديد حالة السن، ونعزله بحاجز مطاطي أثناء العلاج. يبدأ السعر من 3,000 جنيه. <a href="root-canal-treatment.html">حشو العصب</a>، و<a href="root-canal-cost.html">تفاصيل السعر</a>، و<a href="root-canal-retreatment.html">إعادة حشو العصب إذا رجع الألم</a>.',
  lists=[("dental-implant-problems.html", "dental-implants-sheikh-zayed.html", "زراعة الأسنان لسكان الشيخ زايد"),
         ("root-canal-vs-extraction.html", "root-canal-sheikh-zayed.html", "حشو العصب لسكان الشيخ زايد")]),
 "en/": dict(
  full='<a href="dental-implant-cost.html">implant prices in detail</a> and <a href="full-mouth-dental-implants.html">full-mouth implants</a>.',
  full_new='<a href="dental-implant-cost.html">implant prices in detail</a>, <a href="full-mouth-dental-implants.html">full-mouth implants</a> and <a href="dental-implant-problems.html">implant problems and how to prevent them</a>.',
  zayed='<a href="dentist-sheikh-zayed.html">How to reach us from Sheikh Zayed</a>.',
  zayed_new='<a href="dentist-sheikh-zayed.html">How to reach us from Sheikh Zayed</a>, <a href="dental-implants-sheikh-zayed.html">dental implants for Sheikh Zayed patients</a> and <a href="root-canal-sheikh-zayed.html">root canal treatment for Sheikh Zayed patients</a>.',
  zayed_q="Is there a good dental clinic near Sheikh Zayed?",
  q="Where can I find a root canal specialist in 6th of October?",
  a='Root canals at Enhanced are done by Dr. Momen Gabr, endodontist, MSc and PhD from Ain Shams University. We start with an X-ray to see what the tooth needs, and isolate it with a rubber dam during treatment. Prices start at EGP 3,000. <a href="root-canal-treatment.html">Root canal treatment</a>, <a href="root-canal-cost.html">root canal prices in detail</a> and <a href="root-canal-retreatment.html">retreatment if the pain comes back</a>.',
  lists=[("dental-implant-problems.html", "dental-implants-sheikh-zayed.html", "Dental implants for Sheikh Zayed patients"),
         ("root-canal-vs-extraction.html", "root-canal-sheikh-zayed.html", "Root canal treatment for Sheikh Zayed patients")]),
}
NEW = ["dental-implants-sheikh-zayed", "root-canal-sheikh-zayed", "full-mouth-dental-implants", "dental-implant-problems",
       "dental-implants", "root-canal-treatment", "dental-implant-cost", "root-canal-cost"]


def must(ok, msg):
    if not ok: raise SystemExit("home-links: " + msg)


def swap(s, old, new, where):
    if new in s: return s
    must(s.count(old) == 1, f"{where}: expected once, found {s.count(old)}: {old[:70]}")
    return s.replace(old, new)


def plain(fragment): return html.unescape(re.sub(r"<[^>]+>", "", fragment))


for pre, t in LANGS.items():
    p = root / f"{pre}index.html"; s = p.read_text(encoding="utf-8"); name = f"{pre}index.html"
    s = swap(s, t["full"], t["full_new"], name)
    s = swap(s, t["zayed"], t["zayed_new"], name)
    before = f'<details><summary>{t["zayed_q"]}</summary>'
    s = swap(s, before, f'<details><summary>{t["q"]}</summary><p>{t["a"]}</p></details>{before}', name)
    blocks = [m for m in re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S) if '"FAQPage"' in m[2]]
    must(len(blocks) == 1, f"{name}: question data not found")
    m = blocks[0]; data = json.loads(m[2]); items = data["mainEntity"]
    if all(i["name"] != t["q"] for i in items):
        at = [n for n, i in enumerate(items) if i["name"] == t["zayed_q"]]
        must(len(at) == 1, f"{name}: Sheikh Zayed question data not found")
        items.insert(at[0], {"@type": "Question", "name": t["q"], "acceptedAnswer": {"@type": "Answer", "text": plain(t["a"])}})
        s = s[:m.start(2)] + json.dumps(data, ensure_ascii=False) + s[m.end(2):]
    p.write_text(s, encoding="utf-8")

    p = root / f"{pre}treatments.html"; s = p.read_text(encoding="utf-8")
    for after, page, text in t["lists"]:
        item = f'<li><a href="{page}" {GOLD}>{text}</a></li>'
        if item in s: continue
        found = re.findall(rf'<li><a href="{re.escape(after)}" {re.escape(GOLD)}>[^<]*</a></li>', s)
        must(len(found) == 1, f"{pre}treatments.html: {after} line, found {len(found)}")
        s = s.replace(found[0], found[0] + item)
    p.write_text(s, encoding="utf-8")

RULE = ".faq details p a{color:var(--gold)}"
p = next((c for c in sorted((root / "assets/css").glob("*.css")) if ".faq details p{" in c.read_text(encoding="utf-8")), None)
must(p is not None, "stylesheet with the question styles not found")
s = p.read_text(encoding="utf-8")
if RULE not in s: p.write_text(s.rstrip("\n") + "\n" + RULE + "\n", encoding="utf-8")

urls = [f"{pre}{n}.html" for n in NEW for pre in LANGS]
for u in urls: must((root / u).exists(), f"{u} does not exist")
(root / "sitemap-new.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{DAY if u.endswith('root-canal-cost.html') else '2026-12-27'}</lastmod></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
p = root / "robots.txt"; s = p.read_text(encoding="utf-8"); line = f"Sitemap: {SITE}sitemap-new.xml"
if line not in s: p.write_text(s.rstrip("\n") + f"\n{line}\n", encoding="utf-8")
print("home-links: home and treatments pages linked to the new pages; sitemap-new.xml written")

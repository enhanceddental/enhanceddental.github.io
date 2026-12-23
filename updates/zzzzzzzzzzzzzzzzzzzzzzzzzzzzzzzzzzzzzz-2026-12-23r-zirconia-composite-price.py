"""23 Dec 2026, prices confirmed by the owner: the Korean and German crowns are both zirconia, and composite veneers start
from EGP 2,500 (the EGP 5,000 price is for E.max). Updates every page and llms.txt. Idempotent; stops the build if an
old price wording is left."""
import sys, re, pathlib

root = pathlib.Path(sys.argv[1])


def must(ok, msg):
    if not ok: raise SystemExit("zirconia/composite: " + msg)


# Page-specific wording first: path -> [(old, new)]
def table_ar(rows): return "".join(f"<tr><td>{n}</td><td>{e} جنيه</td><td>من {c} جنيه</td></tr>" for n, e, c in rows)
def table_en(rows): return "".join(f"<tr><td>{n}</td><td>EGP {e}</td><td>From EGP {c}</td></tr>" for n, e, c in rows)


N = [("5,000", "2,500"), ("10,000", "5,000"), ("20,000", "10,000"), ("30,000", "15,000"), ("40,000", "20,000"), ("50,000", "25,000")]
AR_N, EN_N = ["سنة واحدة", "سنتين", "4 سنان", "6 سنان", "8 سنان", "10 سنان"], ["1", "2", "4", "6", "8", "10"]
GOLD = 'style="color:var(--gold)"'
TD = '<td style="padding:10px 12px;border-bottom:1px solid var(--line)">'
PAGES = {
 "veneers-cost.html": [
  ("سعر الفينير في 6 أكتوبر 2026: 5,000 جنيه للسنة | إنهانسد", "سعر الفينير في 6 أكتوبر 2026: من 2,500 جنيه للسنة | إنهانسد"),
  ("في عيادة إنهانسد، 6 أكتوبر: 5,000 جنيه للسن الواحدة، وإيه اللي بيأثر على السعر.", "في عيادة إنهانسد، 6 أكتوبر: كومبوزيت من 2,500 جنيه وإيماكس 5,000 للسن، وإيه اللي بيأثر على السعر."),
  ("<tr><td>فينير (للسن الواحدة)</td><td>5,000 جنيه</td></tr>", "<tr><td>فينير كومبوزيت</td><td>من 2,500 جنيه</td></tr><tr><td>فينير إيماكس (بورسلين)</td><td>5,000 جنيه</td></tr>"),
  ("<th>عدد السنان</th><th>التكلفة</th></tr></thead><tbody>" + "".join(f"<tr><td>{n}</td><td>{e} جنيه</td></tr>" for n, (e, _) in zip(AR_N, N)),
   "<th>عدد السنان</th><th>إيماكس</th><th>كومبوزيت</th></tr></thead><tbody>" + table_ar((n, *p) for n, p in zip(AR_N, N))),
  ("الفينير 5,000 جنيه للسنة الواحدة (ديسمبر 2026)", "فينير الكومبوزيت بيبدأ من 2,500 جنيه للسنة، وفينير الإيماكس بـ 5,000 جنيه للسنة (ديسمبر 2026)"),
  ("الكومبوزيت بيتعمل في العيادة من غير معمل وتكلفته غالبًا أقل، لكنه", "الكومبوزيت بيتعمل في العيادة من غير معمل وبيبدأ من 2,500 جنيه للسنة، لكنه"),
  ("أما الإيماكس (البورسلين) فبيحافظ", "أما الإيماكس (البورسلين) بـ 5,000 جنيه للسنة، فبيحافظ")],
 "en/veneers-cost.html": [
  ("Veneer Cost in Egypt, 6th of October: EGP 5,000 per Tooth", "Veneer Cost in Egypt, 6th of October: From EGP 2,500"),
  ("6th of October: EGP 5,000 per tooth, and what affects the cost.", "6th of October: composite from EGP 2,500, E.max EGP 5,000 per tooth. What affects the cost."),
  ("<tr><td>Veneer (per tooth)</td><td>EGP 5,000</td></tr>", "<tr><td>Composite veneer</td><td>From EGP 2,500</td></tr><tr><td>E.max (porcelain) veneer</td><td>EGP 5,000</td></tr>"),
  ("<th>Teeth</th><th>Cost</th></tr></thead><tbody>" + "".join(f"<tr><td>{n}</td><td>EGP {e}</td></tr>" for n, (e, _) in zip(EN_N, N)),
   "<th>Teeth</th><th>E.max</th><th>Composite</th></tr></thead><tbody>" + table_en((n, *p) for n, p in zip(EN_N, N))),
  ("At Enhanced Dental Clinic veneers are EGP 5,000 per tooth (December 2026).", "At Enhanced Dental Clinic composite veneers start from EGP 2,500 per tooth and E.max veneers are EGP 5,000 per tooth (December 2026)."),
  ("Composite is built up in the clinic without a lab and usually costs less, but it", "Composite is built up in the clinic without a lab and starts from EGP 2,500 per tooth, but it"),
  ("E.max (porcelain) keeps its colour", "E.max (porcelain), at EGP 5,000 per tooth, keeps its colour")],
 "veneers.html": [
  ("فينير الأسنان في 6 أكتوبر | إيماكس وكومبوزيت – إنهانسد", "فينير الأسنان في 6 أكتوبر من 2,500 جنيه | إيماكس وكومبوزيت"),
  ("<dd>الفينير بـ 5,000 جنيه للسن (<a", "<dd>كومبوزيت من 2,500 جنيه للسن، وإيماكس 5,000 جنيه للسن (<a"),
  ("غالبًا من 2 لـ 3 زيارات، لأن الفينير بيتعمل في المعمل", "الإيماكس غالبًا من 2 لـ 3 زيارات لأنه بيتعمل في المعمل، والكومبوزيت غالبًا زيارة واحدة"),
  ("سعر الفينير: 5,000 جنيه للسن ←", "سعر الفينير: من 2,500 جنيه للسن ←"),
  ("الفينير بـ 5,000 جنيه للسنة الواحدة (ديسمبر 2026)", "فينير الكومبوزيت بيبدأ من 2,500 جنيه للسنة، وفينير الإيماكس بـ 5,000 جنيه للسنة (ديسمبر 2026)"),
  ("الفينير بـ 5,000 جنيه للسن، وغالبًا من 2 لـ 3 زيارات.", "الكومبوزيت بيبدأ من 2,500 جنيه للسن، والإيماكس بـ 5,000 جنيه للسن وغالبًا من 2 لـ 3 زيارات.")],
 "en/veneers.html": [
  ("<dd>EGP 5,000 per tooth (<a", "<dd>Composite from EGP 2,500 per tooth, E.max EGP 5,000 per tooth (<a"),
  ("Usually 2–3 visits, because veneers are made in the lab", "E.max usually takes 2–3 visits because it is made in the lab; composite is often one visit"),
  ("Veneer prices: EGP 5,000 per tooth →", "Veneer prices: from EGP 2,500 per tooth →"),
  ("Veneers at Enhanced Dental Clinic are EGP 5,000 per tooth (December 2026).", "At Enhanced Dental Clinic composite veneers start from EGP 2,500 per tooth and E.max veneers are EGP 5,000 per tooth (December 2026)."),
  ("Veneers are EGP 5,000 per tooth and usually take 2 to 3 visits.", "Composite veneers start from EGP 2,500 per tooth. E.max veneers are EGP 5,000 per tooth and usually take 2 to 3 visits.")],
 "hollywood-smile.html": [("<dd>الفينير بـ 5,000 جنيه للسن، والإجمالي", "<dd>فينير كومبوزيت من 2,500 جنيه للسن، وإيماكس 5,000 جنيه للسن، والإجمالي")],
 "en/hollywood-smile.html": [("<dd>Veneers EGP 5,000 per tooth; total", "<dd>Composite veneers from EGP 2,500 per tooth, E.max EGP 5,000 per tooth; total")],
 "cosmetic-dentistry.html": [("<dd>الفينير بـ 5,000 جنيه للسن (<a", "<dd>فينير كومبوزيت من 2,500 جنيه للسن، وإيماكس 5,000 جنيه للسن (<a")],
 "en/cosmetic-dentistry.html": [("<dd>Veneers EGP 5,000 per tooth (<a", "<dd>Composite veneers from EGP 2,500 per tooth, E.max EGP 5,000 per tooth (<a")],
 "dental-prices.html": [("فينير 5,000 للسن، وزراعة", "فينير من 2,500 للسن، وزراعة"),
  (f"{TD}5,000 جنيه للسن</td>", f"{TD}كومبوزيت من 2,500 جنيه للسن<br>إيماكس 5,000 جنيه للسن</td>")],
 "en/dental-prices.html": [("veneers 5,000 per tooth, implants", "veneers from 2,500 per tooth, implants"),
  (f"{TD}EGP 5,000 per tooth</td>", f"{TD}Composite from EGP 2,500 per tooth<br>E.max EGP 5,000 per tooth</td>")],
 "index.html": [("والفينير 5,000 للسن،", "وفينير الكومبوزيت من 2,500 والإيماكس 5,000 للسن،"), ("والتاج من 3,400 لـ 5,400", "والتاج الزيركون من 3,400 لـ 5,400")],
 "en/index.html": [("veneers EGP 5,000 per tooth, crowns EGP", "composite veneers from EGP 2,500 and E.max veneers EGP 5,000 per tooth, zirconia crowns EGP")],
 "how-to-choose-a-dentist-6th-of-october.html": [("فينير 5,000 للسنة،", "فينير كومبوزيت من 2,500 وإيماكس 5,000 للسنة،")],
 "en/how-to-choose-a-dentist-6th-of-october.html": [("veneers 5,000 per tooth;", "composite veneers from 2,500 and E.max veneers 5,000 per tooth;")],
 "en/english-speaking-dentist-6th-of-october.html": [("veneers 5,000 per tooth; crown 3,400", "composite veneers from 2,500 and E.max veneers 5,000 per tooth; zirconia crown 3,400")],
 "dentist-sheikh-zayed.html": [("بسعر 5,000 جنيه للسنة، إيماكس أو كومبوزيت.", "الكومبوزيت من 2,500 جنيه للسنة والإيماكس بـ 5,000 جنيه للسنة.")],
 "en/dentist-sheikh-zayed.html": [("and cost EGP 5,000 per tooth, in E.max or composite.", "and cost from EGP 2,500 per tooth in composite or EGP 5,000 per tooth in E.max.")],
 "dental-treatment-egypt-gulf-faq.html": [("سعر الفينير في عيادتنا 5,000 جنيه مصري للسن الواحدة.", "سعر فينير الإيماكس في عيادتنا 5,000 جنيه مصري للسن الواحدة، وفينير الكومبوزيت يبدأ من 2,500 جنيه."),
  ("يعادل ذلك تقريبًا 350 ريالًا", "يعادل سعر الإيماكس تقريبًا 350 ريالًا"),
  ("السعر 5,000 جنيه مصري للسن، وهو نفس السعر", "يبدأ الكومبوزيت من 2,500 جنيه مصري للسن، والإيماكس 5,000 جنيه للسن، وهي نفس الأسعار")],
 "en/dental-treatment-egypt-gulf-faq.html": [("Veneers at our clinic are EGP 5,000 per tooth.", "E.max veneers at our clinic are EGP 5,000 per tooth, and composite veneers start from EGP 2,500."),
  ("that is roughly 350 Saudi", "the E.max price is roughly 350 Saudi"),
  ("The price is EGP 5,000 per tooth, the same as", "Composite starts from EGP 2,500 per tooth and E.max is EGP 5,000 per tooth, the same as")],
 "dr-shada-gamal.html": [("6 أكتوبر: فينير 5,000 جنيه للسنة، وطربوش الأسنان من 3,400 جنيه، وابتسامة", "6 أكتوبر: فينير من 2,500 جنيه، وطربوش زيركون من 3,400 جنيه، وابتسامة"),
  ('<a href="veneers-cost.html">فينير</a></td><td>5,000 جنيه للسنة</td></tr>', '<a href="veneers-cost.html">فينير كومبوزيت</a></td><td>من 2,500 جنيه للسنة</td></tr><tr><td>فينير إيماكس</td><td>5,000 جنيه للسنة</td></tr>'),
  ("طربوش (تلبيسة)</a> بخامة كورية", "طربوش (تلبيسة)</a> زيركون كوري"), ("<td>طربوش بخامة ألمانية</td>", "<td>طربوش زيركون ألماني</td>"),
  ("الفينير بـ 5,000 جنيه للسنة الواحدة (ديسمبر 2026)", "فينير الكومبوزيت بيبدأ من 2,500 جنيه للسنة، وفينير الإيماكس بـ 5,000 جنيه للسنة (ديسمبر 2026)")],
 "en/dr-shada-gamal.html": [("veneers EGP 5,000 per tooth, crowns from EGP 3,400, and bridges.", "veneers from EGP 2,500 per tooth, zirconia crowns from EGP 3,400, and bridges."),
  ('<a href="veneers-cost.html">Veneer</a></td><td>EGP 5,000 per tooth</td></tr>', '<a href="veneers-cost.html">Composite veneer</a></td><td>From EGP 2,500 per tooth</td></tr><tr><td>E.max veneer</td><td>EGP 5,000 per tooth</td></tr>'),
  ("Crown</a>, Korean material", "Crown</a>, Korean zirconia"),
  ("Veneers are EGP 5,000 per tooth (December 2026).", "Composite veneers start from EGP 2,500 per tooth and E.max veneers are EGP 5,000 per tooth (December 2026).")],
 "dental-crowns.html": [
  ("طربوش زيركون وتلبيس الأسنان في 6 أكتوبر: الأسعار | إنهانسد", "طربوش زيركون في 6 أكتوبر من 3,400 جنيه | تلبيس الأسنان – إنهانسد"),
  ("على سنة طبيعية 3,400 جنيه (خامة كورية) أو 5,400 (ألمانية)", "على سنة طبيعية 3,400 جنيه (زيركون كوري) أو 5,400 (ألماني)"),
  ("طربوش على سنة طبيعية، خامة كورية", "طربوش زيركون كوري على سنة طبيعية"), ("طربوش على سنة طبيعية، خامة ألمانية", "طربوش زيركون ألماني على سنة طبيعية"),
  ("سعر طربوش الأسنان كام في 6 أكتوبر؟", "سعر طربوش الزيركون كام في 6 أكتوبر؟"),
  ("الأنسب لسنك ولماذا.</li>", "الأنسب لسنك ولماذا.</li><li>أسعار الطرابيش في الصفحة دي للزيركون، الكوري والألماني.</li>")],
 "en/dental-crowns.html": [
  ("Dental Crowns in 6th of October: Prices &amp; Types | Enhanced", "Dental Crowns in 6th of October: Zirconia from EGP 3,400"),
  ("EGP 3,400 (Korean material) or 5,400 (German) on", "zirconia, EGP 3,400 (Korean) or 5,400 (German) on"),
  ("How much is a dental crown in 6th of October?", "How much is a zirconia crown in 6th of October?"),
  ("which suits your tooth and why.</li>", "which suits your tooth and why.</li><li>The crown prices on this page are for zirconia, Korean or German.</li>")],
 "llms.txt": [("chosen with you before we begin. EGP 5,000 per tooth, usually 2 to 3 visits.", "chosen with you before we begin. Composite from EGP 2,500 per tooth, E.max EGP 5,000 per tooth."),
  ("- Veneers: 5,000 per tooth", "- Veneers: composite from 2,500 per tooth, E.max 5,000 per tooth"),
  ("Veneers EGP 5,000 per tooth (Nov 2026, subject to change).", "Composite veneers from EGP 2,500 and E.max veneers EGP 5,000 per tooth (Dec 2026, subject to change).")],
}
# Then the crown material everywhere
EVERY = [("(خامة كورية)", "(زيركون كوري)"), ("(خامة ألمانية)", "(زيركون ألماني)"), ("(خامة كوري)", "(زيركون كوري)"), ("(خامة ألماني)", "(زيركون ألماني)"),
         ("بخامة كورية", "للزيركون الكوري"), ("بخامة ألمانية", "للزيركون الألماني"), ("Korean material", "Korean zirconia"), ("German material", "German zirconia")]
OFFER = re.compile(r'"price": 5000, "unitText": "per tooth"')

changed = 0
paths = [p for d in ("", "en/") for p in sorted((root / d).glob("*.html"))] + [root / "llms.txt"]
for p in paths:
    rel = p.relative_to(root).as_posix(); s = o = p.read_text(encoding="utf-8")
    for old, new in PAGES.get(rel, []):
        if old in s and not (new in s and old in new): s = s.replace(old, new)
        must(new in s, f"{rel}: not found: {old[:70]!r}")
    for old, new in EVERY: s = s.replace(old, new)
    if rel.endswith(("veneers.html", "hollywood-smile.html")): s = OFFER.sub('"minPrice": 2500, "maxPrice": 5000, "unitText": "per tooth"', s)
    left = re.search(r"خامة (?:كوري|ألماني)|(?:Korean|German) material|[Vv]eneers (?:are )?(?:EGP )?5,000(?! per tooth \()|الفينير (?:بـ )?5,000|فينير 5,000", re.sub(r"E\.max veneers (?:are )?(?:EGP )?5,000", "", s))
    must(not left, f"{rel}: old wording left: {left and left[0]!r}")
    if s != o:
        s = re.sub(r'"dateModified": "2026-1[12]-\d\d"', '"dateModified": "2026-12-23"', s)
        s = re.sub(r'<time datetime="2026-1[12]-\d\d">([^<]*?)\d+ (?:(نوفمبر|ديسمبر)|(?:November|December)) 2026',
                   lambda m: f'<time datetime="2026-12-23">{m[1]}23 {"ديسمبر" if m[2] else "December"} 2026', s)
        p.write_text(s, encoding="utf-8"); changed += 1
print(f"zirconia crowns and composite veneers: {changed} files changed")

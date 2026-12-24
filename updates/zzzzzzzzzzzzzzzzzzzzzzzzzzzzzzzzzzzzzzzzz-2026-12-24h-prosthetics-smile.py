"""24 Dec 2026: the site never used "تركيبات أسنان" or "هوليود سمايل", the words people type and the ones other clinics and
directories rank for. Adds a types and prices section to the crowns page and Dr. Shada's page, smile totals by tooth count to the
Hollywood smile page, and a "before you choose" checklist to the veneers page (AR + EN).
Published prices only. Idempotent; stops the build on a missing anchor."""
import sys, re, json, pathlib, html

root = pathlib.Path(sys.argv[1])
GOLD = 'style="color:var(--gold)"'
MARK = "<!--prosthetics-smile-->"
CSS = "<style>.table-wrap{overflow-x:auto;margin:18px 0}.price-table{width:100%;border-collapse:collapse}.price-table th,.price-table td{padding:12px 14px;border-bottom:1px solid rgba(201,169,110,.25);text-align:start}.price-table th{color:var(--gold);font-weight:500}</style>"
changed = 0


def must(ok, msg):
    if not ok: raise SystemExit("prosthetics-smile: " + msg)


def table(head, rows):
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return ('<div class="table-wrap"><table class="price-table"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head)
            + f"</tr></thead><tbody>{r}</tbody></table></div>")


def link(href, label): return f'<a href="{href}" {GOLD}>{label}</a>'


def add_faq(s, items, what):
    for q, a in items:
        if f"<summary>{html.escape(q, quote=False)}</summary>" in s: continue
        i = s.find('<div class="faq">'); must(i > 0, f"{what}: no FAQ list")
        j = s.find("</details>", i) + len("</details>")
        s = s[:j] + f"<details><summary>{html.escape(q, quote=False)}</summary><p>{a}</p></details>" + s[j:]

    def data(m):
        d = json.loads(m[1])
        if not isinstance(d, dict) or d.get("@type") != "FAQPage": return m[0]
        have = {x["name"] for x in d["mainEntity"]}
        for q, a in items:
            if q not in have:
                d["mainEntity"].insert(1, {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": html.unescape(re.sub(r"<[^>]+>", "", a))}})
        return f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>'
    s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', data, s, flags=re.S)
    must(all(json.dumps(q, ensure_ascii=False) in s for q, _ in items), f"{what}: FAQ data not updated")
    return s



AR_TYPES = table(("نوع التركيبة", "بتناسب إيه", "السعر"), (
    (link("dental-crowns.html", "طربوش زيركون"), "سنة ضعيفة أو مكسورة أو بعد حشو العصب", "3,400 جنيه كوري، 5,400 ألماني"),
    (link("dental-bridges.html", "كوبري ثابت"), "سنة أو أكتر ناقصين، والسنان اللي جنبهم قوية", "بعد الكشف"),
    (link("dental-implant-cost.html", "طربوش على زرعة"), "سنة ناقصة اتعوض جذرها بزرعة", "6,500 جنيه للطربوش"),
    (link("veneers.html", "فينير"), "شكل ولون السنان الأمامية السليمة", "كومبوزيت من 2,500، إيماكس 5,000"),
    (link("dentures.html", "طقم متحرك"), "سنان كتير ناقصة، كامل أو جزئي", "بعد الكشف")))
EN_TYPES = table(("Restoration", "When it suits you", "Price"), (
    (link("dental-crowns.html", "Zirconia crown"), "A weak, broken or root-treated tooth", "EGP 3,400 Korean, 5,400 German"),
    (link("dental-bridges.html", "Fixed bridge"), "One or more missing teeth with strong neighbours", "After the check-up"),
    (link("dental-implant-cost.html", "Crown on an implant"), "A missing tooth whose root was replaced by an implant", "EGP 6,500 for the crown"),
    (link("veneers.html", "Veneer"), "Shape and colour of healthy front teeth", "Composite from EGP 2,500, E.max 5,000"),
    (link("dentures.html", "Removable denture"), "Many missing teeth, full or partial", "After the check-up")))


def totals(unit, frm):
    return [(unit(n), f"{frm[0]}{n * 2500:,}{frm[1]}", f"{frm[2]}{n * 5000:,}{frm[1]}") for n in (4, 6, 8, 10)]


AR_TOTALS = table(("عدد السنان", "كومبوزيت", "إيماكس"), totals(lambda n: f"{n} سنان", ("من ", " جنيه", "")))
EN_TOTALS = table(("Teeth", "Composite", "E.max"), totals(lambda n: f"{n} teeth", ("From EGP ", "", "EGP ")))

AR_FAQ_TYPES = ("تركيبات الأسنان الثابتة أحسن ولا المتحركة؟", "التركيبات الثابتة (الطربوش والكوبري والتركيبة على زرعة) أقرب لإحساس السنان الطبيعية ومش بتتشال. المتحركة بتناسب اللي سنانه الناقصة كتير، أو العظم والسنان الباقية مش كفاية لتركيبة ثابتة. الاختيار بعد الكشف والأشعة.")
EN_FAQ_TYPES = ("Are fixed teeth better than removable ones?", "Fixed restorations (crowns, bridges and crowns on implants) feel closer to natural teeth and stay in place. Removable dentures suit people with many missing teeth, or when the bone and remaining teeth can't support a fixed option. We decide after a check-up and X-ray.")

# page: (insert before this heading, new section, new questions)
PAGES = {
 "dental-crowns.html": ("<h2>إمتى بننصح بالطربوش؟</h2>",
  f'<h2 id="types">أنواع تركيبات الأسنان وأسعارها</h2><p>تركيبات الأسنان هي كل اللي بيغطي سنة ضعيفة أو بيعوض سنة ناقصة. في عيادة إنهانسد في 6 أكتوبر، التركيبات الثابتة مع {link("dr-shada-gamal.html", "د. شذى جمال، أخصائية التركيبات")}، والأطقم المتحركة مع د. صلاح الدين.</p>{AR_TYPES}<p>أسعار ديسمبر 2026. {link("implant-vs-bridge-vs-denture.html", "زرعة ولا كوبري ولا طقم؟ المقارنة كاملة")}</p>', [AR_FAQ_TYPES]),
 "en/dental-crowns.html": ("<h2>When a crown is recommended</h2>",
  f'<h2 id="types">Crowns, bridges and other restorations compared</h2><p>Fixed restorations at Enhanced Dental Clinic in 6th of October are with {link("dr-shada-gamal.html", "Dr. Shada Gamal, prosthodontist")}. Removable dentures are with Dr. Salah El Din.</p>{EN_TYPES}<p>December 2026 prices. {link("implant-vs-bridge-vs-denture.html", "Implant, bridge or denture: the full comparison")}</p>', [EN_FAQ_TYPES]),
 "dr-shada-gamal.html": ("<h2>بنختار بين الفينير والطربوش إزاي؟</h2>",
  f'<h2>إمتى تروح لأخصائي تركيبات أسنان؟</h2><ul><li>سنة مكسورة، أو فيها حشو كبير، أو اتعملها حشو عصب.</li><li>سنة ناقصة وعايز تعرف الأنسب ليك: {link("dental-bridges.html", "كوبري")} ولا {link("dental-implants.html", "زرعة")}.</li><li>طربوش قديم بيتحرك، أو لونه اتغير، أو اللثة حواليه ملتهبة. {link("replace-old-crown.html", "إمتى التلبيس القديم يتغير؟")}</li><li>عايز تغير شكل ولون السنان الأمامية بالفينير.</li></ul><p>{link("dental-crowns.html#types", "قارن أنواع تركيبات الأسنان وأسعارها")}</p>', []),
 "en/dr-shada-gamal.html": ("<h2>Veneer or crown: how we choose</h2>",
  f'<h2>When to see a prosthodontist</h2><ul><li>A tooth is broken, has a very large filling, or has had root canal treatment.</li><li>A tooth is missing and you want to know whether a {link("dental-bridges.html", "bridge")} or an {link("dental-implants.html", "implant")} suits you.</li><li>An old crown is loose, has changed colour, or the gum around it is inflamed. {link("replace-old-crown.html", "When should an old crown be replaced?")}</li><li>You want to change the shape and colour of your front teeth with veneers.</li></ul><p>{link("dental-crowns.html#types", "Compare crowns, bridges and other restorations")}</p>', []),
 "hollywood-smile.html": ("<h2>مناسبة لمين؟</h2>",
  f'<h2 id="prices">هوليود سمايل بكام في 6 أكتوبر؟</h2><p>السعر بيتحسب على عدد السنان اللي بتبان لما تضحك ونوع الفينير، مش باقة واحدة للكل. ده إجمالي الفينير في عيادة إنهانسد:</p>{AR_TOTALS}<p>أسعار ديسمبر 2026، والكشف بالأشعة 500 جنيه. لو محتاج تنظيف أو تبييض أو علاج قبلها، بيتكتب لوحده في الخطة. {link("veneers-cost.html", "تفاصيل سعر الفينير")}</p>',
  [("كام سنة محتاجين فينير في الهوليود سمايل؟", "مفيش رقم ثابت. بنشوف السنان اللي بتبان وإنت بتضحك، وغالبًا الحساب بيبدأ من السنان الأمامية العلوية. وأحيانًا التبييض أو حشو تجميلي بسيط بيقلل عدد الفينير اللي محتاجه.")]),
 "en/hollywood-smile.html": ("<h2>Who it suits</h2>",
  f'<h2 id="prices">Hollywood smile cost in 6th of October</h2><p>The price depends on how many teeth show when you smile and the type of veneer, not on one package for everyone. These are the veneer totals at Enhanced Dental Clinic:</p>{EN_TOTALS}<p>December 2026 prices. The check-up with X-ray is EGP 500. Any cleaning, whitening or treatment you need first is listed separately in your plan. {link("veneers-cost.html", "Veneer prices in detail")}</p>',
  [("How many veneers does a Hollywood smile need?", "There is no fixed number. We look at the teeth that show when you smile, usually starting with the upper front teeth. Whitening or a small composite repair sometimes means fewer veneers.")]),
 "veneers.html": ("<h2>الخطوات</h2>",
  f'<h2>قبل ما تختار عيادة فينير: 5 أسئلة</h2><ol><li>مين اللي هيعمل الفينير، وإيه تخصصه؟</li><li>هل ينفع أشوف شكل الابتسامة قبل ما السنان تتبرد؟</li><li>قد إيه من المينا هيتبرد، وهل فيه حل أبسط يكفي؟</li><li>الخامة إيماكس ولا كومبوزيت، والسعر للسنة كام مكتوب؟</li><li>لو فينيرة اتشرخت أو وقعت، بنعمل إيه؟</li></ol><p>اسأل نفس الأسئلة عندنا. الفينير مع {link("dr-shada-gamal.html", "د. شذى جمال، أخصائية التركيبات وتجميل الأسنان")}، وبتاخد الخطة والسعر مكتوبين قبل ما نبدأ. {link("hollywood-smile.html#prices", "إجمالي الهوليود سمايل حسب عدد السنان")}</p>', []),
 "en/veneers.html": ("<h2>The journey</h2>",
  f'<h2>Five questions to ask before choosing a veneers clinic</h2><ol><li>Who will do my veneers, and what is their specialty?</li><li>Can I see the planned smile before any tooth is shaped?</li><li>How much enamel will be removed, and is there a simpler option?</li><li>Is the material E.max or composite, and what is the written price per tooth?</li><li>What happens if a veneer chips or comes off?</li></ol><p>Ask us the same questions. Veneers here are with {link("dr-shada-gamal.html", "Dr. Shada Gamal, prosthodontist")}, and you get the plan and price in writing before we start. {link("hollywood-smile.html#prices", "Smile totals by number of teeth")}</p>', []),
}

for rel, (anchor, body, faq) in PAGES.items():
    p = root / rel; s = o = p.read_text(encoding="utf-8")
    if MARK not in s:
        must(s.count(anchor) == 1, f"{rel}: anchor {anchor!r} found {s.count(anchor)} times")
        s = s.replace(anchor, MARK + body.replace('<h2 id="', '<h2 style="scroll-margin-top:110px" id="') + anchor)
        if 'class="price-table"' in body and ".price-table{" not in s: s = s.replace("</head>", CSS + "</head>", 1)
        s = add_faq(s, faq, rel) if faq else s
        s = re.sub(r'"dateModified": "20\d\d-\d\d-\d\d"', '"dateModified": "2026-12-24"', s)
        s = re.sub(r'<time datetime="20\d\d-\d\d-\d\d">([^<\d]*)\d+ \S+ 20\d\d', lambda m: f'<time datetime="2026-12-24">{m[1]}24 {"December" if rel[:3] == "en/" else "ديسمبر"} 2026', s)
    if s != o: p.write_text(s, encoding="utf-8"); changed += 1
print(f"prosthetics and smile: {changed} files changed")

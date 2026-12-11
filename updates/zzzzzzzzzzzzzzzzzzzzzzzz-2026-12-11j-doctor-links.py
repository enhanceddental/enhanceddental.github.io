"""Doctors page: link each doctor to the treatment pages they already do (AR + EN). Idempotent.
- Under each doctor on doctors.html and en/doctors.html, adds a short muted line of links to
  the treatment pages that already name that doctor. No new claims, only internal links.
- In the doctors page schema, adds knowsAbout to each Person and adds Dr. Salah El Din,
  who is listed on the page but was missing from the page's ItemList."""
import sys, re, json, pathlib
root = pathlib.Path(sys.argv[1])
MARK = 'class="doc-links"'
DOCS = [
  ("dr-ahmed-nasser", "Ahmed Nasser",
   [("teeth-whitening", "تبييض الأسنان", "Teeth whitening"), ("cosmetic-fillings", "الحشو التجميلي", "Cosmetic fillings"),
    ("scaling-and-polishing", "تنظيف الجير", "Scaling and polishing"), ("gum-treatment", "علاج اللثة", "Gum treatment"),
    ("general-dentistry", "طب الأسنان العام", "General dentistry")]),
  ("dr-momen-gabr", "Momen Gabr",
   [("root-canal-treatment", "علاج العصب", "Root canal treatment"), ("root-canal-retreatment", "إعادة علاج العصب", "Root canal retreatment"),
    ("endodontist-6th-of-october", "أخصائي علاج الجذور", "Endodontist")]),
  ("dr-mahmoud-atef", "Mahmoud Atef",
   [("dental-implants", "زراعة الأسنان", "Dental implants"), ("bone-grafting-for-implants", "ترقيع العظم", "Bone grafting"),
    ("wisdom-tooth-removal", "خلع ضرس العقل", "Wisdom tooth removal")]),
  ("dr-fatma-hesham", "Fatma Hesham",
   [("kids-dentistry", "أسنان الأطفال", "Kids dentistry"), ("general-dentistry", "طب الأسنان العام", "General dentistry")]),
  ("dr-shada-gamal", "Shada Gamal",
   [("veneers", "الفينير", "Veneers"), ("hollywood-smile", "ابتسامة هوليود", "Hollywood smile"),
    ("dental-crowns", "تيجان الأسنان", "Dental crowns"), ("dental-bridges", "كوبري الأسنان", "Dental bridges")]),
  ("dr-ramy-mohamed", "Ramy Mohamed",
   [("orthodontics", "تقويم الأسنان", "Orthodontics"), ("clear-aligners", "التقويم الشفاف", "Clear aligners")]),
  ("dr-assem-sharabash", "Assem Sharabash",
   [("orthodontics", "تقويم الأسنان", "Orthodontics"), ("clear-aligners", "التقويم الشفاف", "Clear aligners")]),
  ("dr-salah-el-din", "Salah El Din",
   [("dentures", "أطقم الأسنان", "Dentures")]),
]
STYLE = 'style="font-size:.9em;opacity:.8;margin-top:6px"'
for rel, ar in (("doctors.html", True), ("en/doctors.html", False)):
    p = root / rel
    if not p.exists(): print(rel, "missing"); continue
    s = p.read_text(encoding="utf-8"); o = s
    for pid, en_name, items in DOCS:
        for slug, _, _ in items:
            assert (p.parent / (slug + ".html")).exists(), (rel, slug)
        if MARK in s and ("Dr. " + en_name) in s and False: pass
        # find the doctor's row: <h3>...Dr. Name...</h3><p>...</p>
        pat = re.compile(r'(<div class="doc-row rv"><h3>[^<]*(?:<small[^>]*>[^<]*</small>)?</h3><p>[^<]*(?:&amp;[^<]*)*</p>)(?!<p ' + re.escape(MARK) + ')')  # rows already done are wrapped in <div>, so they no longer match
        for m in pat.finditer(s):
            if ("Dr. " + en_name) in m.group(1):
                label = "العلاجات: " if ar else "Treatments: "
                links = " · ".join('<a href="%s.html">%s</a>' % (slug, a if ar else e) for slug, a, e in items)
                row = m.group(1); i = row.index('</h3>') + 5
                new = row[:i] + '<div>' + row[i:] + '<p %s %s>%s%s</p></div>' % (MARK, STYLE, label, links)
                s = s[:m.start(1)] + new + s[m.end(1):]
                break
    # schema
    def fix(m):
        data = json.loads(m.group(1))
        if not (isinstance(data, dict) and data.get("@type") == "AboutPage"): return m.group(0)
        lst = data["mainEntity"]["itemListElement"]
        ids = {it["item"].get("@id") for it in lst}
        sid = "https://enhanceddentalclinic.com/#dr-salah-el-din"
        if sid not in ids:
            lst.append({"@type": "ListItem", "position": len(lst) + 1, "item": {"@type": "Person", "@id": sid,
                "name": "د. صلاح الدين" if ar else "Dr. Salah El Din", "alternateName": "Dr. Salah El Din" if ar else "د. صلاح الدين",
                "jobTitle": "أطقم الأسنان (الكاملة والجزئية)" if ar else "Dentures (full and partial)",
                "worksFor": {"@id": "https://enhanceddentalclinic.com/#clinic"}}})
        know = {"https://enhanceddentalclinic.com/#" + pid: [e for _, _, e in items if e != "Endodontist"] for pid, _, items in DOCS}
        for it in lst:
            per = it["item"]; k = know.get(per.get("@id"))
            if k:
                cur = per.get("knowsAbout", [])
                per["knowsAbout"] = cur + [x for x in k if x not in cur]
        return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>'
    s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix, s, flags=re.S)
    if s != o: p.write_text(s, encoding="utf-8"); print(rel, "updated", s.count(MARK), "doctor link lines")
    else: print(rel, "unchanged")

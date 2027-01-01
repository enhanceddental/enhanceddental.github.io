#!/usr/bin/env python3
"""Topic clusters: every implant page links the implant guides, every root canal page links the
root canal guides (AR/EN), just before "Read next". Guides such as 'Does a root canal hurt?' and
'Korean vs Swiss implants' had only 7 to 8 internal links. Only guides not already linked on the
page are added; anchor text is each guide's own H1."""
import sys, re, html, pathlib
root = pathlib.Path(sys.argv[1])
CLUSTERS = [
    {"guides": ["korean-vs-swiss-implants.html", "do-dental-implants-hurt.html", "how-long-do-implants-last.html",
                "dental-implant-care.html", "dental-implant-problems.html", "implant-vs-bridge-vs-denture.html",
                "bone-grafting-for-implants.html"],
     "pages": ["dental-implants.html", "implant-dentist-6th-of-october.html", "dental-implant-cost.html",
               "dental-implants-sheikh-zayed.html", "full-mouth-dental-implants.html", "dr-mahmoud-atef.html"],
     "h": {"ar": "أسئلة المرضى عن الزراعة", "en": "Patient questions about implants"}},
    {"guides": ["does-root-canal-hurt.html", "root-canal-vs-extraction.html", "tooth-nerve-inflammation.html",
                "toothache-at-night.html", "root-canal-retreatment.html"],
     "pages": ["root-canal-treatment.html", "root-canal-cost.html", "root-canal-sheikh-zayed.html",
               "endodontist-6th-of-october.html", "dr-momen-gabr.html"],
     "h": {"ar": "أسئلة المرضى عن حشو العصب", "en": "Patient questions about root canals"}},
]
ANCHOR = {"ar": "<h2>اقرأ أيضًا</h2>", "en": "<h2>Read next</h2>"}
MARK = "<!--cluster-guides-->"
def h1(p):
    t = p.read_text(encoding="utf-8")
    m = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
    return html.unescape(re.sub(r"<[^>]+>|\s+", " ", m.group(1))).strip() if m else None
done = 0; links = 0
for lang, base in (("ar", root), ("en", root / "en")):
    for c in CLUSTERS:
        titles = {g: h1(base / g) for g in c["guides"] if (base / g).exists()}
        for pg in c["pages"]:
            p = base / pg
            if not p.exists(): continue
            t = p.read_text(encoding="utf-8")
            if MARK in t or t.count(ANCHOR[lang]) != 1: continue
            miss = [g for g, tt in titles.items() if tt and f'href="{g}"' not in t]
            if not miss: continue
            items = "".join(f'<li><a href="{g}">{html.escape(titles[g], quote=False)}</a></li>' for g in miss)
            block = f'{MARK}<h2>{c["h"][lang]}</h2><ul>{items}</ul>'
            p.write_text(t.replace(ANCHOR[lang], block + ANCHOR[lang], 1), encoding="utf-8")
            done += 1; links += len(miss)
print(f"implant and root canal guide links: {links} links on {done} pages")

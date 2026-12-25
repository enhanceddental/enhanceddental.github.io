"""25 Dec 2026: eight whitening articles (3 Arabic, 5 English), text approved by the owner on 25 Dec 2026.
Text lives in updates/whitening-articles/*.md, one file per page, so wording can be edited without touching code.
Each page reuses the header, footer, tracking and booking links of the 'sensitivity after teeth whitening' guide.
Also adds the pages to sitemap.xml and llms.txt, and links to them from the existing pages' reading lists. Idempotent; stops the build on a missing anchor."""
import html, json, pathlib, re, sys, urllib.parse

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
SRC = pathlib.Path(__file__).resolve().parent / "whitening-articles"
SITE, DAY = "https://enhanceddentalclinic.com/", "2026-12-25"
BASE = "sensitivity-after-teeth-whitening"
GOLD = 'style="color:var(--gold)"'
TH = 'style="text-align:start;padding:10px 12px;border-bottom:1px solid var(--line);color:var(--gold)"'
TD = 'style="padding:10px 12px;border-bottom:1px solid var(--line);vertical-align:top"'
AR_MONTHS = "يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر".split()
EN_MONTHS = "January February March April May June July August September October November December".split()
UI = {
 "ar": dict(more="اقرأ أيضًا", faq="أسئلة بتتسأل كتير", src="مصادر للقراءة", alt="أسنان قبل وبعد التبييض", date="آخر تحديث: ", months=AR_MONTHS),
 "en": dict(more="Read next", faq="Common questions", src="Sources", alt="Teeth before and after whitening", date="Last updated: ", months=EN_MONTHS),
}
LABELS = {
 "ar": {"whitening-cost": "سعر تبييض الأسنان", "teeth-whitening": "تبييض الأسنان", "dental-crowns": "تلبيس الأسنان (التيجان)",
        "cosmetic-fillings": "الحشوات التجميلية", "veneers": "الفينير وتصميم الابتسامة", "scaling-cost": "سعر تنظيف الجير",
        "sensitivity-after-teeth-whitening": "الحساسية بعد تبييض الأسنان", "root-canal-treatment": "حشو العصب",
        "root-canal-retreatment": "إعادة حشو العصب"},
 "en": {"whitening-cost": "Teeth whitening price", "teeth-whitening": "Teeth whitening", "dental-crowns": "Dental crowns",
        "cosmetic-fillings": "Cosmetic fillings", "veneers": "Veneers and smile design", "veneers-cost": "Veneer prices",
        "sensitivity-after-teeth-whitening": "Sensitivity after teeth whitening", "doctors": "Our dentists", "patient-reviews": "Patient reviews",
        "dental-care-for-visitors-to-egypt": "Dental care for visitors to Egypt", "english-speaking-dentist-6th-of-october": "English-speaking dentist"},
}
# existing page -> new articles added to its reading list
LINKS = {
 "teeth-whitening": ["whitening-with-crowns-fillings", "whitening-before-wedding"],
 "teeth-whitening-what-to-expect": ["whitening-with-crowns-fillings"],
 "whitening-cost": ["compare-whitening-offers"],
 "sensitivity-after-teeth-whitening": ["whitening-before-wedding"],
 "dental-crowns": ["whitening-with-crowns-fillings"], "veneers": ["whitening-with-crowns-fillings"],
 "en/teeth-whitening": ["teeth-whitening-egypt-visitors", "whitening-with-crowns-fillings", "whitening-or-veneers"],
 "en/teeth-whitening-what-to-expect": ["safe-teeth-whitening-abroad", "whitening-with-crowns-fillings"],
 "en/whitening-cost": ["teeth-whitening-egypt-visitors", "whitening-or-veneers"],
 "en/sensitivity-after-teeth-whitening": ["when-to-whiten-teeth-on-a-trip"],
 "en/dental-care-for-visitors-to-egypt": ["teeth-whitening-egypt-visitors", "when-to-whiten-teeth-on-a-trip"],
 "en/dental-crowns": ["whitening-with-crowns-fillings"], "en/veneers": ["whitening-or-veneers"],
}
done = 0

def must(ok, what):
    if not ok: raise SystemExit("whitening articles: " + what)

def write(p, s):
    global done
    if not p.exists() or p.read_text(encoding="utf-8") != s:
        p.write_text(s, encoding="utf-8"); done += 1

def esc(t): return html.escape(t, quote=False).replace("'", "&#x27;")

def wa(msg): return "https://wa.me/201033522085?text=" + urllib.parse.quote(msg, safe="")

def inline(t, msg):
    """**bold**, [text](address) and the clinic's phone number."""
    t = esc(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    def link(m):
        h = wa(msg) if m[2].startswith("https://wa.me/") else m[2]
        ext = ' target="_blank" rel="noopener"' if h.startswith("http") else ""
        return f'<a href="{h}"{ext} {GOLD}>{m[1]}</a>'
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, t)
    t = t.replace("+20 10 33522085", '<span class="ltr">+20 10 33522085</span>')
    phone = f'<a href="{wa(msg)}" target="_blank" rel="noopener" {GOLD}><span class="ltr">010 33522085</span></a>'
    return re.sub(r"(?<!\d)01033522085", lambda m: phone, t)  # not the 2010... inside wa.me addresses

def plain(t): return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t.replace("**", ""))

def body_html(md, msg):
    out = []
    for block in re.split(r"\n\s*\n", md.strip()):
        lines = block.split("\n")
        if block.startswith("## "):
            must(len(lines) == 1, "heading not on its own: " + block[:40]); out.append(f"<h2>{inline(block[3:], msg)}</h2>")
        elif block.startswith("|"):
            n = lines[0].count("|") - 1
            head = [inline(c.strip(), msg) for c in lines[0].strip()[1:-1].split("|")]
            rows = [[inline(c.strip(), msg) for c in l.strip()[1:-1].split("|")] for l in lines[2:]]
            must(all(len(r) == n for r in rows), "uneven table")
            h = "".join(f'<th scope="col" {TH}>{x}</th>' if x else f"<td {TH}></td>" for x in head)
            b = "".join("<tr>" + "".join(f"<td {TD}>{x}</td>" for x in r) + "</tr>" for r in rows)
            wide = ";min-width:560px" if n > 3 else ""
            out.append(f'<div style="overflow-x:auto;margin:0 0 16px" tabindex="0"><table style="width:100%{wide};border-collapse:collapse;font-size:15px"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>')
        elif all(re.match(r"- ", l) for l in lines):
            out.append("<ul>" + "".join(f"<li>{inline(l[2:], msg)}</li>" for l in lines) + "</ul>")
        elif all(re.match(r"\d+\. ", l) for l in lines):
            first = int(lines[0].split(".")[0])
            start = f' start="{first}" style="counter-reset:s {first - 1}"' if first > 1 else ""
            out.append(f"<ol{start}>" + "".join(f"<li>{inline(l.split('. ', 1)[1], msg)}</li>" for l in lines) + "</ol>")
        else:
            out.append("<p>" + "<br>".join(inline(l, msg) for l in lines) + "</p>")
    return "".join(out)

def load(p):
    m = re.match(r"---\n(.*?)\n---\n(.*)", p.read_text(encoding="utf-8"), re.S); must(m, p.name + ": no header")
    a = dict(l.split(": ", 1) if ": " in l else (l.rstrip(":"), "") for l in m[1].split("\n"))
    a["lang"] = "en" if a["page"].startswith("en/") else "ar"
    a["slug"] = a["page"].split("/")[-1][:-5]
    main, _, faq = m[2].partition(f"## {UI[a['lang']]['faq']}\n")
    a["body"] = main
    a["faq"] = [(q.strip(), " ".join(x.split())) for q, x in (b.split("\n", 1) for b in faq.split("### ")[1:])]
    return a

ARTICLES = [load(p) for p in sorted(SRC.glob("*.md"))]
must(len(ARTICLES) == 8, "expected eight articles")
BY_PAGE = {a["page"]: a for a in ARTICLES}
PAIRED = {a["slug"] for a in ARTICLES if a["lang"] == "ar"} & {a["slug"] for a in ARTICLES if a["lang"] == "en"}

def alternates(a):
    if a["slug"] in PAIRED:
        return [("ar", f"{SITE}{a['slug']}.html"), ("en", f"{SITE}en/{a['slug']}.html")]
    return [(a["lang"], SITE + a["page"])]

def label(slug, lang):
    a = BY_PAGE.get(("en/" if lang == "en" else "") + slug + ".html")
    if a: return esc(a["h1"])
    must(slug in LABELS[lang], f"no label for {slug}"); return esc(LABELS[lang][slug])

def sub1(pat, rep, s, what):
    s, n = re.subn(pat, lambda m: rep, s, count=1, flags=re.S); must(n == 1, what + " not found"); return s

for a in ARTICLES:
    lang, ui, msg = a["lang"], UI[a["lang"]], a["whatsapp"]
    pre = "en/" if lang == "en" else ""
    s = (root / f"{pre}{BASE}.html").read_text(encoding="utf-8")
    url = SITE + a["page"]
    attr = lambda t: html.escape(t, quote=True)
    lds = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)]
    art = next((x for x in lds if x.get("@type") == "Article"), None)
    crumbs = next((x for x in lds if x.get("@type") == "BreadcrumbList"), None)
    must(art and crumbs, "structured data not found")
    treat = re.search(r'<div class="prose rv">(<p><a href="dr-ahmed-nasser\.html".*?</p>)', s, re.S); must(treat, "treating dentist line not found")
    sources = re.findall(r"\[([^\]]+)\]\(([^)\s]+)\)", a["sources"])

    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", s, flags=re.S)
    s = sub1(r"<title>.*?</title>", f"<title>{esc(a['title'])}</title>", s, "title")
    for at, val in (('name="description"', a["description"]), ('property="og:title"', a["title"]), ('property="og:description"', a["description"]), ('property="og:url"', url)):
        s = sub1(rf'<meta {at} content="[^"]*">', f'<meta {at} content="{attr(val)}">', s, at)
    s = sub1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', s, "canonical")
    alts = alternates(a)
    tags = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{h}">' for l, h in alts + [("x-default", alts[0][1])])
    s = sub1(r'(?:<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n?)+', tags + "\n", s, "hreflang")
    # language switch: the paired article, or the whitening page in the other language
    other = (a["slug"] if a["slug"] in PAIRED else "teeth-whitening") + ".html"
    s, n = re.subn(rf'(<a class="(?:lang|small)" href="(?:en/|\.\./)){BASE}\.html"', lambda m: m[1] + other + '"', s); must(n == 2, "language switch not found")

    art.update(headline=a["h1"], description=a["description"], datePublished=DAY, dateModified=DAY, mainEntityOfPage=url)
    art.pop("citation", None)
    if sources: art["citation"] = [u for _, u in sources if u.startswith("http")]
    crumbs["itemListElement"][-1].update(name=a["h1"], item=url)
    data = [art, crumbs]
    if a["faq"]:
        data.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(t)}} for q, t in a["faq"]]})
    s = s.replace("</head>", "\n".join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in data) + "</head>", 1)

    s = sub1(r'<span aria-current="page">[^<]*</span>', f'<span aria-current="page">{esc(a["h1"])}</span>', s, "breadcrumb")
    s = sub1(r'<h1 class="display h1">.*?</h1>\s*<p class="lead">.*?</p>', f'<h1 class="display h1">{esc(a["h1"])}</h1><p class="lead">{esc(a["lead"])}</p>', s, "heading")
    m = re.search(r'<div class="prose rv">.*?</div>\s*<aside', s, re.S); must(m, "article not found")
    faq = f'<h2>{ui["faq"]}</h2><div class="faq">' + "".join(f"<details><summary>{esc(q)}</summary><p>{inline(t, msg)}</p></details>" for q, t in a["faq"]) + "</div>" if a["faq"] else ""
    src = f'<h2>{ui["src"]}</h2><p class="muted">{inline(a["sources"], msg)}</p>' if a["sources"] else ""
    more = "".join(f'<li><a href="{r}.html">{label(r, lang)}</a></li>' for r in a["related"].split())
    y, mo, d = map(int, DAY.split("-"))
    s = s.replace(m[0], f'<div class="prose rv">{treat[1]}{body_html(a["body"], msg)}{faq}<p style="margin-top:28px">{inline(a["cta"], msg)}</p>'
        f'<p class="note">{inline(a["note"], msg)}</p>{src}<h2>{ui["more"]}</h2><ul>{more}</ul>'
        f'<p class="muted" style="margin-top:28px"><time datetime="{DAY}">{ui["date"]}{d} {ui["months"][mo - 1]} {y}</time></p></div>\n<aside')
    s = re.sub(r'(<div class="frame outlined">.*?<img [^>]*?alt=")[^"]*"', lambda m: m[1] + ui["alt"] + '"', s, count=1, flags=re.S)
    s = re.sub(r'https://wa\.me/201033522085\?text=[^"]*', lambda m: wa(msg), s)
    must(BASE not in s.replace(f'href="{BASE}.html"', ""), a["page"] + ": text of the source guide left over")
    must("book.html#teeth-whitening" in s and "whitening_lead" in s, "booking link or whitening_lead tracking missing (25e script)")
    write(root / a["page"], s)

for page, slugs in LINKS.items():
    lang = "en" if page.startswith("en/") else "ar"
    p = root / f"{page}.html"; s = p.read_text(encoding="utf-8")
    m = re.search(rf'<h2>{UI[lang]["more"]}</h2><ul>.*?</ul>', s, re.S); must(m, f"{page}: reading list not found")
    new = "".join(f'<li><a href="{x}.html">{label(x, lang)}</a></li>' for x in slugs if f'href="{x}.html"' not in m[0])
    write(p, s.replace(m[0], m[0][:-5] + new + "</ul>", 1))

p = root / "sitemap.xml"; s = p.read_text(encoding="utf-8")
rows = [f'<url><loc>{SITE}{a["page"]}</loc><lastmod>{DAY}</lastmod>' + "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{h}"/>' for l, h in alternates(a)) + "</url>"
        for a in ARTICLES if f'<loc>{SITE}{a["page"]}</loc>' not in s]
must("</urlset>" in s, "sitemap end not found")
if rows: write(p, s.replace("</urlset>", "\n".join(rows) + "\n</urlset>"))

p = root / "llms.txt"; s = p.read_text(encoding="utf-8")
m = re.search(rf"^- \[[^\]]*\]\({re.escape(SITE)}en/{BASE}\.html\).*$", s, re.M); must(m, "llms.txt anchor not found")
new = "".join(f'\n- [{a["h1"]}]({SITE}{a["page"]})' for a in ARTICLES if f'({SITE}{a["page"]})' not in s)
if new: write(p, s.replace(m[0], m[0] + new, 1))
print(f"whitening articles: {done} files changed")

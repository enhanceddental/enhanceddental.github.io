#!/usr/bin/env python3
"""Shared builder for new guide pages (Arabic and English pair) from 2027 on.
Running this file directly does nothing (the deploy loop runs every .py)."""
import html, json, pathlib, re, urllib.parse

SITE = "https://enhanceddentalclinic.com/"
TPL = "root-canal-retreatment"
GOLD = 'style="color:var(--gold)"'
TEL = f'<a href="tel:+201033522085" {GOLD}><span class="ltr">010 33522085</span></a>'
CSS = {  # the site keeps these styles inside each page that uses them
 "price-table": "<style>.table-wrap{overflow-x:auto;margin:18px 0}.price-table{width:100%;border-collapse:collapse}.price-table th,.price-table td{padding:12px 14px;border-bottom:1px solid rgba(201,169,110,.25);text-align:start}.price-table th{color:var(--gold);font-weight:500}</style>",
 "aeo-facts": "<style>.aeo-facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px 32px;margin:18px 0 8px;padding:24px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}.aeo-facts dt{font:400 11px/1.4 var(--f-body-lat);letter-spacing:.22em;text-transform:uppercase;color:var(--faint)}[dir=rtl] .aeo-facts dt{font:400 13px/1.4 var(--f-body-ar);letter-spacing:0}.aeo-facts dd{margin:6px 0 0;color:var(--cream)}@media(max-width:720px){.aeo-facts{grid-template-columns:1fr}}</style>",
}
UI = {
 "": dict(lang="ar", home="الرئيسية", glance="باختصار", faq="أسئلة شائعة", nxt="اقرأ أيضًا", updated="آخر تحديث: ", src="مصادر للقراءة", wa="أهلًا، عايز أحجز ميعاد – ",
          src_p="مصادر مستقلة (بالإنجليزية) لمعلومات عامة عن العلاج، وليست بديلًا عن الكشف.", note="هذه الصفحة معلومات عامة وليست بديلًا عن الكشف. وإن لم تكن متأكدًا، فتواصل معنا."),
 "en/": dict(lang="en", home="Home", glance="At a glance", faq="Common questions", nxt="Read next", updated="Last updated: ", src="Sources and further reading", wa="Hello, I'd like to book an appointment – ",
             src_p="Independent sources with general information about this treatment. Not a substitute for an examination.", note="This article is general information and not a substitute for an examination. If unsure, contact us."),
}


def a(page, text): return f'<a href="{page}.html" {GOLD}>{text}</a>'


def table(head, rows):
    return ('<div class="table-wrap"><table class="price-table"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")


class Release:
    def __init__(self, root, name, day): self.root, self.name, self.day = pathlib.Path(root), name, day

    def must(self, ok, msg):
        if not ok: raise SystemExit(f"{self.name}: {msg}")

    def read(self, path): return (self.root / path).read_text(encoding="utf-8")

    def write(self, path, s):
        p = self.root / path
        if not p.exists() or p.read_text(encoding="utf-8") != s: p.write_text(s, encoding="utf-8")

    def sub1(self, pat, rep, s, what):
        s, n = re.subn(pat, lambda m: rep, s, count=1, flags=re.S)
        self.must(n == 1, f"{what} not found"); return s

    def link(self, pre, slug, text, pages):
        """Add the page to the "read next" list of related pages that don't link to it in their text yet."""
        head = f"<h2>{UI[pre]['nxt']}</h2><ul>"
        for page in pages:
            path = f"{pre}{page}.html"; s = self.read(path); self.must(s.count(head) == 1, f"{path}: related list not found")
            if f'href="{slug}.html"' not in s: self.write(path, s.replace(head, f'{head}<li><a href="{slug}.html">{text}</a></li>'))

    def page(self, pre, slug, e):
        """e: title, desc, h1, lead, parent (page, name), who (page, text), glance, body, faq, nxt, date, sources, image, aside_from, providers, about"""
        u, url = UI[pre], f"{SITE}{pre}{slug}.html"
        for p in [n for n, _ in e["nxt"]] + re.findall(r'href="([a-z0-9-]+)\.html"', e["body"]):
            self.must((self.root / f"{pre}{p}.html").exists() or p == slug, f"linked page missing: {pre}{p}")
        attr, esc = (lambda t: html.escape(t, quote=True)), (lambda t: html.escape(t, quote=False))
        s = self.read(f"{pre}{TPL}.html").replace(f"{TPL}.html", f"{slug}.html")
        s = self.sub1(r"<title>.*?</title>", f"<title>{esc(e['title'])}</title>", s, "title")
        for k, v in (('name="description"', e["desc"]), ('property="og:title"', e["title"]), ('property="og:description"', e["desc"])):
            s = self.sub1(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{attr(v)}">', s, k)
        clinic = {"@type": "Organization", "@id": SITE + "#clinic", "name": "Enhanced Dental Clinic", "url": SITE,
                  "logo": {"@type": "ImageObject", "url": SITE + "assets/img/logo-square.png", "width": 600, "height": 600}}
        parent, parent_name = e["parent"]
        crumbs = ((u["home"], ""), (parent_name, f"{parent}.html"), (e["h1"], f"{slug}.html"))
        ld = [{"@context": "https://schema.org", "@type": "Article", "headline": e["h1"], "description": e["desc"], "inLanguage": u["lang"], "datePublished": self.day,
               "dateModified": self.day, "mainEntityOfPage": url, "image": f"{SITE}assets/img/{e['image']}.jpg", "about": {"@id": f"{SITE}{pre}{parent}.html#service"},
               "author": clinic, "publisher": clinic, "citation": [h for h, _ in e["sources"]]},
              {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in e["faq"]]},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": SITE + pre + p} for i, (n, p) in enumerate(crumbs, 1)]}]
        s = self.sub1(r'<script type="application/ld\+json">.*</script>(?=\n<!-- Meta Pixel)', "\n".join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in ld), s, "structured data")
        s = self.sub1(r'(?<=<a href="\./">)[^<]*</a> <span>/</span> <a href="[^"]*">[^<]*</a> <span>/</span> <span aria-current="page">[^<]*</span>',
                      f'{u["home"]}</a> <span>/</span> <a href="{parent}.html">{parent_name}</a> <span>/</span> <span aria-current="page">{esc(e["h1"])}</span>', s, "breadcrumb")
        s = self.sub1(r'<h1 class="display h1">.*?</h1><p class="lead">.*?</p>', f'<h1 class="display h1">{esc(e["h1"])}</h1><p class="lead">{e["lead"]}</p>', s, "hero")
        prose = (f'<p>{a(*e["who"])}</p><h2>{u["glance"]}</h2><dl class="aeo-facts">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in e["glance"]) + f'</dl>{e["body"]}\n<h2>{u["faq"]}</h2><div class="faq">'
                 + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(t)}</p></details>" for q, t in e["faq"]) + f'</div><p class="note">{u["note"]}</p>\n<h2>{u["nxt"]}</h2><ul>'
                 + "".join(f'<li><a href="{p}.html">{esc(t)}</a></li>' for p, t in e["nxt"]) + f'</ul><p class="muted" style="margin-top:28px"><time datetime="{self.day}">{u["updated"]}{e["date"]}</time></p>'
                 f'<h2>{u["src"]}</h2><p class="muted">{u["src_p"]}</p><ul>' + "".join(f'<li><a href="{h}" target="_blank" rel="noopener">{esc(t)}</a></li>' for h, t in e["sources"]) + "</ul>")
        s = self.sub1(r'(?<=<div class="prose rv">).*?(?=</div>\s*<aside)', prose, s, "article")
        aside = re.search(r"<aside.*?</aside>", self.read(f"{pre}{e['aside_from']}.html"), re.S); self.must(aside, "aside not found")
        s = self.sub1(r"<aside.*?</aside>", re.sub(r'\?text=[^"]*', "?text=" + urllib.parse.quote(u["wa"] + e["h1"], safe=""), aside[0]), s, "aside")
        for cls, css in CSS.items():
            if f'class="{cls}"' in s and f".{cls}{{" not in s: s = s.replace("</head>", css + "</head>", 1)
        if 'id="instalments"' in s and "#instalments+p" not in s:  # five columns have to fit a phone
            s = s.replace("</head>", "<style>#instalments+p+.table-wrap :is(th,td){padding:12px 3px}</style></head>", 1)
        self.write(f"{pre}{slug}.html", s)

    def register(self, slug, llms_after, llms):
        """Sitemap rows for both languages, and one line per language in llms.txt."""
        s = self.read("sitemap.xml")
        if f"/{slug}.html" not in s:
            rows = re.findall(rf"<url><loc>[^<]*/{TPL}\.html</loc>.*?</url>", s, re.S); self.must(len(rows) == 2, "sitemap: template rows not found")
            self.write("sitemap.xml", s.replace(rows[1], rows[1] + "\n" + "\n".join(re.sub(r"<lastmod>.*?</lastmod>", f"<lastmod>{self.day}</lastmod>", r.replace(TPL, slug)) for r in rows)))
        s = self.read("llms.txt")
        if f"/{slug}.html" not in s:
            line = next((l for l in s.splitlines() if f"/en/{llms_after}.html" in l), None); self.must(line, "llms.txt: anchor line not found")
            self.write("llms.txt", s.replace(line, line + "\n" + "\n".join(f"- [{t}]({SITE}{pre}{slug}.html): {d}" for pre, t, d in llms), 1))

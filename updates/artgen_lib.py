#!/usr/bin/env python3
"""Shared article builder used by the 2026-12-02i+ article scripts.
Running this file directly does nothing (the deploy loop runs every .py)."""
import html, json, os, re, sys, urllib.parse
BASE = "https://enhanceddentalclinic.com/"
TPL = "toothache-at-night"
DATE = "2026-12-02"
root = "public"
def esc(s):
    return html.escape(s, quote=True)
UI = {
 "en": {"home": "Home", "faq": "Common questions", "updated": "Last updated: 2 December 2026", "read_next": "Read next",
        "note": "This article is general information and not a substitute for an examination. If unsure, contact us.",
        "wa": "Hello, I'd like to book an appointment (via website) – ",
        "src_h": "Sources and further reading", "lang": "en", "prefix": "en/"},
 "ar": {"home": "الرئيسية", "faq": "أسئلة شائعة", "updated": "آخر تحديث: 2 ديسمبر 2026", "read_next": "اقرأ كمان",
        "note": "الصفحة دي معلومات عامة ومش بديل عن الكشف. لو مش متأكد، كلّمنا.",
        "wa": "أهلاً، عايز أحجز ميعاد (من الموقع) – ",
        "src_h": "مصادر للقراءة", "lang": "ar", "prefix": ""},
}

def build(slug, lang, a, parent):
    u = UI[lang]
    tpl_path = os.path.join(root, u["prefix"], TPL + ".html")
    s = open(tpl_path, encoding="utf-8").read()
    url = BASE + u["prefix"] + slug + ".html"
    parent_url = BASE + u["prefix"] + parent + ".html"
    home_url = BASE + ("en/" if lang == "en" else "")
    # old values from template
    old_title = re.search(r"<title>(.*?)</title>", s, re.S).group(1)
    old_desc = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
    old_h1 = re.search(r'<h1 class="display h1">(.*?)</h1>', s, re.S).group(1)
    s = s.replace(old_title, esc(a["seo_title"]))
    s = s.replace('content="' + old_desc + '"', 'content="' + esc(a["desc"]) + '"')
    # all slug references (canonical, hreflang, og:url, lang switch, schema urls)
    s = s.replace(TPL + ".html", slug + ".html")
    # breadcrumb nav
    s = re.sub(r'<nav class="crumbs".*?</nav>',
        '<nav class="crumbs" aria-label="Breadcrumb" style="margin-bottom:28px"><a href="index.html">%s</a> <span>/</span> <a href="%s.html">%s</a> <span>/</span> <span aria-current="page">%s</span></nav>'
        % (u["home"], parent, esc(a["parent_name"]), esc(a["title"])), s, count=1, flags=re.S)
    s = re.sub(r'<h1 class="display h1">.*?</h1>', '<h1 class="display h1">%s</h1>' % esc(a["title"]), s, count=1, flags=re.S)
    s = re.sub(r'<p class="lead">.*?</p>', '<p class="lead">%s</p>' % esc(a["lead"]), s, count=1, flags=re.S)
    # prose body
    faq_html = "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(ans)) for q, ans in a["faqs"])
    rn = "".join('<li><a href="%s">%s</a></li>' % (h, esc(t)) for h, t in a["read_next"])
    src = "".join('<li><a href="%s" target="_blank" rel="noopener">%s</a></li>' % (h, esc(t)) for h, t in a["sources"])
    src_note = re.search(r'<h2>[^<]*</h2><p class="muted">([^<]*)</p><ul><li><a href="https://www.nhs', s).group(1)
    prose = ('<div class="prose rv">' + a["body"] +
             '<h2>%s</h2><div class="faq">%s</div><p class="note">%s</p>\n' % (u["faq"], faq_html, esc(u["note"])) +
             '<h2>%s</h2><ul>%s</ul>' % (u["read_next"], rn) +
             '<p><a href="%s.html" style="color:var(--gold)">%s</a></p>' % (parent, esc(a["more"])) +
             '<p class="muted" style="margin-top:28px"><time datetime="%s">%s</time></p>' % (DATE, u["updated"]) +
             '<h2>%s</h2><p class="muted">%s</p><ul>%s</ul></div>' % (u["src_h"], src_note, src))
    s = re.sub(r'<div class="prose rv">.*?</ul></div>\s*(?=<aside)', lambda m: prose + "\n", s, count=1, flags=re.S)
    # image alt + whatsapp prefill
    s = re.sub(r'alt="%s"' % re.escape(old_h1), 'alt="%s"' % esc(a["title"]), s)
    s = re.sub(r'(wa\.me/201033522085\?text=)[^"]*(" target="_blank" rel="noopener"><svg[^>]*>.*?</svg>[^<]*</a><p>)',
               lambda m: m.group(1) + urllib.parse.quote(u["wa"] + a["title"], safe="") + m.group(2), s, count=1, flags=re.S)
    # JSON-LD: replace Article, FAQPage, BreadcrumbList blocks
    def ld(obj):
        return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"
    org = {"@type": "Organization", "name": "Enhanced Dental Clinic", "url": BASE}
    article = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["desc"],
               "inLanguage": lang, "datePublished": DATE, "dateModified": DATE, "mainEntityOfPage": url,
               "image": BASE + "assets/img/%s.jpg" % a["img"],
               "publisher": dict(org, logo={"@type": "ImageObject", "url": BASE + "assets/img/logo-square.png", "width": 600, "height": 600}),
               "author": org, "citation": [h for h, _ in a["sources"]]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in a["faqs"]]}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": u["home"], "item": home_url},
        {"@type": "ListItem", "position": 2, "name": a["parent_name"], "item": parent_url},
        {"@type": "ListItem", "position": 3, "name": a["title"], "item": url}]}
    blocks = {"Article": ld(article), "FAQPage": ld(faq), "BreadcrumbList": ld(bc)}
    def repl(m):
        body = m.group(1)
        t = re.search(r'"@type":\s*"(\w+)"', body).group(1)
        return blocks.get(t, m.group(0))
    s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', repl, s, flags=re.S)
    assert slug + ".html" in s and esc(a["title"]) in s
    open(os.path.join(root, u["prefix"], slug + ".html"), "w", encoding="utf-8").write(s)


def link_from(page, href, title):
    p = os.path.join(root, page)
    if not os.path.exists(p):
        return
    s = open(p, encoding="utf-8").read()
    if 'href="%s"' % href in s:
        return
    new, n = re.subn(r'(<h2>(?:Read next|اقرأ كمان)</h2><ul>)', lambda m: m.group(1) + '<li><a href="%s">%s</a></li>' % (href, esc(title)), s, count=1)
    if not n:
        # no Read-next list: add a gold link before the "last updated" line
        new, n = re.subn(r'(<p class="muted" style="margin-top:28px"><time)', lambda m: '<p><a href="%s" style="color:var(--gold)">%s</a></p>' % (href, esc(title)) + m.group(1), s, count=1)
    if n:
        open(p, "w", encoding="utf-8").write(new)

def run(r, articles, links):
    global root
    root = r
    for slug, art in articles.items():
        for lang in ("ar", "en"):
            build(slug, lang, art[lang], art["parent"])
    for page_slug, slug in links:
        for lang, prefix in (("ar", ""), ("en", "en/")):
            link_from(prefix + page_slug + ".html", slug + ".html", articles[slug][lang]["title"])
    sm_path = os.path.join(root, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()
    add = ""
    for slug in articles:
        for loc in (BASE + slug + ".html", BASE + "en/" + slug + ".html"):
            if "<loc>%s</loc>" % loc in sm:
                continue
            add += ('<url><loc>%s</loc><lastmod>%s</lastmod><xhtml:link rel="alternate" hreflang="ar" href="%s%s.html"/>'
                    '<xhtml:link rel="alternate" hreflang="en" href="%sen/%s.html"/></url>\n') % (loc, DATE, BASE, slug, BASE, slug)
    if add:
        open(sm_path, "w", encoding="utf-8").write(sm.replace("</urlset>", add + "</urlset>"))

if __name__ == "__main__":
    pass

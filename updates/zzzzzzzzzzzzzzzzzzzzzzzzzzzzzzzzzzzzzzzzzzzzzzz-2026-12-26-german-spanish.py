"""26 Dec 2026, asked by the owner: German (/de/) and Spanish (/es/) versions of the core pages.
Later the same day the owner added Russian (/ru/) and Hindi (/hi/, "Indian"), with amounts in US dollars beside the EGP price.
Arabic stays the default (x-default) and English the second language. The language picker in the
header and the Chinese pages come from the language-menu-chinese script, which runs last. Text lives in updates/lang-pages/{de,es,ru,hi}.py. Prices there must be
changed together with the Arabic and English price pages.
Analytics loads on these pages only after consent and the Meta pixel is not used. No before/after photos.
Idempotent; stops the build on a missing anchor."""
import sys, re, json, html, pathlib, urllib.parse
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "lang-pages"))
import de, es, ru, hi

root = pathlib.Path(sys.argv[1])
SITE = "https://enhanceddentalclinic.com/"
DAY, RATES = "2026-12-26", {"EUR": 58, "USD": 54}  # Egyptian Customs Authority, 23 Dec 2026
GMAPS = "https://maps.google.com/?cid=12606563790575655761"
WA = "https://wa.me/201033522085?text="
# page key -> existing Arabic/English file
PAIR = dict(home="index", treatments="treatments", implants="dental-implants", veneers="veneers", crowns="dental-crowns",
            whitening="teeth-whitening", rootcanal="root-canal-treatment", prices="dental-prices",
            visit="dental-care-for-visitors-to-egypt", clinic="about", contact="contact")
ENQ = dict(home="", treatments="", implants="dental implants", veneers="veneers", crowns="dental crowns", whitening="teeth whitening",
           rootcanal="root canal treatment", prices="prices", visit="planning a dental trip", clinic="", contact="", privacy="")
TX = ["implants", "veneers", "crowns", "whitening", "rootcanal"]
PROC = dict(implants="Dental implant", veneers="Dental veneers", crowns="Dental crown", whitening="Teeth whitening", rootcanal="Root canal treatment")
LANGS = {"de": de, "es": es, "ru": ru, "hi": hi}
for _m in LANGS.values():
    for _p in _m.PAGES: _p.setdefault("faq", []); _p.setdefault("nxt", []); _p.setdefault("body", [])
SLUG = {l: {p["key"]: p["slug"] for p in m.PAGES} for l, m in LANGS.items()}
changed = 0

def must(ok, msg):
    if not ok: raise SystemExit("german-spanish: " + msg)

def write(p, s):
    global changed
    if not p.exists() or p.read_text(encoding="utf-8") != s:
        p.parent.mkdir(exist_ok=True); p.write_text(s, encoding="utf-8"); changed += 1

def path(l, key):
    s = SLUG[l][key]
    return f"{l}/" if s == "index" else f"{l}/{s}.html"
def pair(key, l):
    pre = "en/" if l == "en" else ""
    return pre if PAIR[key] == "index" else f"{pre}{PAIR[key]}.html"
def alts(key):
    return [("ar", pair(key, "ar")), ("en", pair(key, "en")), *[(l, path(l, key)) for l in LANGS]]
def attr(t): return html.escape(re.sub(r"<[^>]+>", "", t), quote=True)

src = (root / "en/index.html").read_text(encoding="utf-8")
def grab(pat):
    m = re.search(pat, src, re.S); must(m, "homepage anchor missing: " + pat[:50]); return m[1]
GA = grab(r"(<script>window\.dataLayer=.*?</script>)")
GTM = grab(r"googletagmanager\.com/gtm\.js\?id=(GTM-[A-Z0-9]+)")
WA_SVG = grab(r'href="https://wa\.me/[^>]*>(<svg.*?</svg>)')
ARROW = grab(r'<span class="arrow">(<svg.*?</svg>)')
TEL_SVG = grab(r'<a class="btn btn-line" href="tel:[^>]*>(<svg.*?</svg>)')
HERO = grab(r'(<div class="hero-media">.*?</div>)')
RATING = grab(r"<strong>(\d+)</strong>Google reviews")
CLINIC = json.loads(re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": \["Dentist", "MedicalClinic"\].*?)</script>',
                              (root / "en/veneers.html").read_text(encoding="utf-8"), re.S)[1])

CSS = """<style>picture{display:contents}.aeo-facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px 32px;margin:18px 0 8px;padding:24px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}.aeo-facts dt{font:400 11px/1.4 var(--f-body-lat);letter-spacing:.22em;text-transform:uppercase;color:var(--faint)}.aeo-facts dd{margin:6px 0 0;color:var(--cream)}
.h1{font-size:clamp(38px,6vw,92px)}.page-hero .display{max-width:20ch;hyphens:manual;overflow-wrap:break-word}.hero h1{max-width:14ch}
.tbl{overflow-x:auto;margin:0 0 22px}.tbl table{width:100%;border-collapse:collapse;font-size:15px;line-height:1.5}.tbl th,.tbl td{text-align:start;vertical-align:top;padding:12px 14px 12px 0;border-bottom:1px solid var(--line)}.tbl th{color:var(--gold);font-weight:400}.tbl small{display:block;color:var(--muted);font-size:14px}
.tx-row h3,.docs h3{hyphens:auto;overflow-wrap:anywhere;min-width:0}@media(max-width:520px){.tx-row h3{font-size:26px}}
.rate{font-size:.9em;color:var(--muted)}.nav .lang+.lang{margin-inline-start:-10px}.nav{gap:clamp(12px,1.7vw,30px)}.nav a{letter-spacing:.14em}.trip{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:32px clamp(24px,4vw,56px)}.trip h3{font:400 26px/1.25 var(--f-display-lat);margin:10px 0 12px}.trip div{border-top:1px solid var(--line);padding-top:22px}.trip p{color:var(--muted);margin:0}.trip .k{color:var(--gold);font-size:14px}
.docs{border-top:1px solid var(--line);margin:0 0 20px}.docs>div{padding:20px 0;border-bottom:1px solid var(--line)}.docs h3{font:400 24px/1.3 var(--f-display-lat);margin:0 0 6px}.docs p{margin:0;color:var(--muted)}
.langrow{display:flex;gap:26px;flex-wrap:wrap}.consent-bar{position:fixed;z-index:60;inset-inline:0;bottom:0;background:#0E0B09;border-top:1px solid var(--gold-deep);padding:18px var(--gutter)}.consent-bar[hidden]{display:none}.consent-bar>div{max-width:var(--max);margin:auto;display:flex;gap:16px 32px;align-items:center;justify-content:space-between}.consent-bar p{margin:0;font-size:15px;line-height:1.5;max-width:75ch}.consent-bar .b{display:flex;gap:12px}.consent-bar button{font:400 15px/1 var(--f-body-lat);min-height:44px;min-width:120px;border:1px solid var(--gold);background:none;color:var(--cream);cursor:pointer;padding:0 18px}.consent-bar button:hover{background:var(--gold);color:var(--ink)}.linkbtn{background:none;border:0;padding:0;font:inherit;color:inherit;cursor:pointer;text-decoration:underline;text-underline-offset:4px}
@media(max-width:860px){.trip{grid-template-columns:1fr}.consent-bar>div{flex-direction:column;align-items:stretch}.consent-bar .b button{flex:1}}@media(max-width:720px){.aeo-facts{grid-template-columns:1fr}}</style>"""

CONSENT_JS = """<script>(function(){var K='edc-consent',b=document.querySelector('.consent-bar'),L=0,v=null;
function load(){if(L)return;L=1;var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtm.js?id=%s';document.head.appendChild(s)}
try{v=localStorage.getItem(K)}catch(e){}
if(v==='yes')load();else if(v!=='no')b.hidden=false;
b.addEventListener('click',function(e){var c=e.target.getAttribute('data-c');if(!c)return;try{localStorage.setItem(K,c)}catch(x){}b.hidden=true;if(c==='yes')load();else if(L)location.reload()});
document.querySelector('[data-consent]').addEventListener('click',function(){b.hidden=false;b.querySelector('button').focus()})})();</script>""" % GTM

def build(l):
    m = LANGS[l]; U = m.UI; P = {p["key"]: p for p in m.PAGES}
    num = lambda n: f"{n:,}".replace(",", U["sep"])
    ccy, frm, after = U.get("cur", "EUR"), U["from_"], U.get("from_after")
    def conv(v):
        t = "–".join(num(round(i / RATES[ccy])) for i in v)
        return U["about"] + "\u00a0" + (t + "\u00a0€" if ccy == "EUR" else "$" + t)
    def money(x):
        only = x.startswith("="); x = x.lstrip("="); v = [int(i) for i in x.split("-")]
        egp = "–".join(num(i) for i in v) + "\u00a0EGP"
        return egp if only else f"{egp} ({conv(v)})"
    def href(t):
        if t in SLUG[l]: return "./" if SLUG[l][t] == "index" else SLUG[l][t] + ".html"
        return t
    def link(mm):
        t, h = mm[1], href(mm[2])
        ext = ' target="_blank" rel="noopener"' if h.startswith("http") else ""
        return f'<a href="{html.escape(h, quote=True)}"{ext} style="color:var(--gold)">{t}</a>'
    def T(t):  # inline markup
        t = t.replace("&", "&amp;") if "&amp;" not in t else t
        # a "from" price stays "from" in the converted amount too (owner's rule, 26 Dec)
        if after: t = re.sub(rf"\[\[(\d+)\]\] {frm}(?=\W|$)", lambda k: f"{money('=' + k[1])} {frm} ({conv([int(k[1])])} {frm})", t)
        else: t = re.sub(rf"\b{frm} \[\[(\d+)\]\]", lambda k: f"{frm} {money('=' + k[1])} ({frm} {conv([int(k[1])])})", t)
        t = re.sub(r"\[\[([=\d-]+)\]\]", lambda k: money(k[1]), t)
        t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, t)
        return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    plain = lambda t: html.unescape(re.sub(r"<[^>]+>", "", T(t))).replace("\u00ad", "")
    cell = lambda t: re.sub(r" (\((?:%s )?%s[^)]*\))" % (frm, re.escape(U["about"])), r"<small>\1</small>", T(t))
    def block(b):
        k = b[0]
        if k in ("h2", "p"): return f"<{k}>{T(b[1])}</{k}>"
        if k in ("ul", "ol"): return f"<{k}>" + "".join(f"<li>{T(i)}</li>" for i in b[1]) + f"</{k}>"
        if k == "rate": return f'<p class="rate">{U["rate"]}</p>'
        if k == "table": return ('<div class="tbl"><table><thead><tr>' + "".join(f'<th scope="col">{T(i)}</th>' for i in b[1]) + "</tr></thead><tbody>"
                                 + "".join("<tr>" + "".join(f"<td>{cell(i)}</td>" for i in r) + "</tr>" for r in b[2]) + "</tbody></table></div>")
        if k == "doctors": return '<div class="docs">' + "".join(f"<div><h3>{n}</h3><p>{T(t)}</p></div>" for n, t in b[1]) + "</div>"
        must(False, "unknown block " + k)
    def pic(n, alt, cls=""):
        from_jpg = root / f"assets/img/{n}.jpg"; must(from_jpg.exists(), "image missing " + n)
        w, h = SIZE[n]
        return (f'<picture><source type="image/webp" srcset="../assets/img/{n}-480.webp 480w, ../assets/img/{n}.webp {w}w" sizes="(max-width: 860px) 90vw, 33vw">'
                f'<img src="../assets/img/{n}.jpg" alt="{attr(alt)}" loading="lazy" decoding="async" width="{w}" height="{h}"></picture>')
    def wa(key):
        q = P[key]["crumb"] if ENQ[key] else ""
        t = U["hello"] + (U["topic"].format(q) if q else "") + U["dates"]
        return WA + urllib.parse.quote(t)
    def btn(key): return f'<a class="btn btn-gold" href="{wa(key)}" target="_blank" rel="noopener">{WA_SVG}{U["cta"]}</a>'
    TEL = '<a href="tel:+201033522085" style="color:var(--gold)">+20 10 33522085</a>'
    def faq(p): return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{T(a)}</p></details>" for q, a in p["faq"]) + "</div>"
    def rows(keys, start=1):
        return '<div class="tx-list">' + "".join(
            f'<a class="tx-row rv" href="{href(k)}"><span class="n">{i:02d}</span>\n<h3>{P[k]["crumb"]}</h3><p>{T(P[k]["card"])}</p><span class="arrow">{ARROW}</span></a>'
            for i, k in enumerate(keys, start)) + "</div>"

    for p in m.PAGES:
        key = p["key"]; url = SITE + path(l, key)
        lds = []
        if key == "home":
            home_extra = "".join(f"<p>{x}</p>" for x in p["story"])
            meta = "".join(f"<div><strong>{RATING if a.isdigit() else a}</strong>{b}</div>" for a, b in p["meta"])
            hero = re.sub(r'alt="[^"]*"', f'alt="{attr(P["clinic"]["alt"])}"', HERO, count=1)
            trip = "".join(f'<div class="rv"><span class="k">{a}</span><h3>{b}</h3><p>{T(c)}</p></div>' for a, b, c in p["trip"])
            main = f'''<section class="hero">{hero}<span class="hero-rule" aria-hidden="true"></span>
<div class="wrap" style="width:100%"><div class="hero-inner"><h1 class="display h1 enter d1 gold-text"><span class="eyebrow hero-label" style="display:flex;margin:0 0 18px">Enhanced Dental Clinic</span> {p["h1"]}</h1>
<p class="lead enter d3">{T(p["lead"])}</p><div class="enter d4"><div class="ctas">{btn(key)}<a class="btn btn-text" href="{href("visit")}">{p["explore"]}</a></div></div>
<div class="hero-meta enter d5">{meta}</div></div></div></section>
<section class="section"><div class="wrap statement"><div class="rv"></div><div class="rv"><p class="quote">{p["quote"]}</p><div class="side" style="margin-top:34px">{home_extra}<p class="sig" lang="en">Dr. Ahmed Nasser</p></div></div></div></section>
<section class="section raised"><div class="wrap"><div class="sec-head"><div><h2 class="display h2">{p["tx_h"]}</h2></div><p class="lead">{p["tx_lead"]}</p></div>{rows(TX)}<p style="margin-top:44px"><a class="btn btn-text" href="{href("treatments")}">{U["all_tx"]}</a></p></div></section>
<section class="section"><div class="wrap"><div class="sec-head"><div><h2 class="display h2">{p["trip_h"]}</h2></div><p class="lead">{p["trip_lead"]}</p></div><div class="trip">{trip}</div><p style="margin-top:44px"><a class="btn btn-text" href="{href("visit")}">{U["more"]}</a></p></div></section>
<section class="section raised"><div class="wrap"><div class="sec-head"><div><h2 class="display h2">{U["faq_h"]}</h2></div></div>{faq(p)}</div></section>'''
        else:
            crumb = f'<nav class="crumbs" aria-label="{U["crumbs"]}" style="margin-bottom:28px"><a href="./">{U["home"]}</a> <span>/</span> '
            trail = [(U["home"], SITE + f"{l}/")]
            if key in TX:
                crumb += f'<a href="{href("treatments")}">{P["treatments"]["crumb"]}</a> <span>/</span> '
                trail.append((P["treatments"]["crumb"], SITE + path(l, "treatments")))
            trail.append((p["crumb"], url))
            crumb += f'<span aria-current="page">{p["crumb"]}</span></nav>'
            lds.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(trail, 1)]})
            main = f'<section class="page-hero"><div class="wrap">{crumb}<p class="eyebrow" style="margin:0 0 18px">{U["eyebrow"]}</p><h1 class="display h1">{p["h1"]}</h1><p class="lead">{T(p["lead"])}</p></div></section>'
            if key == "treatments":
                more = "".join(f'<div><h3><a href="../en/{f}.html" hreflang="en">{n}</a></h3><p>{T(t)}</p></div>' for f, n, t in p["more"])
                main += (f'<section class="section"><div class="wrap"><h2 data-sr-h2 style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0)">{U["tx"]}</h2>{rows(TX)}</div></section>'
                         f'<section class="section raised"><div class="wrap"><div class="sec-head"><div><h2 class="display h2">{p["more_h"]}</h2></div><p class="lead">{p["more_lead"]}</p></div><div class="docs">{more}</div><p class="rate">{U["rate"]}</p></div></section>')
            else:
                body = f'<p class="lead" style="margin:0 0 28px;color:var(--gold)">{U["who"]} {p["doctor"]}</p>' if p.get("doctor") else ""
                if p.get("facts"): body += (f'<h2>{U["glance"]}</h2>' if key != "contact" else f'<h2>{U["contact"]}</h2>') + '<dl class="aeo-facts">' + "".join(f"<div><dt>{a}</dt><dd>{T(b)}</dd></div>" for a, b in p["facts"]) + "</dl>"
                body += "".join(block(b) for b in p["body"])
                if p["faq"]: body += f'<h2>{U["faq_h"]}</h2>' + faq(p)
                if key in ("visit", "contact"):  # address for a taxi or ride-app driver
                    dh, dp = U["driver"]
                    body += f'<div class="ml-driver"><h3>{dh}</h3><p>{dp}</p><p class="ar" lang="ar" dir="rtl">ويست جيت بيزنس هب (Westgate Business Hub)، الدور الثاني، عيادة 317، الحي الأول، مدينة 6 أكتوبر، الجيزة<br><span dir="ltr">010 33522085</span></p></div>'
                if key in TX or key == "visit": body += f'<p class="note">{U["note"]}</p>'
                if p["nxt"]: body += f'<h2>{U["next_h"]}</h2><ul>' + "".join(f'<li><a href="{href(k)}">{P[k]["crumb"]}</a></li>' for k in p["nxt"]) + "</ul>"
                body += f'<p class="muted" style="margin-top:28px"><time datetime="{DAY}">{U["updated"]}</time></p>'
                img = f'<div class="frame outlined">{pic(p["img"], p["alt"])}</div>' if p.get("img") else ""
                main += (f'<section class="section"><div class="wrap detail"><div class="prose rv">{body}</div>\n<aside class="aside rv">{img}<div class="box"><h3>{U["ready"]}</h3><p>{U["ready_p"]}</p>{btn(key)}<p>{U["prefer"]} {TEL}</p></div></aside></div></section>')
        if key != "privacy":
            main += f'''<section class="section cta"><div class="wrap rv"><h2 class="display h2">{U["close_h"]}</h2><p class="lead">{U["close_p"]}</p><div class="ctas">{btn(key)}<a class="btn btn-line" href="tel:+201033522085">{TEL_SVG}+20 10 33522085</a></div></div></section>'''
            page = {"@context": "https://schema.org", "@type": "MedicalWebPage", "url": url, "name": plain(p["h1"]), "description": p["desc"], "inLanguage": l, "dateModified": DAY,
                    "publisher": {"@id": SITE + "#clinic"}, "isPartOf": {"@id": SITE + "#website"}}
            if key in PROC: page["about"] = {"@type": "MedicalProcedure", "name": p["crumb"], "alternateName": PROC[key]}
            lds.append(page)
        if p["faq"]: lds.append({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": l, "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in p["faq"]]})
        lds.append(CLINIC)

        if p.get("noindex"):
            robots = '<meta name="robots" content="noindex, follow">\n'; alt = ""
            sw = [("ar", "عربي", "/"), ("en", "EN", "/en/")]
        else:
            robots = ""; a = alts(key)
            alt = "".join(f'<link rel="alternate" hreflang="{x}" href="{SITE}{y}">\n' for x, y in a) + f'<link rel="alternate" hreflang="x-default" href="{SITE}{a[0][1]}">\n'
            sw = [("ar", "عربي", "/" + pair(key, "ar")), ("en", "EN", "/" + pair(key, "en"))]
        cur = {"implants": "treatments", "veneers": "treatments", "crowns": "treatments", "whitening": "treatments", "rootcanal": "treatments"}.get(key, key)
        nav = lambda: "".join(f'<a href="{href(k)}"' + (' aria-current="page"' if k == cur else "") + f">{t}</a>" for k, t in U["nav"])
        lang2 = "".join(f'<a class="lang" href="{h}" hreflang="{x}" lang="{x}">{t}</a>' for x, t, h in sw[:2])
        lang3 = "".join(f'<a class="small" href="{h}" hreflang="{x}" lang="{x}">{ {"EN": "English"}.get(t, t) }</a>' for x, t, h in sw)
        others = [(x, LANGNAME[x], "/" + path(x, key)) for x in LANGS if x != l]
        foot_lang = " · ".join(f'<a href="{h}" hreflang="{x}" lang="{x}">{ {"EN": "English"}.get(t, t) }</a>' for x, t, h in sw + others)
        t, d = attr(p["title"]), attr(p["desc"])
        preload = '<link rel="preload" as="image" type="image/webp" imagesrcset="../assets/img/hero-800.webp 800w, ../assets/img/hero.webp 1500w" imagesizes="(max-width: 800px) 100vw, 60vw">\n' if key == "home" else ""
        s = f'''<!DOCTYPE html>
<html lang="{l}" dir="ltr">
<head>
{GA}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
{robots}<meta name="theme-color" content="#14100D">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Enhanced Dental Clinic">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:locale" content="{U["locale"]}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Enhanced Dental Clinic, Westgate Business Hub, 6th of October City">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{url}">
{alt}<link rel="icon" href="/favicon.ico?v=logo2" sizes="48x48">
<link rel="icon" href="/assets/img/favicon-192.png?v=logo2" type="image/png" sizes="192x192"><link rel="icon" href="/assets/img/favicon.svg?v=logo2" type="image/svg+xml"><link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png?v=logo2">
<link rel="preload" href="../assets/fonts/{U.get("font", "bodoni-moda-latin-400-normal")}.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/css/site.css">
{preload}{CSS}
''' + "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds) + f'''
</head>
<body>
<a class="skip" href="#main">{U["skip"]}</a>
<header class="site-header"><div class="wrap bar">
<a class="brand" href="./" aria-label="Enhanced Dental Clinic"><img src="../assets/img/logo-cream.png" alt="Enhanced Dental Clinic" width="183" height="48"></a>
<nav class="nav" aria-label="{U["main"]}">{nav()}{lang2}</nav>
<div class="head-cta"><a class="btn btn-gold" href="{wa(key)}" target="_blank" rel="noopener">WhatsApp</a>
<button class="menu-btn" aria-label="{U["menu"]}" aria-expanded="false" aria-controls="mnav"><span></span><span></span></button></div>
</div></header>
<div class="mobile-nav" id="mnav">{nav()}<div class="langrow">{lang3}</div></div>
<main id="main" class="page-fade">
{main}</main>
<footer class="site-footer"><div class="wrap">
<div class="foot-grid">
 <div><a class="brand" href="./"><img src="../assets/img/logo-cream.png" alt="Enhanced Dental Clinic" width="214" height="56" loading="lazy"></a><p class="foot-tag">{U["tag"]}</p></div>
 <div><h2 class="fh">{U["explore"]}</h2><ul>{"".join(f'<li><a href="{href(k)}">{x}</a></li>' for k, x in U["nav"])}</ul></div>
 <div><h2 class="fh">{U["tx"]}</h2><ul>{"".join(f'<li><a href="{href(k)}">{P[k]["crumb"]}</a></li>' for k in TX)}</ul></div>
 <div><h2 class="fh">{U["contact"]}</h2><ul><li>{U["addr"]}</li><li>{U["hours"]}</li><li><a href="tel:+201033522085">+20 10 33522085</a></li><li><a href="{wa(key)}" target="_blank" rel="noopener">WhatsApp</a> · <a href="https://www.instagram.com/enhancedclinic/" target="_blank" rel="noopener">Instagram</a></li><li><a href="{GMAPS}" target="_blank" rel="noopener">Google Maps</a></li><li>{foot_lang}</li></ul></div>
</div>
<div class="legal"><span>© <span data-year>2026</span> Enhanced Dental Clinic. {U["rights"]}</span><span><a href="{href("privacy")}">{U["privacy"]}</a> · <button type="button" class="linkbtn" data-consent>{U["cookies"]}</button></span></div>
</div></footer>
<nav class="actionbar" aria-label="{U["contact"]}"><a href="{wa(key)}" target="_blank" rel="noopener">{WA_SVG}WhatsApp</a><a href="tel:+201033522085">{TEL_SVG}{U["call"]}</a></nav>
<div class="consent-bar" role="region" aria-label="{U["cookies"]}" hidden><div><p>{U["consent"]} <a href="{href("privacy")}" style="color:var(--gold)">{U["privacy"]}</a></p><div class="b"><button type="button" data-c="no">{U["no"]}</button><button type="button" data-c="yes">{U["yes"]}</button></div></div></div>
<script src="../assets/js/site.js" defer></script>
{CONSENT_JS}
</body></html>
'''
        must("[[" not in s and "](" not in s and "24/7" not in s, f"{l}/{p['slug']}: markup left over")
        if p.get("noindex"): must("noindex" in s, "noindex")
        write(root / l / (p["slug"] + ".html"), s)

LANGNAME = {"de": "Deutsch", "es": "Español", "ru": "Русский", "hi": "हिन्दी"}
SIZE = {"clinic-reception": (1400, 1049), "clinic-treatment": (1400, 1050), "clinic-lounge": (1200, 1500), "arrival": (1100, 1375), "gbp-cover-reception": (1512, 2016),
        "dental-implant-model": (800, 1000), "root-canal-tooth-model": (800, 1000), "tx-root-canal": (1000, 1250)}
for f in (pathlib.Path(__file__).resolve().parent / "lang-pages/fonts").glob("*.woff2"):  # Cyrillic and Devanagari, SIL Open Font License
    t = root / "assets/fonts" / f.name
    if not t.exists(): t.write_bytes(f.read_bytes())
for l in LANGS: build(l)

# ---- Arabic and English pages: hreflang on the matching pages
FILE2KEY = {v: k for k, v in PAIR.items()}
for f in sorted(list(root.glob("*.html")) + list((root / "en").glob("*.html"))):
    s = o = f.read_text(encoding="utf-8")
    if '<div class="legal">' not in s: continue
    en = f.parent.name == "en"; key = FILE2KEY.get(f.stem)
    if key and 'hreflang="de" href="https' not in s:
        x = re.search(r'<link rel="alternate" hreflang="x-default"[^>]*>', s); must(x, f"{f}: x-default missing")
        s = s[:x.start()] + "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{path(l, key)}">\n' for l in LANGS) + s[x.start():]
    if s != o: write(f, s)

# ---- sitemap
p = root / "sitemap.xml"; s = p.read_text(encoding="utf-8")
if f"{SITE}de/" not in s:
    x = lambda l, u: f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{u}"/>'
    new = []
    for key in PAIR:
        for l in ("ar", "en"):
            loc = f"<loc>{SITE}{pair(key, l)}</loc>"; i = s.find(loc); must(i > 0, "sitemap row missing " + pair(key, l))
            j = s.index("</url>", i); s = s[:j] + "".join(x(k, path(k, key)) for k in LANGS) + s[j:]
        new += [f"<url><loc>{SITE}{path(l, key)}</loc><lastmod>{DAY}</lastmod>" + "".join(x(a, u) for a, u in alts(key)) + "</url>" for l in LANGS]
    write(p, s.replace("</urlset>", "\n".join(new) + "\n</urlset>"))

# ---- llms.txt
p = root / "llms.txt"; s = p.read_text(encoding="utf-8")
if "## Deutsch / Español / Русский / हिन्दी" not in s:
    s = s.rstrip("\n") + "\n\n## Deutsch / Español / Русский / हिन्दी\n\nCore pages are also published in German, Spanish, Russian and Hindi for visitors. The clinic replies on WhatsApp in these languages too; in the clinic the team speaks Arabic and English.\n\n"
    for l, m in LANGS.items():
        s += f"- {LANGNAME[l]}: " + " · ".join(f"{re.sub('<[^>]+>', '', q.get('crumb', 'Enhanced Dental Clinic'))}: {SITE}{path(l, q['key'])}" for q in m.PAGES if not q.get("noindex")) + "\n"
    write(p, s)

# ---- English visitor page: prices in euros/pounds/dollars, getting here, before flying home (facts already published on the UK and price pages)
p = root / "en/dental-care-for-visitors-to-egypt.html"; s = p.read_text(encoding="utf-8")
if "<!--visitor-plan-->" not in s:
    G = 'style="color:var(--gold)"'
    a = "<h2>Before you travel</h2>"; must(s.count(a) == 1, "visitor page: travel heading")
    s = s.replace(a, f'''<!--visitor-plan--><h2>How many trips to plan</h2>
<ul><li><strong>One trip</strong> covers a check-up, scaling, in-clinic whitening, fillings and most composite veneers.</li><li><strong>One trip with several visits</strong> is usual for E.max veneers (2 to 3 visits) and crowns (usually two). Ideally, allow 10 days to 2 weeks.</li><li><strong>Two trips</strong> are usual for <a href="dental-implants-egypt-international-patients.html" {G}>dental implants</a>: the final crown usually follows 3 to 6 months after the implant is placed.</li></ul>
<h2>Getting here</h2>
<ul><li><strong>Nearest airport:</strong> Sphinx International Airport (SPX), about 16 km from the clinic in a straight line. Cairo International Airport (CAI) is about 46 km away.</li><li><strong>Visa:</strong> check your own government's entry rules for Egypt before you book.</li></ul>
''' + a)
    a = "<h2>Prices</h2>"; must(s.count(a) == 1, "visitor page: prices heading")
    rows = [("Check-up with X-ray", 500, ""), ("Teeth whitening (in-clinic)", 3000, "from "), ("Composite veneer, per tooth", 2500, "from "), ("E.max veneer, per tooth", 5000, ""), ("Crown (German zirconia)", 5400, ""), ("Implant and crown, one tooth", 12500, "from ")]
    tb = "".join(f"<tr><td>{n}</td><td>{f}{e:,}</td><td>{f}about €{round(e/58)}</td><td>{f}about £{round(e/69)}</td><td>{f}about ${round(e/54)}</td></tr>" for n, e, f in rows)
    s = s.replace(a, a + f'\n<div style="overflow-x:auto"><table><thead><tr><th>Treatment</th><th>EGP</th><th>EUR</th><th>GBP</th><th>USD</th></tr></thead><tbody>{tb}</tbody></table></div>\n<p class="muted" style="font-size:.9em">Approximate, using EGP 58 to €1, EGP 69 to £1 and EGP 54 to $1 (Egyptian Customs Authority rates, 23 December 2026). You pay the Egyptian-pound price.</p>')
    a = "<h2>Finding us</h2>"; must(s.count(a) == 1, "visitor page: finding us heading")
    s = s.replace(a, '''<h2>Before you fly home</h2>
<ul><li>Ask for copies of your X-rays.</li><li>Ask for the materials used in writing, and for implants the system and size, so your dentist at home can follow up.</li><li>Ask how to look after your treatment, and which symptoms mean you should see a dentist straight away.</li></ul>
''' + a)
    s = s.replace("a specialist for your treatment", "a named dentist for your treatment")
    s, n = re.subn(r"Last updated: 1?\d+ December 2026", "Last updated: 26 December 2026", s, count=1); must(n == 1, "visitor page: date")
    s = re.sub(r'(<time datetime=")[\d-]+("[^>]*>Last updated: 26)', rf"\g<1>{DAY}\2", s)
    s = s.replace("</head>", "<style>.prose table{width:100%;border-collapse:collapse;font-size:15px;line-height:1.5;margin:0 0 20px}.prose th,.prose td{text-align:start;vertical-align:top;padding:12px 14px 12px 0;border-bottom:1px solid var(--line)}.prose th{color:var(--gold);font-weight:400}</style></head>", 1)
    write(p, s)
print(f"german-spanish: {changed} files changed")

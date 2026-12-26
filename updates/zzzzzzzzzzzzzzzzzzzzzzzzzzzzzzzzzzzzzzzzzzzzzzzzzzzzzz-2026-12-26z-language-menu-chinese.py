"""26 Dec 2026, owner: "Main stays Arabic and English then small drop down to choose German Spanish Chinese".
1. The language picker in the header of every page. Later the same day the owner asked for "the language picker first English then other languages",
   "elite and professional", with Russian and Hindi added, then "Arabic is primary", "English secondary", and small flags and initials in a smaller menu: one picker now holds every language and replaces the separate Arabic and English links.
2. /zh/: five pages in Simplified Chinese (home, treatments, whitening, prices, visit). The text is in updates/lang-pages/zh.py.
3. hreflang and sitemap entries between the Chinese pages and their Arabic, English, German and Spanish versions, and llms.txt.
German and Spanish pages come from the german-spanish script. This script must run after every script that creates pages.
Google Analytics loads on the Chinese pages only after the visitor agrees, as on the German and Spanish pages.
Prices are checked against the English price page: if a price changes there, the build stops here until PRICES and updates/lang-pages/zh.py match
(check de.py and es.py too). The review count is read from the English homepage. Idempotent."""
import sys, re, json, html, pathlib, importlib.util
from urllib.parse import quote

sys.dont_write_bytecode = True
root = pathlib.Path(sys.argv[1]); SRC = pathlib.Path(__file__).resolve().parent / "lang-pages"
SITE, DAY, WA = "https://enhanceddentalclinic.com", "2026-12-26", "201033522085"
MAPS = "https://maps.google.com/?cid=12606563790575655761"
FILES = dict(home="", treatments="treatments.html", whitening="teeth-whitening.html", prices="dental-prices.html", visit="dental-care-for-visitors-to-egypt.html")
# the picker order, owner, 26 Dec: "Arabic is primary", "English secondary", then the others (this replaced an earlier "first English")
MENU = (("ar", "ar", "AR", "العربية"), ("en", "en", "EN", "English"), ("de", "de", "DE", "Deutsch"), ("es", "es", "ES", "Español"), ("ru", "ru", "RU", "Русский"), ("zh", "zh-Hans", "ZH", "中文"), ("hi", "hi", "HI", "हिन्दी"))
RATE = {"EUR": 58, "USD": 54, "CNY": 8.06}
esc = html.escape


def must(ok, msg):
    if not ok: raise SystemExit("language-menu: " + msg)


def read(p): return (root / p).read_text(encoding="utf-8")


def write(p, s):
    f = root / p; f.parent.mkdir(parents=True, exist_ok=True)
    if not f.exists() or f.read_text(encoding="utf-8") != s: f.write_text(s, encoding="utf-8")


# ---------- facts shared with the English pages ----------
en_prices, en_home = read("en/dental-prices.html"), read("en/index.html")
plain = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", en_prices)))
for want in ("Check-up with X-ray EGP 500 ", "Scaling and polishing EGP 700–1,000 ", "(in-clinic) From EGP 3,000 ", "Tooth-coloured filling From EGP 1,500 per tooth", "Root canal treatment From EGP 3,000 ",
             "Composite from EGP 2,500 per tooth", "E.max EGP 5,000 per tooth", "EGP 3,400 (Korean)", "EGP 5,400 (German)", "EGP 6,000–25,000 for the implant", "Add EGP 6,500", "EGP 20,000–35,000 "):
    must(want in plain, f"the English price page no longer says {want.strip()!r}: update PRICES here and updates/lang-pages/*.py")
must("6,000 (Egyptian), 11,000 (Korean), 13,000 (Swiss ROOTT) and 25,000 (Swiss Straumann)" in en_home, "implant prices changed on the English homepage: update updates/lang-pages/*.py")
PRICES = [(500,), (700, 1000), (3000, None), (1500, None), (3000, None), (2500, None), (5000,), (3400,), (5400,), (6000, 25000), (6500,), (20000, 35000)]  # (x, None) = from x
m = re.search(r"<strong>(\d+)</strong>Google reviews", en_home); must(m, "review count not found on the English homepage"); REVIEWS = m[1]
svg = lambda pat, what: (re.search(pat, en_home, re.S) or must(False, what + " icon not found"))[0]
WA_SVG = svg(r'<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor">.*?</svg>', "WhatsApp")
TEL_SVG = svg(r'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.4">.*?</svg>', "phone")
ARROW = '<span class="arrow"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.2"><path d="M4 12h15M13 6l6 6-6 6"/></svg></span>'

# ---------- style and script, once ----------
CSS = """
/* languages 2026-12-26 */
.lang-more{position:relative;flex:none}
.lang-more summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:8px;height:46px;padding:0 4px;color:#D9CBB9;font:400 13px/1 "Jost","IBM Plex Sans Arabic",sans-serif;letter-spacing:.04em;white-space:nowrap;transition:color .3s}
.lang-more summary::-webkit-details-marker{display:none}
.lang-more summary:after{content:"";width:5px;height:5px;border:solid var(--gold);border-width:0 1px 1px 0;transform:translateY(-2px) rotate(45deg);transition:transform .35s var(--ease)}
.lang-more[open] summary:after{transform:translateY(1px) rotate(225deg)}
.lang-more summary:hover,.lang-more[open] summary{color:var(--gold-hi)}
.lang-more .c{font-size:11px;letter-spacing:.1em}
.lang-more .f{flex:none;width:16px;height:16px;border-radius:50%;background:center/cover no-repeat;filter:saturate(.82);box-shadow:0 0 0 1px rgba(213,181,131,.45)}
@FLAGS@
.lang-more ul{position:absolute;top:calc(100% + 12px);inset-inline-end:0;width:206px;margin:0;padding:6px 0;list-style:none;background:#0E0B09;border:1px solid rgba(213,181,131,.2);border-top-color:var(--gold);box-shadow:0 28px 60px -20px #000;z-index:60;animation:lang-in .3s var(--ease)}
@keyframes lang-in{from{opacity:0;transform:translateY(-6px)}}
.lang-more li{margin:0;padding:0}
.lang-more li a{position:relative;display:flex;align-items:center;gap:12px;min-height:42px;padding:0 18px;color:var(--cream);font:400 15px/1.3 "Jost","Jost Cyrillic","IBM Plex Sans Arabic","PingFang SC","Microsoft YaHei","Noto Sans SC","Nirmala UI","Kohinoor Devanagari","Noto Sans Devanagari",sans-serif!important;letter-spacing:0!important;text-transform:none!important;transition:background .25s,color .25s}
.lang-more li a:after{content:attr(data-code);margin-inline-start:auto;font:400 9px/1 "Jost",sans-serif;letter-spacing:.12em;color:var(--faint)}
.lang-more li a:hover,.lang-more li a:focus-visible{background:rgba(213,181,131,.09);color:var(--gold-hi)}
.lang-more li a[aria-current],.lang-more li a[aria-current]:after{color:var(--gold)}
.lang-more li a[aria-current]:before{content:"";position:absolute;inset-inline-start:0;top:11px;bottom:11px;width:2px;background:var(--gold)}
.lang-more a:focus-visible,.lang-more summary:focus-visible{outline:1px solid var(--gold);outline-offset:-1px}
@media (max-width:1100px){.lang-more ul{width:176px;top:calc(100% + 6px);padding:4px 0}.lang-more li a{min-height:40px;padding:0 14px;gap:10px;font-size:14px!important}.lang-more .f{width:14px;height:14px}.lang-more li a:after{font-size:8.5px}}
@media (max-width:420px){.lang-more summary .n{display:none}.lang-more ul{inset-inline-end:-6px}}
.head-cta:not(:has(.menu-btn)) .lang-more ul{inset-inline-end:0}
@media (min-width:421px){.lang-more summary .c{display:none}}
@media (prefers-reduced-motion:reduce){.lang-more ul{animation:none}}
@font-face{font-family:"Playfair Cyrillic";src:url(../fonts/playfair-display-cyrillic-400-normal.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Playfair Cyrillic";src:url(../fonts/playfair-display-cyrillic-400-italic.woff2) format("woff2");font-weight:400;font-style:italic;font-display:swap}
@font-face{font-family:"Jost Cyrillic";src:url(../fonts/jost-cyrillic-300-normal.woff2) format("woff2");font-weight:300;font-display:swap}
@font-face{font-family:"Jost Cyrillic";src:url(../fonts/jost-cyrillic-400-normal.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Jost Cyrillic";src:url(../fonts/jost-cyrillic-500-normal.woff2) format("woff2");font-weight:500;font-display:swap}
@font-face{font-family:"Tiro Hindi";src:url(../fonts/tiro-devanagari-hindi-devanagari-400-normal.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Mukta";src:url(../fonts/mukta-devanagari-400-normal.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Mukta";src:url(../fonts/mukta-devanagari-500-normal.woff2) format("woff2");font-weight:500;font-display:swap}
html[lang=ru]{--f-display-lat:"Bodoni Moda","Playfair Cyrillic",Georgia,serif;--f-body-lat:"Jost","Jost Cyrillic","Helvetica Neue",Arial,sans-serif}
html[lang=ru] .display{line-height:1.08}html[lang=ru] .btn{letter-spacing:.12em}html[lang=ru] .eyebrow{line-height:1.5}html[lang=ru] .actionbar a{letter-spacing:.1em}
html[lang=hi]{--f-display-lat:"Bodoni Moda","Tiro Hindi","Kohinoor Devanagari","Nirmala UI",serif;--f-body-lat:"Jost","Mukta","Kohinoor Devanagari","Nirmala UI",sans-serif}
html[lang=hi] body{font-weight:400}html[lang=hi] body *{letter-spacing:0!important;text-transform:none!important}
html[lang=hi] .display,html[lang=hi] h2,html[lang=hi] h3{line-height:1.32}html[lang=hi] .lat-accent,html[lang=hi] .foot-tag,html[lang=hi] .quote em{font-style:normal}
html[lang=hi] .eyebrow,html[lang=hi] .btn,html[lang=hi] .nav a,html[lang=hi] .actionbar a,html[lang=hi] .hero-meta div,html[lang=hi] .crumbs,html[lang=hi] .aeo-facts dt,html[lang=hi] .foot-grid h2.fh{font-size:15px;line-height:1.4}
html[lang=hi] .eyebrow.hero-label{font-size:19px}
html[lang|=zh]{--f-display-lat:"Bodoni Moda","Noto Serif SC","Source Han Serif SC","Songti SC","STSong","SimSun",serif;--f-body-lat:"Jost","PingFang SC","Microsoft YaHei","Noto Sans SC","Source Han Sans SC",sans-serif}
html[lang|=zh] .display,html[lang|=zh] h2,html[lang|=zh] h3{letter-spacing:.01em;line-height:1.3}
html[lang|=zh] .btn,html[lang|=zh] .nav a,html[lang|=zh] .actionbar a,html[lang|=zh] .hero-meta div,html[lang|=zh] .crumbs,html[lang|=zh] .cap,html[lang|=zh] .score span,html[lang|=zh] .reviews footer,html[lang|=zh] .foot-grid h2.fh{letter-spacing:.06em;font-size:14px}
html[lang|=zh] .h1{font-size:clamp(38px,5.6vw,84px)}html[lang|=zh] .h2{font-size:clamp(30px,3.6vw,52px)}html[lang|=zh] .foot-tag{font-style:normal}
.ml .page-hero .display{max-width:18ch}.ml .page-hero .ctas{margin-top:30px}
.ml .why h3{margin-top:0}
.ml-steps{list-style:none;margin:0;padding:0;counter-reset:m;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:34px}
.ml-steps li{counter-increment:m;border-top:1px solid var(--line);padding-top:24px}
.ml-steps li:before{content:counter(m);display:block;font:400 34px/1 var(--f-display-lat);color:var(--gold);margin-bottom:16px}
.ml-steps h3{font:400 24px/1.25 var(--f-display-lat);margin-bottom:10px}.ml-steps p{margin:0;color:var(--muted)}
.ml-lang{border:1px solid var(--line);background:rgba(213,181,131,.05);padding:24px 28px;color:var(--muted);max-width:820px;margin:0}
.ml-lang strong{display:block;color:var(--gold-hi);font-weight:400;font-size:1.12em;margin-bottom:4px}
.ml-tx{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:18px 64px;padding:40px 0;border-bottom:1px solid var(--line);scroll-margin-top:90px}
.ml-tx:first-child{border-top:1px solid var(--line)}
.ml-tx h2{font:400 clamp(27px,2.8vw,40px)/1.2 var(--f-display-lat)}.ml-tx p{margin:14px 0 0;color:var(--muted);max-width:46ch}
.ml-tx dl{margin:0;display:grid;grid-template-columns:auto minmax(0,1fr);gap:12px 26px;align-content:start}
.ml-tx dt{color:var(--gold);font-size:15px}.ml-tx dd{margin:0;color:#D8CCBD}
.ml-tx .btn-text{margin-top:22px;width:auto}
.ml-table{overflow-x:auto}.ml-table table{width:100%;border-collapse:collapse}
.ml-table th,.ml-table td{padding:15px 18px 15px 0;border-bottom:1px solid var(--line);text-align:start;vertical-align:top}
.ml-table thead th{color:var(--gold);font-weight:400;font-size:15px}.ml-table tbody th{font-weight:400;color:var(--cream)}.ml-table td{color:#D8CCBD;font-variant-numeric:tabular-nums}
.ml-prices td{white-space:nowrap}
.ml .prose h2{margin-top:52px}.ml .prose>h2:first-child{margin-top:0}
.ml-driver{background:var(--ivory);color:var(--ivory-ink);padding:28px;margin-top:26px}
.ml-driver p{margin:0 0 10px;color:var(--ivory-muted)}.ml-driver h3{font:400 24px/1.3 var(--f-display-lat);margin-bottom:6px}
.ml-driver .ar{font:500 23px/1.8 var(--f-body-ar);color:var(--ivory-ink);margin:0}
.ml-consent{position:fixed;z-index:55;inset-inline-start:20px;bottom:20px;max-width:430px;background:var(--ivory);color:var(--ivory-ink);padding:20px 22px;font-size:15px;line-height:1.55;box-shadow:0 24px 60px -16px #000}
.ml-consent p{margin:0 0 14px}.ml-consent div{display:flex;gap:10px}
.ml-consent button{flex:1;min-height:44px;background:transparent;border:1px solid var(--ivory-ink);color:var(--ivory-ink);font:400 15px/1 var(--f-body-lat);cursor:pointer}
.ml-consent button:hover{background:var(--ivory-ink);color:var(--ivory)}
.ml-consent[hidden]{display:none}
.ml-cookies{background:none;border:0;padding:0;color:var(--faint);font:inherit;cursor:pointer;text-decoration:underline;text-underline-offset:4px}
.ml .why h3,.ml .doc-row h3,.ml .tx-row h3,.ml .prose h2{line-height:1.28}
@media (min-width:1101px) and (max-width:1300px){.nav{gap:15px}.nav a{letter-spacing:.12em;white-space:nowrap}.head-cta .btn{padding:0 18px}}
@media (min-width:1101px) and (max-width:1160px){.nav{gap:11px}.nav a{letter-spacing:.09em}}
@media (max-width:1240px){html[lang=de] .nav,html[lang=es] .nav,html[lang=ru] .nav{display:none}html[lang=de] .menu-btn,html[lang=es] .menu-btn,html[lang=ru] .menu-btn{display:block}}
@media (max-width:1100px){.ml-steps{grid-template-columns:1fr 1fr}}
@media (max-width:860px){.ml .why > div:nth-child(n){padding-inline-start:0}.ml-tx{grid-template-columns:1fr}.ml-consent{inset-inline:0;bottom:calc(60px + env(safe-area-inset-bottom));max-width:none;padding:16px 20px}}
@media (max-width:600px){.ml-steps{grid-template-columns:1fr}.ml-lang{padding:20px}
.ml-stack thead{display:none}.ml-stack tr{display:block;padding:16px 0;border-bottom:1px solid var(--line)}.ml-stack th,.ml-stack td{display:block;border:0;padding:2px 0}.ml-stack tbody th{font-size:19px;color:var(--gold-hi)}
.ml-prices tr{display:grid;grid-template-columns:1.1fr 1fr 1.15fr;gap:2px 10px;padding:14px 0;border-bottom:1px solid var(--line)}.ml-prices th,.ml-prices td{border:0;padding:0;font-size:15px}.ml-prices tbody th,.ml-prices thead th:first-child{grid-column:1/-1}.ml-prices tbody th{font-size:17px}}
"""
JS = """
/* languages 2026-12-26: the language menu closes on a click outside it or Escape */
(function () {
  document.querySelectorAll('details.lang-more').forEach(function (d) {
    document.addEventListener('click', function (e) { if (d.open && !d.contains(e.target)) d.open = false; });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && d.open) { d.open = false; d.querySelector('summary').focus(); } });
  });
})();
"""
# small round flags (24x24 drawings), Egypt's for Arabic because the clinic is in Egypt
FLAGS = dict(
    EN='<path fill="#1d2f5e" d="M0 0h24v24H0z"/><path stroke="#fff" stroke-width="5" d="M0 0l24 24M24 0L0 24"/><path stroke="#b9202f" stroke-width="2" d="M0 0l24 24M24 0L0 24"/><path stroke="#fff" stroke-width="8" d="M12 0v24M0 12h24"/><path stroke="#b9202f" stroke-width="4.6" d="M12 0v24M0 12h24"/>',
    AR='<path fill="#b9202f" d="M0 0h24v8H0z"/><path fill="#fff" d="M0 8h24v8H0z"/><path fill="#111" d="M0 16h24v8H0z"/><path fill="#c39a3d" d="M12 9l1 1.2 2.6-.6-.8 4.2-1.8.2.6 1.2h-3.2l.6-1.2-1.8-.2-.8-4.2 2.6.6z"/>',
    DE='<path fill="#111" d="M0 0h24v8H0z"/><path fill="#c1272d" d="M0 8h24v8H0z"/><path fill="#e8b83a" d="M0 16h24v8H0z"/>',
    ES='<path fill="#b9202f" d="M0 0h24v24H0z"/><path fill="#e8b83a" d="M0 6h24v12H0z"/><path fill="#a34a24" d="M6 9h4v4.5a2 2 0 0 1-4 0z"/>',
    RU='<path fill="#fff" d="M0 0h24v8H0z"/><path fill="#274b9c" d="M0 8h24v8H0z"/><path fill="#c1272d" d="M0 16h24v8H0z"/>',
    ZH='<path fill="#c1272d" d="M0 0h24v24H0z"/><path fill="#f0c944" d="M9 5.5l1.6 4.4 4.7.2-3.7 2.9 1.3 4.5L9 14.900l-3.900 2.600 1.300-4.500-3.700-2.900 4.700-.2z"/><circle fill="#f0c944" cx="17" cy="6.500" r="1.100"/><circle fill="#f0c944" cx="19" cy="10" r="1.100"/><circle fill="#f0c944" cx="19" cy="14" r="1.100"/><circle fill="#f0c944" cx="17" cy="17.500" r="1.100"/>',
    HI='<path fill="#e8913a" d="M0 0h24v8H0z"/><path fill="#fff" d="M0 8h24v8H0z"/><path fill="#1f7a3d" d="M0 16h24v8H0z"/><circle cx="12" cy="12" r="2.700" fill="none" stroke="#1d2f7a" stroke-width="1"/><circle cx="12" cy="12" r=".8" fill="#1d2f7a"/>')
CSS = CSS.replace("@FLAGS@", "\n".join(f'.lang-more .f-{k}{{background-image:url("data:image/svg+xml,' + quote(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">{v}</svg>', safe=" =/:'") + '")}' for k, v in FLAGS.items()))
for path, add in (("assets/css/site.css", CSS), ("assets/js/site.js", JS)):
    s = read(path)
    if "languages 2026-12-26" not in s: write(path, s.rstrip("\n") + "\n" + add)

# ---------- existing pages: menu and hreflang ----------
OTHERS = ("de", "es", "ru", "hi")
SLUGS = dict(home=("", "", "", ""), treatments=("behandlungen", "tratamientos", "uslugi", "treatments"), whitening=("bleaching", "blanqueamiento-dental", "otbelivanie", "teeth-whitening"),
             prices=("preise", "precios", "tseny", "prices"), visit=("zahnbehandlung-in-aegypten", "turismo-dental-egipto", "lechenie-zubov-v-egipte", "dental-treatment-in-egypt"))


def versions(name):  # every language version of a page that also exists in Chinese
    f = FILES[name]
    return [("ar", f), ("en", "en/" + f), *[(c, f"{c}/" + (x and x + ".html")) for c, x in zip(OTHERS, SLUGS[name])], ("zh-Hans", "zh/" + f)]


def targets(s):
    """Where each language leads: the same page if it exists in that language, else that language's homepage."""
    alt = dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="' + re.escape(SITE) + r'(/[^"]*)"', s))
    for h, hl in re.findall(r'<a class="lang" href="([^"]+)" hreflang="(ar|en)"', s): alt.setdefault(hl, h)
    return [(alt.get(hl, "/" if c == "ar" else f"/{c}/"), hl, code, n) for c, hl, code, n in MENU]


def link(t, current):
    h, hl, code, n = t
    return f'<a href="{h}" lang="{hl}" hreflang="{hl}" data-code="{code}"' + (' aria-current="true"' if hl == current else "") + f'><span class="f f-{code}" aria-hidden="true"></span>{n}</a>'


def menu(s, current):
    label = {"ar": "اختيار اللغة", "de": "Sprache wählen", "es": "Elegir idioma", "ru": "Выбрать язык", "hi": "भाषा चुनें", "zh-Hans": "选择语言"}.get(current, "Choose language")
    ts = targets(s); code, name = next((t[2], t[3]) for t in ts if t[1] == current)
    return (f'<details class="lang-more"><summary aria-label="{label}: {name}"><span class="f f-{code}" aria-hidden="true"></span><span class="n">{name}</span><span class="c">{code}</span></summary><ul>'
            + "".join(f"<li>{link(t, current)}</li>" for t in ts) + "</ul></details>")


for name in FILES:
    for hl, p in versions(name)[:-1]:
        p = p + "index.html" if p == "" or p.endswith("/") else p
        s = read(p)
        if 'hreflang="zh-Hans" href="https' in s: continue
        anchor = '<link rel="alternate" hreflang="x-default"'; must(s.count(anchor) == 1, f"{p}: x-default link not found")
        write(p, s.replace(anchor, f'<link rel="alternate" hreflang="zh-Hans" href="{SITE}/zh/{FILES[name]}">\n' + anchor))
done = 0
for f in sorted(p for d in ("", "en") + OTHERS for p in (root / d).glob("*.html")):
    s = f.read_text(encoding="utf-8")
    if '<div class="head-cta">' not in s: continue
    lang = f.parent.name if f.parent.name in ("en",) + OTHERS else "ar"
    if 'class="lang-more"' not in s:
        m = menu(s, lang)
        s = s.replace('<div class="head-cta">', '<div class="head-cta">' + m, 1)
        s, n = re.subn(r'(<div class="mobile-nav"[^>]*>.*?)(?:<div (?:class="langrow"|style="display:flex;gap:26px")>.*?</div>|<a class="small"[^>]* lang="(?:ar|en)"[^>]*>[^<]*</a>)(\s*</div>)', lambda k: k[1] + k[2], s, count=1, flags=re.S)
        must(n == ('class="mobile-nav"' in s), f"{f}: language links of the phone menu not found")
        s = re.sub(r'<a class="lang"[^>]*>[^<]*</a>', "", s)
    write(f.relative_to(root).as_posix(), s); done += 1
must(done > 190, f"the menu reached only {done} pages")

# ---------- new pages ----------
HEAD_JS = ("<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());"
 "(function(){var K='edc-consent',ok=false;function get(){try{return localStorage.getItem(K)}catch(e){return null}}function put(v){try{localStorage.setItem(K,v)}catch(e){}}"
 "function load(){if(ok)return;ok=true;var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtm.js?id=GTM-W9J4NVNS';document.head.appendChild(s)}"
 "if(get()==='yes')load();"
 "document.addEventListener('click',function(e){if(!ok)return;var a=e.target.closest&&e.target.closest('a');if(!a)return;var h=a.getAttribute('href')||'',ev=null;if(h.indexOf('tel:')===0)ev='click_call';else if(/wa\\.me/.test(h))ev='click_whatsapp';else if(/maps\\.google/.test(h))ev='click_directions';if(!ev)return;"
 "gtag('event',ev,{link_url:h.split('?')[0]});if(ev!=='click_directions'){gtag('event','generate_lead',{method:ev.slice(6)});if(/teeth-whitening/.test(location.pathname))gtag('event','whitening_lead',{method:ev.slice(6)})}},true);"
 "document.addEventListener('DOMContentLoaded',function(){var b=document.querySelector('.ml-consent');if(!b)return;if(!get())b.hidden=false;"
 "b.addEventListener('click',function(e){var v=e.target.getAttribute('data-c');if(!v)return;var was=ok;put(v);b.hidden=true;if(v==='yes')load();else if(was)location.reload()});"
 "document.querySelector('.ml-cookies').addEventListener('click',function(){b.hidden=false;b.querySelector('button').focus()})})})();</script>")


def pic(name, alt, w, h, big, eager=False):
    return (f'<picture><source type="image/webp" srcset="/assets/img/{name}-480.webp 480w, /assets/img/{name}.webp {big}w" sizes="(max-width: 860px) 100vw, 40vw">'
            f'<img src="/assets/img/{name}.jpg" alt="{esc(alt)}" width="{w}" height="{h}"{"" if eager else " loading=" + chr(34) + "lazy" + chr(34)} decoding="async"></picture>')


def strip(t): return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t))).strip()


def build(L):
    c, U = L["code"], L["ui"]
    num = lambda n: f"{n:,}".replace(",", L["sep"])
    A, B = L["cur"]
    def money(cur, *v):
        a = [num(int(x / RATE[cur] + .5)) for x in v]
        t = "–".join(a)
        if cur == "EUR": return t + "\u00a0€"
        if cur == "USD": return ("US$\u00a0" + t) if c != "zh" else t + "\u00a0美元"
        return t + "\u00a0元"
    frm = lambda t: (t + U["from_"]) if c == "zh" else U["from_"] + t
    appr = lambda cur, v: U["approx"].replace(" ", "\u00a0") + money(cur, v)
    def fmt(t):
        t = re.sub(r"\[\[(\d+)\]\]", lambda m: num(int(m[1])), t).replace(" EGP", "\u00a0EGP")
        return t.replace("{eur}", appr(A, 3000)).replace("{eur_imp}", appr(A, 12500))
    url = lambda n: f"/{c}/{FILES[n]}"
    def wa(msg, text, cls="btn btn-gold", icon=True):
        return f'<a class="{cls}" href="https://wa.me/{WA}?text={quote(msg, safe="")}" target="_blank" rel="noopener">{WA_SVG if icon else ""}{text}</a>'
    tel = f'<a href="tel:+{WA}"><span class="ltr" dir="ltr">+20 10 33522085</span></a>'
    faq = lambda items: '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{fmt(a)}</p></details>" for q, a in items) + "</div>"
    def block(h, kind, items):
        body = "".join(f"<p>{fmt(i)}</p>" for i in items) if kind == "p" else f"<{kind}>" + "".join(f"<li>{fmt(i)}</li>" for i in items) + f"</{kind}>"
        return f"<h2>{h}</h2>{body}"
    def table(head, rows, cls):
        return (f'<div class="ml-table {cls}"><table><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in head) + "</tr></thead><tbody>"
                + "".join(f'<tr><th scope="row">{r[0]}</th>' + "".join(f"<td>{x}</td>" for x in r[1:]) + "</tr>" for r in rows) + "</tbody></table></div>")
    langnote = f'<p class="ml-lang">{U["langnote"]}</p>'
    def hero(name, p, msg):
        return (f'<section class="page-hero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="{url("home")}">{L["nav"]["home"]}</a><span>/</span><span>{L["nav"][name]}</span></nav>'
                f'<h1 class="display h1 gold-text">{p["h1"]}</h1><p class="lead">{fmt(p["lead"])}</p><div class="ctas">{wa(msg, U["wa"])}</div></div></section>')
    def aside(img, alt, msg, w, h, big):
        return (f'<aside class="aside"><div class="frame outlined">{pic(img, alt, w, h, big)}</div><div class="box"><p>{U["hours"]}</p>{wa(msg, U["wa"])}<p>{U["callor"]}<br>{tel}</p></div></aside>')
    sec = lambda inner, cls="section": f'<section class="{cls}"><div class="wrap">{inner}</div></section>'
    head = lambda h, p: f'<div class="sec-head"><h2 class="display h2">{h}</h2>' + (f'<p class="lead">{p}</p>' if p else "") + "</div>"
    em = lambda p: f'<h2>{p["em_h"]}</h2><p>{p["em_p"]}</p>'

    def home(p):
        T = {t[0]: t for t in L["treatments"]["items"]}
        rows = ""
        pics = dict(whitening=("tx-whitening", 1000, 1249), veneers=("tx-veneers", 1000, 1250), checkup=("teeth-scaling-cleaning", 800, 1000), fillings=("case-13", 1080, 1350), implants=("dental-implant-model", 800, 1000))
        pics["root-canal"] = ("root-canal-tooth-model", 800, 1000)
        for i, k in enumerate(("whitening", "veneers", "checkup", "fillings", "root-canal", "implants"), 1):
            t = T[k]; im, w, h = pics[k]
            rows += (f'<a class="tx-row rv" href="{url("whitening") if k == "whitening" else url("treatments") + "#" + k}"><span class="n">{i:02d}</span><h3>{t[1]}</h3><p>{t[2]}</p>{ARROW}'
                     f'<span class="peek" aria-hidden="true">{pic(im, "", w, h, w)}</span></a>')
        return (f'<section class="hero"><div class="hero-media"><picture><source type="image/webp" srcset="/assets/img/hero-800.webp 800w, /assets/img/hero.webp 1500w" sizes="(max-width: 800px) 100vw, 60vw"><img src="/assets/img/hero.jpg" alt="Enhanced Dental Clinic, Westgate Business Hub" fetchpriority="high" decoding="async" width="1500" height="2000"></picture></div><span class="hero-rule" aria-hidden="true"></span>'
                f'<div class="wrap" style="width:100%"><div class="hero-inner"><h1 class="display h1 enter d1 gold-text"><span class="eyebrow hero-label" style="display:flex;margin:0 0 18px">{p["label"]}</span> {p["h1"]}</h1><p class="lead enter d3">{p["lead"]}</p>'
                f'<div class="enter d4"><div class="ctas">{wa(L["wa_msg"], U["wa"])}<a class="btn btn-text" href="{url("visit")}">{p["second"]}</a></div></div>'
                f'<div class="hero-meta enter d5"><div><strong>5.0 ★</strong>{U["rating"]}</div><div><strong>{REVIEWS}</strong>{U["reviews"]}</div><div><strong>{U["hrs"]}</strong>{U["open"]}</div></div></div></div></section>'
                + sec(head(p["why_h"], p["why_p"]) + '<div class="why">' + "".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a, b in p["why"]) + "</div>", "section on-ivory")
                + sec(head(p["how_h"], "") + '<ol class="ml-steps">' + "".join(f"<li><h3>{a}</h3><p>{fmt(b)}</p></li>" for a, b in p["how"]) + "</ol>")
                + sec(head(p["tx_h"], p["tx_p"]) + f'<div class="tx-list">{rows}</div><div class="ctas" style="margin-top:40px"><a class="btn btn-line" href="{url("treatments")}">{p["tx_all"]}</a><a class="btn btn-text" href="{url("prices")}">{L["nav"]["prices"]}</a></div>', "section raised")
                + sec(head(p["doc_h"], p["doc_p"]) + '<div class="doc-list">' + "".join(f'<div class="doc-row"><h3 lang="{"es" if c == "es" else "en"}">{a}</h3><p>{b}</p></div>' for a, b in p["docs"]) + f'</div><div style="margin-top:44px">{langnote}</div>')
                + sec(f'<div class="reviews-top"><h2 class="display h2">{p["rev_h"]}</h2><div class="score"><strong>5.0</strong><span><span class="stars" aria-hidden="true">★★★★★</span><br>{REVIEWS} {U["reviews"]}</span></div></div><div class="reviews" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr))">'
                      + "".join(f"<blockquote><p>{a}</p><footer>Google · {b}</footer></blockquote>" for a, b in p["revs"]) + f'</div><p class="consent" style="color:var(--ivory-muted)">{p["rev_note"]}</p><div class="ctas"><a class="btn btn-line" href="{MAPS}" target="_blank" rel="noopener">{p["rev_all"]}</a></div>', "section on-ivory")
                + sec(head(U["faq"], "") + faq(p["faq"])))

    def treatments(p):
        out = ""
        for k, n, d, v, pr, g in p["items"]:
            more = f'<a class="btn btn-text" href="{url("whitening")}">{U["more"]}</a>' if k == "whitening" else ""
            out += f'<article class="ml-tx" id="{k}"><div><h2>{n}</h2><p>{d}</p>{more}</div><dl><dt>{U["visits"]}</dt><dd>{v}</dd><dt>{U["price"]}</dt><dd>{fmt(pr)}</dd><dt>{U["good"]}</dt><dd>{g}</dd></dl></article>'
        return (hero("treatments", p, L["wa_msg"]) + sec(f'<div>{out}</div><p class="consent">{U["updated"]}. {U["disclaimer"]}</p>')
                + sec(f'<div class="prose measure">{em(p)}</div>', "section tight raised"))

    def whitening(p):
        fig = f'<figure style="margin:0 0 52px;max-width:520px"><div class="frame">{pic("case-2", p["cap"], 1080, 1349, 1080)}</div><figcaption class="consent"><strong style="font-weight:400;color:var(--gold-hi)">{p["cap"]}</strong><br>{p["capnote"]}</figcaption></figure>'
        return (hero("whitening", p, L["wa_white"]) + sec(f'<div class="detail"><div class="prose">{fig}' + "".join(block(*b) for b in p["blocks"]) + f'<h2>{U["faq"]}</h2>{faq(p["faq"])}<p class="note">{U["disclaimer"]}</p></div>'
                + aside("clinic-lounge", "Enhanced Dental Clinic", L["wa_white"], 1200, 1500, 1200) + "</div>") + sec(langnote, "section tight raised"))

    def prices(p):
        def row(n, v):
            if len(v) == 2 and v[1] is None: x = v[:1]; return (n, frm(num(x[0])), frm(money(A, *x)), frm(money(B, *x)))
            return (n, "–".join(num(i) for i in v), money(A, *v), money(B, *v))
        must(len(p["rows"]) == len(PRICES), f"{c}: price rows do not match")
        rows = [row(n, v) for n, v in zip(p["rows"], PRICES)]
        imp = [(n, num(v) + " EGP", num(v + 6500) + " EGP") for n, v in p["imp"]]
        return (hero("prices", p, L["wa_msg"]) + sec(table(p["th"], rows, "ml-prices") + f'<p class="consent">{U["updated"]}. {p["note"]}</p>')
                + sec(f'<div class="prose measure"><h2>{p["imp_h"]}</h2>{table(p["imp_th"], imp, "")}<p style="margin-top:22px">{fmt(p["imp_p"])}</p>' + "".join(block(*b) for b in p["blocks"]) + f'<h2>{U["faq"]}</h2>{faq(p["faq"])}</div>', "section raised"))

    def visit(p):
        driver = (f'<div class="ml-driver"><h3>{p["driver"]}</h3><p>{p["driver_p"]}</p><p class="ar" lang="ar" dir="rtl">ويست جيت بيزنس هب (Westgate Business Hub)، الدور الثاني، عيادة 317، الحي الأول، مدينة 6 أكتوبر، الجيزة<br><span dir="ltr">010 33522085</span></p></div>')
        find = (f'<h2 id="map">{p["find_h"]}</h2><p>{p["addr"]}<br>{U["hours"]}</p><ol>' + "".join(f"<li>{x}</li>" for x in p["steps"]) + f'</ol><p>{p["drive"]}</p><p><a href="{MAPS}" target="_blank" rel="noopener">{U["maps"]}</a></p>{driver}')
        return (hero("visit", p, L["wa_msg"]) + sec(head(p["fit_h"], "") + table(p["fit_th"], p["fit"], "ml-stack") + f'<p class="consent">{p["fit_note"]}</p><div style="margin-top:44px">{langnote}</div>')
                + sec('<div class="detail"><div class="prose">' + "".join(block(*b) for b in p["blocks"]) + find + em(p) + f'<h2>{U["faq"]}</h2>{faq(p["faq"])}</div>' + aside("arrival", "Enhanced Dental Clinic, Westgate Business Hub, 317", L["wa_msg"], 1100, 1375, 1100) + "</div>", "section raised"))

    for name, fn in dict(home=home, treatments=treatments, whitening=whitening, prices=prices, visit=visit).items():
        p = L[name]; full = SITE + url(name); title, desc = fmt(p["title"]), fmt(p["desc"])
        must(len(title) <= 65 and len(desc) <= 160, f"{c}/{name}: title {len(title)} or description {len(desc)} too long")
        nav = "".join(f'<a href="{url(n)}"{" aria-current=" + chr(34) + "page" + chr(34) if n == name else ""}>{L["nav"][n]}</a>' for n in FILES)
        langs = [("/" + p2, hl, next(m[3] for m in MENU if m[1] == hl)) for hl, p2 in versions(name)]
        alts = "".join(f'<link rel="alternate" hreflang="{hl}" href="{SITE}/{p2}">\n' for hl, p2 in versions(name))
        msg = L["wa_white"] if name == "whitening" else L["wa_msg"]
        ld = [{"@context": "https://schema.org", "@type": "WebPage", "@id": full, "url": full, "name": title, "description": desc, "inLanguage": L["lang"], "dateModified": DAY, "about": {"@id": SITE + "/#clinic"}, "isPartOf": {"@id": SITE + "/#website"}},
              {"@context": "https://schema.org", "@type": ["Dentist", "MedicalClinic"], "@id": SITE + "/#clinic", "name": "Enhanced Dental Clinic", "url": SITE + "/", "image": SITE + "/assets/img/og.jpg", "telephone": "+" + WA, "priceRange": "$$", "currenciesAccepted": "EGP, USD, EUR",
               "address": {"@type": "PostalAddress", "streetAddress": "1st District, Westgate Business Hub, 2nd Floor, Clinic 317", "addressLocality": "6th of October City", "addressRegion": "Giza", "postalCode": "3233456", "addressCountry": "EG"}, "hasMap": MAPS,
               "contactPoint": {"@type": "ContactPoint", "contactType": "reservations", "telephone": "+" + WA, "url": "https://wa.me/" + WA, "availableLanguage": ["ar", "en", L["lang"]]}}]
        if name != "home": ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": L["nav"]["home"], "item": SITE + url("home")}, {"@type": "ListItem", "position": 2, "name": L["nav"][name], "item": full}]})
        if p.get("faq"): ld.append({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": L["lang"], "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(fmt(a))}} for q, a in p["faq"]]})
        doc = f'''<!DOCTYPE html>
<html lang="{L["lang"]}" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title, quote=False)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#14100D">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Enhanced Dental Clinic">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:locale" content="{L["og"]}">
<meta property="og:url" content="{full}">
<meta property="og:image" content="{SITE}/assets/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{full}">
{alts}<link rel="alternate" hreflang="x-default" href="{SITE}/{FILES[name]}">
<link rel="icon" href="/favicon.ico?v=logo2" sizes="48x48"><link rel="icon" href="/assets/img/favicon.svg?v=logo2" type="image/svg+xml"><link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png?v=logo2">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/bodoni-moda-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css">
<style>picture{{display:contents}}</style>
{"".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)}
{HEAD_JS}
</head>
<body class="ml">
<a class="skip" href="#main">{U["skip"]}</a>
<header class="site-header"><div class="wrap bar">
<a class="brand" href="{url("home")}" aria-label="Enhanced Dental Clinic"><img src="/assets/img/logo-cream.png" alt="Enhanced Dental Clinic" width="183" height="48"></a>
<nav class="nav" aria-label="{U["main"]}">{nav}</nav>
<div class="head-cta">{menu(alts, L["lang"])}{wa(msg, U["wa_short"], icon=False)}
<button class="menu-btn" aria-label="{U["menu"]}" aria-expanded="false" aria-controls="mnav"><span></span><span></span></button></div>
</div></header>
<div class="mobile-nav" id="mnav">{nav}</div>
<main id="main" class="page-fade">{fn(p)}
<section class="section cta"><div class="wrap"><h2 class="display h2">{U["cta_h"]}</h2><p class="lead">{U["cta_p"]}</p><div class="ctas">{wa(msg, U["wa"])}</div><p class="muted" style="margin-top:24px">{U["callor"]} {tel}</p></div></section></main>
<footer class="site-footer"><div class="wrap"><div class="foot-grid">
<div><a class="brand" href="{url("home")}"><img src="/assets/img/logo-cream.png" alt="Enhanced Dental Clinic" width="214" height="56" loading="lazy"></a><p class="foot-tag">{U["tag"]}</p></div>
<div><h2 class="fh">{U["f_pages"]}</h2><ul>{"".join(f'<li><a href="{url(n)}">{L["nav"][n]}</a></li>' for n in FILES)}</ul></div>
<div><h2 class="fh">{U["f_contact"]}</h2><ul><li>{L["visit"]["addr"]}</li><li>{U["hours"]}</li><li>{tel}</li><li>{wa(msg, "WhatsApp", "", False)} · <a href="https://www.instagram.com/enhancedclinic/" target="_blank" rel="noopener">Instagram</a></li><li><a href="{MAPS}" target="_blank" rel="noopener">{U["maps"]}</a></li></ul></div>
<div><h2 class="fh">{U["f_lang"]}</h2><ul>{"".join(f'<li><a href="{h}" lang="{hl}" hreflang="{hl}">{n}</a></li>' for h, hl, n in langs)}</ul></div>
</div><div class="legal"><span>© <span data-year>2026</span> Enhanced Dental Clinic. {U["rights"]}</span><span><a href="/privacy.html">{U["privacy"]}</a> · <button type="button" class="ml-cookies">{U["cookies"]}</button></span></div></div></footer>
<nav class="actionbar" aria-label="{U["quick"]}">{wa(msg, "WhatsApp", "")}<a href="tel:+{WA}">{TEL_SVG}{U["call"]}</a></nav>
<div class="ml-consent" role="region" aria-label="{U["cookies"]}" hidden><p>{U["consent"]}</p><div><button type="button" data-c="no">{U["no"]}</button><button type="button" data-c="yes">{U["yes"]}</button></div></div>
<script src="/assets/js/site.js" defer></script>
</body></html>
'''
        must("[[" not in doc and "{eur" not in doc, f"{c}/{name}: unfilled placeholder")
        write(f"{c}/{FILES[name] or 'index.html'}", doc)


LANGS = []
for c in ("zh",):
    spec = importlib.util.spec_from_file_location("lang_" + c, SRC / f"{c}.py"); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    LANGS.append(mod.L); build(mod.L)

# ---------- sitemap and llms.txt ----------
sm = read("sitemap.xml")
for name in FILES:
    urls = [(hl, f"{SITE}/{p}") for hl, p in versions(name)]; links = "".join(f'<xhtml:link rel="alternate" hreflang="{hl}" href="{u}"/>' for hl, u in urls)
    for _, u in urls[:-1]:
        i = sm.find(f"<loc>{u}</loc>"); must(i > 0, f"sitemap: {u} not found"); j = sm.index("</url>", i)
        new, n = re.subn(r"(?:<xhtml:link [^>]*/>\s*)+", lambda m: links, sm[i:j], count=1); must(n == 1, f"sitemap: alternates of {u} not found")
        sm = sm[:i] + new + sm[j:]
    u = urls[-1][1]
    if f"<loc>{u}</loc>" not in sm: sm = sm.replace("</urlset>", f"<url><loc>{u}</loc><lastmod>{DAY}</lastmod>{links}</url>\n</urlset>")
write("sitemap.xml", sm)
ll = read("llms.txt")
if "\n- 中文 (" not in ll:
    zh = LANGS[0]
    write("llms.txt", ll.rstrip("\n") + "\n- 中文 (Chinese, WhatsApp replies in Chinese too): " + " · ".join(f"{zh['nav'][n]}: {SITE}/zh/{FILES[n]}" for n in FILES) + "\n")
print(f"language-menu: menu on {done} pages, 5 pages in Chinese")

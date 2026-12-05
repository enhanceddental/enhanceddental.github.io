# Idempotent patch (5 Dec 2026): technical SEO clean-up. Runs last on purpose.
# 1. Internal links to the homepage point at the canonical URL ("/" and "/en/"),
#    not at "index.html", which GitHub Pages also serves as a duplicate 200 page.
# 2. Every sitemap <url> carries the same ar/en alternates as the page's own
#    hreflang tags (dental-prices and general-dentistry had none).
# 3. Treatments and doctors hubs (AR+EN): a visually hidden H2 so the card H3s
#    are not orphaned under the H1 (heading order for screen readers / Lighthouse).
# 4. Privacy page: og:url, og:image and og:locale like every other page.
import pathlib, re, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
BASE = "https://enhanceddentalclinic.com/"
SR = 'style="position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0"'
HUBS = {
    "treatments.html": ('<div class="tx-list">', "كل العلاجات"),
    "en/treatments.html": ('<div class="tx-list">', "All treatments"),
    "doctors.html": ('<div class="doc-list">', "أطباء العيادة"),
    "en/doctors.html": ('<div class="doc-list">', "Our dentists"),
}
HOME = re.compile(r'href="((?:\.\./)*)(en/)?index\.html(#[^"]*)?"')

changed = 0
for p in sorted(root.rglob("*.html")):
    rel = p.relative_to(root).as_posix()
    s = p.read_text(encoding="utf-8"); t = s
    # 1. homepage links -> directory URL ("./", "../", "en/"), keeping any #fragment
    t = HOME.sub(lambda m: 'href="%s"' % ((m.group(1) + (m.group(2) or "") or "./") + (m.group(3) or "")), t)
    # 3. hidden H2 on hub pages
    if rel in HUBS:
        anchor, label = HUBS[rel]
        if 'data-sr-h2' not in t and anchor in t:
            t = t.replace(anchor, '<h2 data-sr-h2 %s>%s</h2>%s' % (SR, label, anchor), 1)
    # 4. privacy OG tags
    if rel == "privacy.html" and 'property="og:url"' not in t:
        add = ('<meta property="og:url" content="%sprivacy.html">\n'
               '<meta property="og:image" content="%sassets/img/og.jpg">\n'
               '<meta property="og:locale" content="ar_EG">\n' % (BASE, BASE))
        m = re.search(r'<link rel="canonical"[^>]*>\n?', t)
        if m:
            t = t[:m.end()] + ("" if t[m.end()-1] == "\n" else "\n") + add + t[m.end():]
    if t != s:
        p.write_text(t, encoding="utf-8"); changed += 1

# 2. sitemap alternates from each page's own hreflang tags
sm_path = root / "sitemap.xml"
sm = sm_path.read_text(encoding="utf-8"); fixed = 0
def page_file(loc):
    r = loc.replace(BASE, "")
    return root / (r + "index.html" if r == "" or r.endswith("/") else r)
def add_alts(m):
    global fixed
    blk = m.group(0)
    if "xhtml:link" in blk:
        return blk
    loc = re.search(r"<loc>(.*?)</loc>", blk).group(1)
    f = page_file(loc)
    if not f.exists():
        return blk
    alts = [(l, h) for l, h in re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', f.read_text(encoding="utf-8")) if l != "x-default"]
    if not alts:
        return blk
    fixed += 1
    links = "".join('<xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % a for a in alts)
    tag = "</lastmod>" if "</lastmod>" in blk else "</loc>"
    return blk.replace(tag, tag + links, 1)
sm2 = re.sub(r"<url>.*?</url>", add_alts, sm, flags=re.S)
if sm2 != sm:
    sm_path.write_text(sm2, encoding="utf-8")
print("technical-seo: %d pages patched, %d sitemap entries got hreflang alternates" % (changed, fixed))

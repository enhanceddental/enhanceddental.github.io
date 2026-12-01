# Brand icons, logo in structured data, Open Graph image tags, official address (NAP)
# and honest sitemap lastmod dates. Idempotent: safe to run on every deploy.
# Binary assets (favicon.ico, icons, logo.svg, logo-square.png, og.jpg, site.webmanifest)
# come from updates/2026-12-01e-brand-assets.tar.xz.
import pathlib, re, sys, tarfile, glob, os

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
SITE = "https://enhanceddentalclinic.com"

ICONS = (
    '<link rel="icon" href="/favicon.ico" sizes="48x48">\n'
    '<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">\n'
    '<link rel="icon" href="/assets/img/icon-192.png" type="image/png" sizes="192x192">\n'
    '<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">\n'
    '<link rel="manifest" href="/site.webmanifest">'
)
ICON_RE = re.compile(r'<link rel="icon" href="[./]*assets/img/favicon\.svg" type="image/svg\+xml">')

OG_EXTRA = {
    "ar": '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
          '<meta property="og:image:alt" content="عيادة إنهانسد لطب الأسنان، ويست جيت بيزنس هب، 6 أكتوبر">\n'
          f'<meta name="twitter:image" content="{SITE}/assets/img/og.jpg">',
    "en": '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
          '<meta property="og:image:alt" content="Enhanced Dental Clinic, Westgate Business Hub, 6th of October City">\n'
          f'<meta name="twitter:image" content="{SITE}/assets/img/og.jpg">',
}
OG_RE = re.compile(r'(<meta property="og:image" content="[^"]+">)')

LOGO_OLD = f'"logo": "{SITE}/assets/img/favicon.svg"'
LOGO_NEW = f'"logo": {{"@type": "ImageObject", "url": "{SITE}/assets/img/logo-square.png", "width": 600, "height": 600}}'

# Official address as given by the clinic: 1st District, Westgate Business Hub, 2nd Floor, Clinic 317
NAP = [
    ('"streetAddress": "Westgate Business Hub, 2nd Floor, Clinic CL317"',
     '"streetAddress": "1st District, Westgate Business Hub, 2nd Floor, Clinic 317"'),
    ("First 6th of October", "1st District, 6th of October"),
    ("أول 6 أكتوبر", "الحي الأول، 6 أكتوبر"),
    ("Clinic CL317", "Clinic 317"),
    ("clinic CL317", "clinic 317"),
    ("عيادة CL317", "عيادة 317"),
    ("CL317", "Clinic 317"),
]

PIXEL_IMG = '<img height="1" width="1" style="display:none" src="https://www.facebook.com/tr?'
PIXEL_IMG_ALT = '<img height="1" width="1" alt="" style="display:none" src="https://www.facebook.com/tr?'

n = 0
for f in root.rglob("*.html"):
    s = f.read_text(encoding="utf-8")
    t = s
    if "/site.webmanifest" not in t:
        t = ICON_RE.sub(ICONS, t, count=1)
    if "og:image:width" not in t and OG_RE.search(t):
        lang = "en" if '<html lang="en"' in t else "ar"
        t = OG_RE.sub(lambda m: m.group(1) + "\n" + OG_EXTRA[lang], t, count=1)
    t = t.replace(LOGO_OLD, LOGO_NEW)
    for a, b in NAP:
        t = t.replace(a, b)
    t = t.replace(PIXEL_IMG, PIXEL_IMG_ALT)
    if t != s:
        f.write_text(t, encoding="utf-8"); n += 1

for name in ("llms.txt",):
    p = root / name
    if p.exists():
        s = p.read_text(encoding="utf-8"); t = s
        for a, b in NAP: t = t.replace(a, b)
        if t != s: p.write_text(t, encoding="utf-8")

# Sitemap lastmod: the newest dated update archive that ships the page, never older than
# the domain move (2026-12-01), when every page's canonical and URLs changed.
repo = pathlib.Path(__file__).resolve().parent
MOVE = "2026-12-01"
touched = {}
for a in sorted(glob.glob(str(repo / "*.tar.xz"))):
    m = re.match(r"(\d{4}-\d{2}-\d{2})", os.path.basename(a))
    if not m: continue
    try:
        with tarfile.open(a) as tf:
            for name in tf.getnames():
                if name.endswith(".html"):
                    key = name.lstrip("./")
                    touched[key] = max(touched.get(key, ""), m.group(1))
    except Exception:
        pass
sm = root / "sitemap.xml"
if sm.exists():
    s = sm.read_text(encoding="utf-8")
    def fix(m):
        loc = m.group(1)
        path = loc[len(SITE) + 1:] or "index.html"
        if path.endswith("/"): path += "index.html"
        d = max(MOVE, touched.get(path, MOVE))
        return f"<loc>{loc}</loc><lastmod>{d}</lastmod>"
    t = re.sub(r"<loc>([^<]+)</loc><lastmod>[^<]*</lastmod>", fix, s)
    if t != s: sm.write_text(t, encoding="utf-8")

print("brand+nap: updated", n, "pages")

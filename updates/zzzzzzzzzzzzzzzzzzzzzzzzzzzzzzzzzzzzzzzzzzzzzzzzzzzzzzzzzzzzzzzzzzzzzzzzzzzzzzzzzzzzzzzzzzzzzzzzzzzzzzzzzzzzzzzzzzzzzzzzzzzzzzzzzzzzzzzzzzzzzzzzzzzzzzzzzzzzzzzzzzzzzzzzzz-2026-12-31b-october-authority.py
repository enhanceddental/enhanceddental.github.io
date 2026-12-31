#!/usr/bin/env python3
"""Dr. Ahmed, 31 Dec 2026: "Do all technicalities to make Enhanced the leading dental clinic in 6 October".
1. The city page answers both searches, doctor and clinic: title and main heading (AR/EN). No page title had the
   plain "دكتور أسنان في 6 أكتوبر" since the home page changed on 24 Dec.
2. The Al Hosary and Mall of Arabia direction pages, which Google has not read, get a footer link beside the other area pages.
3. sitemap-moved.xml: only the seven old addresses still in Google's index (Search Console, 31 Dec), last read before the move on
   1 December. Five of them hold back the new page.
   Their content changed this week, so the date is this week's. The other old addresses are done.
4. sitemap-new.xml: the pages URL inspection showed as never read on 31 Dec.
5. The language button's accessible name contains the text shown on it.
Idempotent; stops the build on a missing anchor."""
import pathlib, re, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
SITE, OLD_SITE, DAY = "https://enhanceddentalclinic.com/", "https://enhanceddental.github.io/", "2026-12-31"
CITY, ZAYED = "dentist-6th-of-october.html", "dentist-sheikh-zayed.html"
HOSARY, MALL = "dentist-near-al-hosary-6th-of-october.html", "dentist-near-mall-of-arabia-6th-of-october.html"


def must(ok, msg):
    if not ok:
        raise SystemExit(f"october-authority: {msg}")


# 1. City page: old name, new name, title ending
for pre, old, new, old_end, end in (
    ("", "عيادة أسنان في 6 أكتوبر", "دكتور وعيادة أسنان في 6 أكتوبر", " | Enhanced", " | Enhanced"),
    ("en/", "Dental Clinic in 6th of October", "Dentist &amp; Dental Clinic in 6th of October", " | Enhanced Dental", " | Enhanced"),
):
    p = root / f"{pre}{CITY}"
    s = p.read_text(encoding="utf-8")
    for a, b in ((f"<title>{old}{old_end}</title>", f"<title>{new}{end}</title>"),
                 (f'<meta property="og:title" content="{old}{old_end}">', f'<meta property="og:title" content="{new}{end}">'),
                 (f'<h1 class="display h1">{old}</h1>', f'<h1 class="display h1">{new}</h1>')):
        if b in s:
            continue
        must(s.count(a) == 1, f"{pre}{CITY}: expected once: {a}")
        s = s.replace(a, b)
    p.write_text(s, encoding="utf-8")

# 2. Footer links, after the Sheikh Zayed one
FOOT = {
    "": (f'<li><a href="{HOSARY}">الطريق من الحصري والمحور المركزي</a></li>'
         f'<li><a href="{MALL}">الطريق من مول العرب والحي السابع</a></li>'),
    "en": (f'<li><a href="{HOSARY}">Directions from Al Hosary</a></li>'
           f'<li><a href="{MALL}">Directions from Mall of Arabia</a></li>'),
}
for lang, items in FOOT.items():
    n = 0
    for p in sorted((root / lang).glob("*.html")):
        s = p.read_text(encoding="utf-8")
        head, sep, foot = s.rpartition("<footer")
        if not sep:
            continue
        m = re.search(rf'<li><a href="{re.escape(ZAYED)}"[^>]*>[^<]*</a></li>', foot)
        if not m:
            continue
        n += 1
        if items not in foot:
            p.write_text(head + sep + foot[:m.end()] + items + foot[m.end():], encoding="utf-8")
    must(n > 80, f"footer area links: only {n} pages in '{lang}'")


def sitemap(name, urls):
    (root / name).write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{u}</loc><lastmod>{DAY}</lastmod></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")


# 3 and 4. Helper sitemaps
MOVED = ["veneers.html", "cosmetic-dentistry.html", "scaling-and-polishing.html",
         "en/root-canal-treatment.html", "en/emergency-dental-care.html"]
UNREAD = [HOSARY, MALL, "full-mouth-dental-implants.html", "veneers-vs-lumineers.html", "does-scaling-damage-enamel.html",
          "en/sensitivity-after-teeth-whitening.html"]
for u in MOVED + UNREAD:
    must((root / u).exists(), f"{u} does not exist")
# The old property's index report lists these two as well, although Google already shows their new address
OLD_ONLY = ["hollywood-smile.html", "en/veneers-cost.html"]
sitemap("sitemap-moved.xml", [OLD_SITE + u for u in MOVED + OLD_ONLY])
sitemap("sitemap-new.xml", [SITE + u for u in MOVED + UNREAD])

# 5. Language button name
BUTTON = re.compile(r'(<summary aria-label=")([^"]*)("><span class="f f-[A-Z]+" aria-hidden="true"></span>'
                    r'<span class="n">)([^<]+)(</span><span class="c">)([A-Z]+)(</span></summary>)')
seen = 0
for p in root.rglob("*.html"):
    s = p.read_text(encoding="utf-8")

    def name(m):
        shown = m[4] + m[6]
        label = m[2] if shown in m[2] else m[2].replace(m[4], shown)
        return m[1] + label + "".join(m.group(3, 4, 5, 6, 7))

    new, k = BUTTON.subn(name, s)
    seen += k
    if new != s:
        p.write_text(new, encoding="utf-8")
must(seen > 200, f"language button found on only {seen} pages")
print(f"october-authority: city page, footer area links, helper sitemaps, {seen} language buttons")

"""Technical gaps found in the 27 Dec 2026 check of all 220 live pages.

- About and contact pages (AR/EN): BreadcrumbList data matching the breadcrumb already shown on the page.
- Privacy page: missing Open Graph and Twitter tags, taken from its own title and description.
- Clinic data: implants and root canal listed first, with retreatment and bone grafting added.
No visible text changes. Safe to run twice; stops the build if a page changed shape."""
import html, json, os, re, sys

root = sys.argv[1]
BASE = "https://enhanceddentalclinic.com/"


def read(p):
    return open(os.path.join(root, p), encoding="utf-8").read()


def write(p, s):
    open(os.path.join(root, p), "w", encoding="utf-8").write(s)


for page, home in (("about.html", ""), ("contact.html", ""), ("en/about.html", "en/"), ("en/contact.html", "en/")):
    s = read(page)
    if '"BreadcrumbList"' in s:
        continue
    m = re.search(r'<nav class="crumbs".*?<a href="\./">([^<]+)</a>.*?aria-current="page">([^<]+)</span></nav>', s, re.S)
    if not m:
        sys.exit("technical-gaps: breadcrumb not found on " + page)
    names = [html.unescape(x).strip() for x in m.groups()]
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u}
        for i, (n, u) in enumerate(zip(names, (home, page)))]}
    tag = '<script type="application/ld+json">%s</script>\n</head>' % json.dumps(data, ensure_ascii=False)
    write(page, s.replace("</head>", tag, 1))

s = read("privacy.html")
if 'property="og:title"' not in s:
    title = re.search(r"<title>(.*?)</title>", s, re.S).group(1).strip()
    desc = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
    write("privacy.html", s.replace("</head>", (
        '<meta property="og:type" content="website">\n'
        '<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n'
        '<meta name="twitter:card" content="summary_large_image">\n</head>') % (title, desc), 1))

FIRST = ["Dental Implants", "Bone Grafting for Implants", "Root Canal Treatment", "Root Canal Retreatment"]
pat = re.compile(r'("availableService": )(\[\{.*?\}\])(, )')
changed = 0
for d, _, files in os.walk(root):
    for f in files:
        if not f.endswith(".html"):
            continue
        p = os.path.relpath(os.path.join(d, f), root)
        s = read(p)

        def fix(m):
            old = json.loads(m.group(2))
            names = [x["name"] for x in old]
            if "Dental Implants" not in names or "Root Canal Treatment" not in names:
                return m.group(0)
            order = FIRST + [n for n in names if n not in FIRST]
            return m.group(1) + json.dumps([{"@type": "MedicalProcedure", "name": n} for n in order], ensure_ascii=False) + m.group(3)

        new = pat.sub(fix, s)
        if new != s:
            write(p, new)
            changed += 1
print("technical-gaps: clinic services reordered on %d pages" % changed)

#!/usr/bin/env python3
"""Pre-deploy quality gate for the built site (run by .github/workflows/deploy.yml).

Exit code 1 (deploy stops) on errors that would hurt search or users:
  missing <title>, H1 count != 1, missing/non-self canonical, invalid JSON-LD,
  hreflang pointing at a missing page, sitemap URL without a file, indexable page
  missing from the sitemap, sitemap URL without the page's hreflang alternates,
  internal links to index.html instead of the canonical "/" or "/en/",
  duplicate titles, broken internal links, missing images/assets (e.g. a stock
  photo whose download failed: better to keep the previous deploy live),
  pages that show different Google review counts.
Warnings (printed, deploy continues): long titles/descriptions, images without
alt/size.
Usage: python3 tools/qa_check.py public"""
import collections, html, json, os, re, sys
from review_count import COUNT

root = sys.argv[1] if len(sys.argv) > 1 else "public"
BASE = "https://enhanceddentalclinic.com/"
SKIP = {"404.html"}
errors, warnings = collections.defaultdict(list), collections.defaultdict(list)

pages = sorted(os.path.relpath(os.path.join(d, f), root) for d, _, fs in os.walk(root) for f in fs
               if f.endswith(".html") and not f.startswith("google"))
existing = set(pages)
sm = open(os.path.join(root, "sitemap.xml"), encoding="utf-8").read()
sm_urls = set(re.findall(r"<loc>([^<]+)</loc>", sm))
titles = collections.defaultdict(list)


def url_to_file(u):
    rel = u.replace(BASE, "")
    return rel + "index.html" if rel == "" or rel.endswith("/") else rel


def resolve(page, href):
    if href.startswith("/"):
        tgt = href.lstrip("/")
    else:
        tgt = os.path.normpath(os.path.join(os.path.dirname(page), href))
    if href.endswith("/") or tgt in ("", "."):
        tgt = os.path.join(tgt, "index.html") if tgt not in ("", ".") else "index.html"
    return tgt


for p in pages:
    s = open(os.path.join(root, p), encoding="utf-8", errors="replace").read()
    url = BASE + (p[:-10] if p.endswith("index.html") else p)
    t = re.search(r"<title>(.*?)</title>", s, re.S)
    t = html.unescape(t.group(1).strip()) if t else ""
    if not t:
        errors["missing <title>"].append(p)
    titles[t].append(p)
    if len(t) > 65:
        warnings["title > 65 chars"].append("%s (%d)" % (p, len(t)))
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    if p not in SKIP:
        if not d:
            warnings["no meta description"].append(p)
        elif len(html.unescape(d.group(1))) > 160:
            warnings["description > 160 chars"].append(p)
    h1 = len(re.findall(r"<h1[\s>]", s))
    if h1 != 1:
        errors["H1 count != 1"].append("%s (%d)" % (p, h1))
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try:
            json.loads(m.group(1))
        except ValueError as e:
            errors["invalid JSON-LD"].append("%s: %s" % (p, e))
    if p in SKIP:
        continue
    c = re.search(r'<link rel="canonical" href="([^"]+)"', s)
    if not c:
        errors["missing canonical"].append(p)
    elif c.group(1) != url:
        errors["canonical not self"].append("%s -> %s" % (p, c.group(1)))
    if "noindex" not in s and url not in sm_urls:
        errors["indexable page missing from sitemap"].append(p)
    for lang, h in re.findall(r'hreflang="([^"]+)" href="([^"]+)"', s):
        if url_to_file(h) not in existing:
            errors["hreflang target missing"].append("%s -> %s" % (p, h))
    for img in re.findall(r"<img\b[^>]*>", s):
        if 'alt="' not in img:
            warnings["img without alt"].append(p)
        if "width=" not in img or "height=" not in img:
            warnings["img without width/height"].append(p)
    for h in re.findall(r'href="([^"#?]+)', s):
        if h.startswith(("http", "mailto:", "tel:", "data:", "//", "javascript:")) or \
                h.endswith((".css", ".ico", ".png", ".webmanifest", ".svg", ".jpg", ".webp", ".xml", ".txt", ".pdf")):
            continue
        tgt = resolve(p, h)
        if tgt not in existing and not os.path.isfile(os.path.join(root, tgt)):
            errors["broken internal link"].append("%s -> %s" % (p, h))
    for src in re.findall(r'(?:src|srcset)="([^" ]+)', s):
        if not src.startswith(("http", "data:")) and not os.path.exists(os.path.join(root, resolve(p, src))):
            errors["missing asset"].append("%s -> %s" % (p, src))
    for h in re.findall(r'href="((?:\.\./)*(?:en/)?index\.html)[#"]', s):
        errors["link to index.html (use the canonical / or /en/)"].append("%s -> %s" % (p, h))

for t, ps in titles.items():
    if t and len(ps) > 1:
        errors["duplicate title"].append("%r: %s" % (t, ps))
for u in sm_urls:
    if url_to_file(u) not in existing:
        errors["sitemap URL without a file"].append(u)
for blk in re.findall(r"<url>(.*?)</url>", sm, re.S):
    loc = re.search(r"<loc>([^<]+)</loc>", blk).group(1)
    f = os.path.join(root, url_to_file(loc))
    if os.path.isfile(f):
        page_alts = set((l, h) for l, h in re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', open(f, encoding="utf-8").read()) if l != "x-default")
        sm_alts = set(re.findall(r'hreflang="([^"]+)" href="([^"]+)"', blk))
        if page_alts != sm_alts:
            errors["sitemap hreflang differs from page"].append(loc)

counts = collections.defaultdict(set)
for p in pages + ["llms.txt"]:
    for c in COUNT.findall(open(os.path.join(root, p), encoding="utf-8").read()):
        counts[c].add(p)
if len(counts) != 1:
    for c, ps in counts.items():
        errors["different Google review counts"].append("%s: %s" % (c, sorted(ps)[:5]))

print("QA: %d pages, %d sitemap URLs" % (len(pages), len(sm_urls)))
for label, bucket in (("WARNING", warnings), ("ERROR", errors)):
    for k, v in sorted(bucket.items()):
        v = list(dict.fromkeys(v))
        print("%s %s: %d" % (label, k, len(v)))
        for x in v[:15]:
            print("   ", x)
if errors:
    print("QA FAILED: fix the errors above before deploying.")
    sys.exit(1)
print("QA PASSED")

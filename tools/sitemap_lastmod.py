#!/usr/bin/env python3
"""Keep sitemap <lastmod> dates honest (run by deploy.yml after the patch scripts).

The patch scripts change pages without touching their <lastmod>, so dates drift
(e.g. pages edited on 5 Dec still said 1 Dec). Google only trusts lastmod when it
is consistently accurate, and it drives recrawl speed after the domain move.

For each sitemap URL, the built page is compared with the page that is live now:
  - different (or new)  -> lastmod = today (Cairo date)
    "Different" means the page's own content changed: <title>, meta description,
    canonical and the <main> element. Sitewide header/footer/tracking edits do NOT
    count, otherwise every URL gets today's date and Google stops trusting lastmod
    (seen 6 Dec 2026: all 129 URLs dated the same day).
  - identical           -> keep the live sitemap's lastmod for that URL
Lastmod never moves backwards. If the live site can't be reached the sitemap is
left exactly as built. Never fails the deploy.
Usage: python3 tools/sitemap_lastmod.py public"""
import concurrent.futures, datetime, json, os, re, sys, urllib.request
from zoneinfo import ZoneInfo

root = sys.argv[1] if len(sys.argv) > 1 else "public"
BASE = "https://enhanceddentalclinic.com/"
LIVE = os.environ.get("LIVE_BASE", BASE)  # override only for local testing
UA = {"User-Agent": "enhanced-deploy-lastmod/1.0"}


def get(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
            return r.read()
    except Exception:
        return None


def content_key(b):
    """Page-specific content only: title, description, canonical, <main>."""
    if b is None:
        return None
    t = b.decode("utf-8", "replace")
    parts = [re.search(r"<title>(.*?)</title>", t, re.S),
             re.search(r'<meta name="description" content="([^"]*)"', t),
             re.search(r'<link rel="canonical" href="([^"]*)"', t),
             re.search(r"<main\b.*?</main>", t, re.S)]
    if parts[3] is None:  # no <main>: fall back to the whole document
        return re.sub(r"\s+", " ", t)
    return "\n".join(re.sub(r"\s+", " ", m.group(0)) for m in parts if m)


def local_file(u):
    rel = u.replace(BASE, "")
    return os.path.join(root, rel + "index.html" if rel == "" or rel.endswith("/") else rel)


try:
    path = os.path.join(root, "sitemap.xml")
    sm = open(path, encoding="utf-8").read()
    live_sm = get(LIVE + "sitemap.xml")
    if not live_sm:
        print("lastmod: live sitemap unreachable, sitemap left as built"); sys.exit(0)
    live_dates = dict(re.findall(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>", live_sm.decode("utf-8", "replace")))
    urls = re.findall(r"<loc>([^<]+)</loc>", sm)
    with concurrent.futures.ThreadPoolExecutor(8) as ex:
        live = dict(zip(urls, ex.map(lambda u: get(u.replace(BASE, LIVE, 1)), urls)))
    today = datetime.datetime.now(ZoneInfo("Africa/Cairo")).date().isoformat()
    changed = kept = 0
    changed_urls = []

    def fix(m):
        global changed, kept
        loc, built_date = m.group(1), m.group(2)
        try:
            same = live.get(loc) is not None and content_key(open(local_file(loc), "rb").read()) == content_key(live[loc])
        except OSError:
            return m.group(0)
        if same:
            d = max(live_dates.get(loc, built_date), built_date)
            kept += 1
        else:
            d = today; changed += 1; changed_urls.append(loc)
        return "<loc>%s</loc><lastmod>%s</lastmod>" % (loc, d)

    sm2 = re.sub(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>", fix, sm)
    open(path, "w", encoding="utf-8").write(sm2)
    # Hand the changed pages to the IndexNow step of deploy.yml
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
            f.write("changed=%s\n" % json.dumps(changed_urls))
    print("lastmod: %d changed pages dated %s, %d unchanged kept" % (changed, today, kept))
except SystemExit:
    raise
except Exception as e:
    print("lastmod: skipped (%s)" % e)

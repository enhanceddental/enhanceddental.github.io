# AEO: make llms.txt list every English page in the sitemap, and file the two
# treatment pages that ended up under "## Links" in the right section.
# Idempotent: only adds pages that llms.txt doesn't mention yet.
import html, pathlib, re, sys
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
llms = root / "llms.txt"
sm = root / "sitemap.xml"
if not llms.exists() or not sm.exists():
    print("llms-complete: skipped (missing file)"); sys.exit(0)
t = llms.read_text(encoding="utf-8")
SITE = "https://enhanceddentalclinic.com"

# 1. Move misfiled treatment lines out of "## Links" into "## More pages".
moved = []
for slug in ("gum-treatment.html", "veneers-cost.html"):
    m = re.search(r"^- \[[^\]]+\]\(" + re.escape(SITE + "/en/" + slug) + r"\)[^\n]*\n", t, re.M)
    if not m:
        continue
    head = t.rfind("\n## ", 0, m.start())  # nearest heading above the line
    if t[head:head + 9] == "\n## Links":
        moved.append(m.group(0)); t = t[:m.start()] + t[m.end():]
if moved and "## More pages\n" in t:
    i = t.index("## More pages\n") + len("## More pages\n\n")
    t = t[:i] + "".join(moved) + t[i:]

# 2. Add English pages the file doesn't mention.
skip = {"book.html"}
locs = re.findall(r"<loc>(" + re.escape(SITE) + r"/en/[^<]*)</loc>", sm.read_text(encoding="utf-8"))
add = []
for u in dict.fromkeys(locs):
    if u in t or u.rstrip("/") + "/" == SITE + "/en/" or u.rsplit("/", 1)[-1] in skip:
        continue
    f = root / u[len(SITE) + 1:]
    if not f.is_file():
        continue
    s = f.read_text(encoding="utf-8", errors="replace")
    title = re.search(r"<title>(.*?)</title>", s, re.S)
    desc = re.search(r'<meta name="description" content="([^"]*)"', s)
    name = html.unescape(title.group(1)).split("|")[0].strip() if title else f.stem
    line = f"- [{name}]({u})"
    if desc:
        line += ": " + html.unescape(desc.group(1)).strip()
    add.append(line)
if add:
    block = "\n## More patient guides\n\n" + "\n".join(add) + "\n"
    t = t.rstrip("\n") + "\n" + block
llms.write_text(t, encoding="utf-8")
print("llms-complete: moved", len(moved), "added", len(add))

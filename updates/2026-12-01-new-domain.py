# Move all absolute URLs (canonical, hreflang, sitemap, robots, schema, llms.txt) to the new domain.
import pathlib, sys
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
OLD = ("https://enhanceddental.github.io", "http://enhanceddental.github.io")
NEW = "https://enhanceddentalclinic.com"
n = 0
for f in root.rglob("*"):
    if f.is_file() and f.suffix in (".html", ".xml", ".txt", ".json", ".js", ".webmanifest"):
        s = f.read_text(encoding="utf-8", errors="strict")
        t = s
        for o in OLD: t = t.replace(o, NEW)
        if t != s:
            f.write_text(t, encoding="utf-8"); n += 1
print("new domain: updated", n, "files")

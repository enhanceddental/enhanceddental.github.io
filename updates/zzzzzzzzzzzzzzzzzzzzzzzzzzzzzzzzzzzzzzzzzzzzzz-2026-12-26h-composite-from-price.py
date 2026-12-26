"""26 Dec 2026, owner: composite veneers START FROM EGP 2,500, it is not a fixed price. The pound price already said
"from" everywhere, but the converted currency beside it did not, and the structured data gave a maximum price.
Idempotent; stops the build if a composite price is left without "from"."""
import sys, re, pathlib

root = pathlib.Path(sys.argv[1])
CELL = r'(<td[^>]*>)'


changed = []
for p in sorted(root.rglob("*.html")):
    t = old = p.read_text(encoding="utf-8")
    en = p.relative_to(root).parts[0] == "en"

    def fix(m):
        r = m.group(0)
        if not re.search(r"(?:from|من) 2,500", r) or "5,000" in r: return r
        if en: return re.sub(CELL + r"((?:about )?[£€$]\d)", r"\1from \2", r)
        return re.sub(CELL + r"(£\d|نحو \d)", r"\1من \2", r)

    t = re.sub(r"<tr>(?:(?!</tr>).)*?(?:[Cc]omposite veneer|كومبوزيت)(?:(?!</tr>).)*</tr>", fix, t, flags=re.S)
    # Trip planner data on the Gulf country pages
    t = re.sub(r'("يبدأ من 2,500 جنيه للسن", ")(نحو \d)', r"\1من \2", t)
    # Veneer offers: a starting price only, no ceiling
    t = t.replace('"minPrice": 2500, "maxPrice": 5000,', '"minPrice": 2500,')
    if t != old:
        p.write_text(t, encoding="utf-8"); changed.append(str(p.relative_to(root)))
    for bad in (r'"maxPrice": 5000, "unitText": "per tooth"', r'2,500 جنيه للسن", "نحو', r"(?<![\d,])2,500[^<]*</td><td[^>]*>(?:about |نحو )?[£€$\d]"):
        if re.search(bad, t): raise SystemExit(f"composite from: {p.name} still has {bad}")
print("composite from-price:", len(changed), "pages", changed)

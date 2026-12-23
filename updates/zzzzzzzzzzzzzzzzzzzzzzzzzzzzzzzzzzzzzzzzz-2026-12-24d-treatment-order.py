"""24 Dec 2026: homepage, Treatments page and booking form list implants, root canal, veneers and whitening first,
in that order (owner's service priority). Same treatments, same words, new order. Idempotent."""
import sys, re, pathlib

root = pathlib.Path(sys.argv[1])
FIRST = ["dental-implants", "root-canal-treatment", "veneers", "teeth-whitening"]
changed = []


def must(ok, msg):
    if not ok: raise SystemExit("treatment-order: " + msg)


def priority(items, key):
    must(set(FIRST) <= {key(x) for x in items}, "a priority treatment is missing from a list")
    return sorted(items, key=lambda x: FIRST.index(key(x)) if key(x) in FIRST else len(FIRST))


def rows(s):
    found = re.findall(r'<a class="tx-row rv" href="[^"]+">.*?</a>', s, re.S)
    block = "".join(found)
    must(found and s.count(block) == 1, "treatment rows are not one unbroken list")
    new = priority(found, lambda r: re.search(r'href="([^"]+)\.html"', r)[1])
    return s.replace(block, "".join(re.sub(r'<span class="n">\d+</span>', f'<span class="n">{i:02d}</span>', r, count=1) for i, r in enumerate(new, 1)))


def options(s):
    m = re.search(r'(<select id="treatment" name="treatment">)(.*?)(</select>)', s, re.S)
    must(m, "booking form has no treatment list")
    opts = re.findall(r'<option value="[^"]+">.*?</option>', m[2], re.S)
    must("".join(opts) == m[2].strip(), "booking options have an unexpected form")
    return s[:m.start(2)] + opts[0] + "".join(priority(opts[1:], lambda o: re.search(r'value="([^"]+)"', o)[1])) + s[m.end(2):]


for d in ("", "en/"):
    for page, fn in (("index.html", rows), ("treatments.html", rows), ("book.html", options)):
        p = root / d / page
        old = p.read_text(encoding="utf-8")
        new = fn(old)
        if new != old:
            p.write_text(new, encoding="utf-8")
            changed.append(d + page)
print(f"treatment-order: {len(changed)} files changed: {', '.join(changed)}")

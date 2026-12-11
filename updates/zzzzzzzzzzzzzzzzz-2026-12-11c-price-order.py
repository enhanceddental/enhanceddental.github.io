# Price order set by Dr. Ahmed (11 Dec 2026): check-up, scaling, whitening,
# fillings, root canal, veneers, crowns, implants (orthodontics stays last).
# Moves veneers ahead of crowns in the price tables, home-page price FAQ,
# English-speaking page and llms.txt. Idempotent.
import pathlib, re, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
ROW = re.compile(r"<tr><td[^>]*>.*?</tr>", re.S)
ORDER = ["general-dentistry.html", "scaling-and-polishing.html", "teeth-whitening.html",
         "cosmetic-fillings.html", "root-canal-treatment.html", "veneers-cost.html",
         "dental-crowns.html", "dental-implant-cost.html", "orthodontics.html"]


def key(row):
    m = re.search(r'<a href="([^"]+)"', row)
    href = m.group(1) if m else ""
    if href == "dental-implant-cost.html" and ("تاج على زرعة" in row or "Crown on an implant" in row):
        return ORDER.index("dental-crowns.html")  # crown on implant stays with crowns
    return ORDER.index(href) if href in ORDER else len(ORDER)


def sort_table(s):
    a, b = s.find("<tbody>"), s.find("</tbody>")
    if a < 0 or b < 0:
        return s
    body = s[a + 7:b]
    rows = ROW.findall(body)
    if not rows or "".join(rows) != body:
        return s
    return s[:a + 7] + "".join(sorted(rows, key=key)) + s[b:]


SWAPS = {
    "index.html": [("والتاج من 3,400 لـ 5,400 (و6,500 على الزرعة)، والفينير 5,000 للسن،",
                    "والفينير 5,000 للسن، والتاج من 3,400 لـ 5,400 (و6,500 على الزرعة)،")],
    "en/index.html": [("crowns EGP 3,400–5,400 (6,500 on an implant), veneers EGP 5,000 per tooth and implants",
                       "veneers EGP 5,000 per tooth, crowns EGP 3,400–5,400 (6,500 on an implant) and implants")],
    "en/english-speaking-dentist-6th-of-october.html": [
        ("crown 3,400–5,400; veneers 5,000 per tooth;", "veneers 5,000 per tooth; crown 3,400–5,400;")],
}

changed = []
for rel in ["dental-prices.html", "en/dental-prices.html", *SWAPS]:
    f = root / rel
    if not f.exists():
        continue
    s = f.read_text(encoding="utf-8")
    new = sort_table(s) if rel.endswith("dental-prices.html") else s
    for old, rep in SWAPS.get(rel, []):
        new = new.replace(old, rep)
    if new != s:
        f.write_text(new, encoding="utf-8")
        changed.append(rel)

llms = root / "llms.txt"
if llms.exists():
    t = llms.read_text(encoding="utf-8")
    old = ("- Crown on a natural tooth: 3,400 (Korean material) or 5,400 (German material)\n"
           "- Crown on an implant (German zirconia): 6,500\n- Veneers: 5,000 per tooth\n")
    if old in t:
        t = t.replace(old, "- Veneers: 5,000 per tooth\n"
                           "- Crown on a natural tooth: 3,400 (Korean material) or 5,400 (German material)\n"
                           "- Crown on an implant (German zirconia): 6,500\n")
        llms.write_text(t, encoding="utf-8")
        changed.append("llms.txt")

print("price-order:", changed)

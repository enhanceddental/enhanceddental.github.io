"""English price pages for patients abroad: approximate prices in pounds, euros and dollars
(Egyptian Customs Authority rates, 23 December 2026) in the "Coming from abroad" sections of
the implant and veneer price pages and on the general price list, plus price-detail links from
the price list's veneer and implant rows. Prices themselves are unchanged (EGP). Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
MARK = "<!--fx-2026-12-23-->"
GBP, EUR, USD = 69, 58, 54
RATE_NOTE = ("Approximate, using EGP 69 to £1, EGP 58 to €1 and EGP 54 to $1 (Egyptian Customs "
             "Authority rates, 23 December 2026). You pay the Egyptian-pound price, so the amount in "
             "your currency moves with the exchange rate.")
TH = 'style="text-align:start;padding:10px 12px;border-bottom:1px solid var(--line);color:var(--gold)"'
TD = 'style="padding:10px 12px;border-bottom:1px solid var(--line)"'

def fx(egp):
    return "£{:,}".format(round(egp / GBP)), "€{:,}".format(round(egp / EUR)), "${:,}".format(round(egp / USD))

def table(rows, first="Treatment"):
    head = "".join(f"<th {TH}>{h}</th>" for h in (first, "EGP", "GBP", "EUR", "USD"))
    body = ""
    for label, egp, pre in rows:
        g, e, u = fx(egp)
        body += (f"<tr><td {TD}>{label}</td><td {TD}>{pre}{egp:,}</td><td {TD}>about {g}</td>"
                 f"<td {TD}>about {e}</td><td {TD}>about {u}</td></tr>")
    return (f'<div style="overflow-x:auto;margin:0 0 16px"><table style="width:100%;border-collapse:collapse;'
            f'font-size:15px"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'
            f'<p class="muted" style="font-size:.9em">{RATE_NOTE}</p>')

def load(f):
    p = root / f
    return p, p.read_text(encoding="utf-8")

def after_abroad_first_p(f, block):
    p, s = load(f)
    if MARK in s:
        print(f"fx prices: {f} already"); return
    if s.count('<h2 id="from-abroad">') != 1:
        raise SystemExit(f"fx prices: from-abroad heading not found once in {f}")
    i = s.index('<h2 id="from-abroad">')
    j = s.index("</p>", i) + len("</p>")
    s = s[:j] + MARK + block + s[j:]
    p.write_text(s, encoding="utf-8")
    print(f"fx prices: {f} done")

after_abroad_first_p("en/dental-implant-cost.html",
    "<p>One tooth, implant and German zirconia crown together:</p>" + table([
        ("Egyptian implant (DUAL) + crown", 12500, ""),
        ("Korean implant (Neobiotech IS-III) + crown", 17500, ""),
        ("Swiss implant (ROOTT) + crown", 19500, ""),
        ("Swiss implant (Straumann) + crown", 31500, "")], first="Option"))

after_abroad_first_p("en/veneers-cost.html",
    table([("Composite veneer, per tooth", 2500, "from "), ("E.max veneer, per tooth", 5000, "")]) +
    "<p>If you live abroad, send us a smiling photo and a close-up of your front teeth on WhatsApp before you "
    "book your trip. The prosthodontist can tell you what your case may need; the number of teeth, the visits "
    "and the final price are confirmed at the examination in the clinic.</p>")

# General price list
f = "en/dental-prices.html"
p, s = load(f)
if MARK in s:
    print(f"fx prices: {f} already")
else:
    jobs = [
        (f"<td {TD}>Total depends on the number of teeth</td>",
         f'<td {TD}>Total depends on the number of teeth · <a href="veneers-cost.html">Veneer price details</a></td>'),
        (f"<td {TD}>Added to the implant price</td>",
         f'<td {TD}>Added to the implant price · <a href="dental-implant-cost.html">Implant price details</a></td>'),
    ]
    note = ("<p>Prices are in Egyptian pounds and may change. The price for your case depends on what the "
            "examination and X-ray show, and you get it in writing before any treatment starts. Nothing is "
            "added without your agreement.</p>")
    jobs.append((note, note + MARK +
        '<h2 id="other-currencies">For patients from abroad: pounds, euros and dollars</h2>' + table([
            ("Check-up with X-ray", 500, ""), ("Teeth whitening (in-clinic)", 3000, "from "),
            ("Composite veneer, per tooth", 2500, "from "), ("E.max veneer, per tooth", 5000, ""),
            ("Crown (German zirconia)", 5400, ""), ("Implant + crown, one tooth", 12500, "from ")]) +
        '<p>More on <a href="veneers-cost.html">veneer prices</a>, <a href="dental-implant-cost.html">implant prices</a> '
        'and <a href="dental-care-for-visitors-to-egypt.html">dental care for visitors to Egypt</a>.</p>'))
    for old, new in jobs:
        if s.count(old) != 1:
            raise SystemExit(f"fx prices: anchor not found once in {f} ({s.count(old)}): {old[:60]!r}")
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")
    print(f"fx prices: {f} done")

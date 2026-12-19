"""English price pages for patients abroad: approximate prices in pounds, euros and dollars
(Egyptian Customs Authority rates, 19 December 2026), titles that match "in Egypt" searches,
and price-detail links from the general price list to the veneer and implant pages, so each
price search has one main page. Prices themselves are unchanged (EGP). Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
MARK = "<!--fx-2026-12-19-->"
GBP, EUR, USD = 69, 58, 54
RATE_NOTE = ("Approximate, using EGP 69 to £1, EGP 58 to €1 and EGP 54 to $1 (Egyptian Customs "
             "Authority rates, 19 December 2026). You pay the Egyptian-pound price, so the amount in "
             "your currency moves with the exchange rate.")
TH = 'style="text-align:start;padding:10px 12px;border-bottom:1px solid var(--line);color:var(--gold)"'
TD = 'style="padding:10px 12px;border-bottom:1px solid var(--line)"'

def fx(egp):
    return "£{:,}".format(round(egp / GBP)), "€{:,}".format(round(egp / EUR)), "${:,}".format(round(egp / USD))

def table(rows, first="Treatment"):
    head = "".join(f"<th {TH}>{h}</th>" for h in (first, "EGP", "GBP", "EUR", "USD"))
    body = ""
    for label, egp, suffix in rows:
        g, e, u = fx(egp)
        body += (f"<tr><td {TD}>{label}</td><td {TD}>{egp:,}{suffix}</td><td {TD}>about {g}</td>"
                 f"<td {TD}>about {e}</td><td {TD}>about {u}</td></tr>")
    return (f'<div style="overflow-x:auto;margin:0 0 16px"><table style="width:100%;border-collapse:collapse;'
            f'font-size:15px"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'
            f'<p class="muted" style="font-size:.9em">{RATE_NOTE}</p>')

def patch(f, jobs):
    p = root / f
    s = p.read_text(encoding="utf-8")
    if MARK in s:
        print(f"fx prices: {f} already"); return
    for old, new in jobs:
        if s.count(old) != 1:
            raise SystemExit(f"fx prices: anchor not found once in {f} ({s.count(old)}): {old[:60]!r}")
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")
    print(f"fx prices: {f} done")

# Implant cost page
imp_title_old = "Dental Implant Cost in Egypt: From EGP 6,000 | Enhanced"
imp_title_new = "Dental Implants in Egypt: Prices in EGP, £, € and $ | Enhanced"
imp_desc_old = ("Dental implant prices in 6th of October, Egypt: Egyptian EGP 6,000, Korean EGP 11,000, "
                "Swiss EGP 13,000, zirconia crown EGP 6,500. Final price after your exam.")
imp_desc_new = ("Dental implant prices in Egypt at Enhanced, 6th of October: implant with crown from "
                "EGP 12,500 (about £181, €216, $231). Final price after your X-ray.")
imp_abroad_old = ('<h2 id="from-abroad">Coming from abroad for an implant</h2><p>Visitors to Egypt pay the same '
                  'prices as Egyptian patients, shown above in Egyptian pounds. You can pay by card, or in cash in '
                  'Egyptian pounds, US dollars or euros.</p>')
imp_abroad_new = imp_abroad_old + MARK + (
    "<p>One tooth, implant and German zirconia crown together:</p>"
    + table([("Egyptian implant + crown", 12500, ""), ("Korean implant + crown", 17500, ""),
             ("Swiss implant + crown", 19500, "")], first="Option"))
patch("en/dental-implant-cost.html", [
    (f"<title>{imp_title_old}</title>", f"<title>{imp_title_new}</title>"),
    (f'<meta property="og:title" content="{imp_title_old}"', f'<meta property="og:title" content="{imp_title_new}"'),
    (f'<meta name="description" content="{imp_desc_old}"', f'<meta name="description" content="{imp_desc_new}"'),
    (f'<meta property="og:description" content="{imp_desc_old}"', f'<meta property="og:description" content="{imp_desc_new}"'),
    (imp_abroad_old, imp_abroad_new),
    ('<time datetime="2026-11-30">Last updated: 30 November 2026</time>',
     '<time datetime="2026-12-19">Last updated: 19 December 2026</time>'),
])

# Veneer cost page
ven_title_old = "Veneer Cost in Egypt, 6th of October: EGP 5,000 per Tooth"
ven_title_new = "Veneers in Egypt: Cost per Tooth in EGP, £, € and $ | Enhanced"
ven_desc_old = ("Veneers at Enhanced Dental Clinic, 6th of October: EGP 5,000 per tooth, and what affects "
                "the cost. Clear prices, updated November 2026.")
ven_desc_new = ("Veneers in Egypt at Enhanced, 6th of October: EGP 5,000 per tooth (about £72, €86, $93). "
                "What affects the cost, and planning a trip from abroad.")
ven_abroad_old = ('<h2 id="from-abroad">Coming from abroad for veneers</h2><p>Visitors to Egypt pay the same '
                  'prices as Egyptian patients, shown above in Egyptian pounds. You can pay by card, or in cash in '
                  'Egyptian pounds, US dollars or euros.</p>')
ven_abroad_new = ven_abroad_old + MARK + table([("Veneer, per tooth", 5000, "")]) + (
    "<p>If you live abroad, send us a smiling photo and a close-up of your front teeth on WhatsApp before you "
    "book your trip. The prosthodontist can tell you what your case may need; the number of teeth, the visits "
    "and the final price are confirmed at the examination in the clinic.</p>")
patch("en/veneers-cost.html", [
    (f"<title>{ven_title_old}</title>", f"<title>{ven_title_new}</title>"),
    (f'<meta property="og:title" content="{ven_title_old}"', f'<meta property="og:title" content="{ven_title_new}"'),
    (f'<meta name="description" content="{ven_desc_old}"', f'<meta name="description" content="{ven_desc_new}"'),
    (f'<meta property="og:description" content="{ven_desc_old}"', f'<meta property="og:description" content="{ven_desc_new}"'),
    (ven_abroad_old, ven_abroad_new),
    ('<time datetime="2026-12-02">Last updated: 2 December 2026</time>',
     '<time datetime="2026-12-19">Last updated: 19 December 2026</time>'),
])

# General price list: detail links for veneers and implants, plus a short currency table
pr_note_old = ("<p>Prices are in Egyptian pounds and may change. The price for your case depends on what the "
               "examination and X-ray show, and you get it in writing before any treatment starts. Nothing is "
               "added without your agreement.</p>")
pr_note_new = pr_note_old + MARK + (
    '<h2 id="other-currencies">For patients from abroad: pounds, euros and dollars</h2>'
    + table([("Check-up with X-ray", 500, ""), ("Teeth whitening (in-clinic)", 3000, " (from)"),
             ("Veneer, per tooth", 5000, ""), ("Crown (German material)", 5400, ""),
             ("Implant + crown, one tooth", 12500, " (from)")])
    + '<p>More on <a href="veneers-cost.html">veneer prices</a>, <a href="dental-implant-cost.html">implant prices</a> '
      'and <a href="dental-care-for-visitors-to-egypt.html">dental care for visitors to Egypt</a>.</p>')
patch("en/dental-prices.html", [
    (f"<td {TD}>Total depends on the number of teeth</td>",
     f'<td {TD}>Total depends on the number of teeth · <a href="veneers-cost.html">Veneer price details</a></td>'),
    (f"<td {TD}>Added to the implant price</td>",
     f'<td {TD}>Added to the implant price · <a href="dental-implant-cost.html">Implant price details</a></td>'),
    (pr_note_old, pr_note_new),
])

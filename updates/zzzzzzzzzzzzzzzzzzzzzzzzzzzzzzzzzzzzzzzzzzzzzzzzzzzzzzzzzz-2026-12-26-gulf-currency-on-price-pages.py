"""26 Dec 2026 (tourists channel, "Improve our presence for gulf patients"): Gulf currencies on existing price lists.
1. Arabic price list: approximate prices in Saudi riyal, UAE dirham, Kuwaiti dinar and Qatari riyal, with links to the
   Gulf questions page and the six Gulf country pages.
2. English price list: the same Gulf table under the pounds, euros and dollars table, linking to the Gulf questions page.
3. Arabic Hollywood smile page: one line with the 10-tooth totals in Gulf currencies and a link to the Gulf page
   (Kuwaiti and Emirati searches for Hollywood smile land on this page).
No new pages, no title or description changes. Rates and rounding are the ones the Gulf country pages use
(Central Bank of Egypt, 22 December 2026): refresh them together. Must run after the Gulf country pages script.
Idempotent; stops the build if an anchor has changed."""
import sys, pathlib

root = pathlib.Path(sys.argv[1])
MARK = "<!--gulf-fx-2026-12-26-->"
GOLD = 'style="color:var(--gold)"'
TH = 'style="text-align:start;padding:10px 12px;border-bottom:1px solid var(--line);color:var(--gold)"'
TD = 'style="padding:10px 12px;border-bottom:1px solid var(--line)"'

# code, Arabic name, English name, EGP per unit, decimals (same as the Gulf country pages)
CUR = [("SAR", "ريال سعودي", "Saudi riyal", 14.37, 0), ("AED", "درهم إماراتي", "UAE dirham", 14.67, 0),
       ("KWD", "دينار كويتي", "Kuwaiti dinar", 173.6, 1), ("QAR", "ريال قطري", "Qatari riyal", 14.77, 0)]

# Arabic label, English label, lowest EGP, highest EGP (None = "from")
ROWS = [("التبييض في العيادة", "Teeth whitening (in-clinic)", 3000, None),
        ("فينير كومبوزيت، للسن", "Composite veneer, per tooth", 2500, None),
        ("فينير إيماكس، للسن", "E.max veneer, per tooth", 5000, 5000),
        ("تاج زيركون على سن طبيعية", "Zirconia crown on a natural tooth", 3400, 5400),
        ("زرعة مع تاج زيركون ألماني، للسن", "Implant with German zirconia crown, one tooth", 12500, 31500)]


def must(ok, msg):
    if not ok: raise SystemExit("gulf-fx: " + msg)


def money(v, rate, dec):
    x = v / rate
    return f"{x:.0f}" if dec else f"{round(x / 5) * 5:,}"


def cell(lo, hi, rate, dec, ar):
    a = money(lo, rate, dec)
    if hi is None: return (f"من نحو {a}" if ar else f"from about {a}")
    if hi == lo: return (f"نحو {a}" if ar else f"about {a}")
    b = money(hi, rate, dec)
    return (f"نحو {a} إلى {b}" if ar else f"about {a} to {b}")


def egp(lo, hi, ar):
    if hi is None: return (f"من {lo:,}" if ar else f"from {lo:,}")
    if hi == lo: return f"{lo:,}"
    return (f"{lo:,} إلى {hi:,}" if ar else f"{lo:,} to {hi:,}")


def table(ar):
    head = ["العلاج" if ar else "Treatment", "جنيه" if ar else "EGP"] + [c[1] if ar else c[2] for c in CUR]
    out = f'<div style="overflow-x:auto;margin:0 0 16px"><table style="width:100%;border-collapse:collapse;font-size:15px"><thead><tr>'
    out += "".join(f"<th {TH}>{h}</th>" for h in head) + "</tr></thead><tbody>"
    for r in ROWS:
        cells = [r[0] if ar else r[1], egp(r[2], r[3], ar)] + [cell(r[2], r[3], c[3], c[4], ar) for c in CUR]
        out += "<tr>" + "".join(f"<td {TD}>{x}</td>" for x in cells) + "</tr>"
    return out + "</tbody></table></div>"


def read(p): return (root / p).read_text(encoding="utf-8")


def write(p, s):
    if read(p) != s: (root / p).write_text(s, encoding="utf-8")


def insert_before(path, anchor, block):
    s = read(path)
    if MARK in s: return
    must(s.count(anchor) == 1, f"{path}: anchor not found once: {anchor[:40]}")
    write(path, s.replace(anchor, MARK + block + anchor, 1))


for p in ["dental-treatment-egypt-gulf-faq.html", "en/dental-treatment-egypt-gulf-faq.html"] + [f"dental-treatment-egypt-{c}.html" for c in ("saudi-arabia", "uae", "kuwait", "qatar", "bahrain", "oman")]:
    must((root / p).exists(), f"{p} missing")

COUNTRIES = [("dental-treatment-egypt-saudi-arabia", "السعودية"), ("dental-treatment-egypt-uae", "الإمارات"), ("dental-treatment-egypt-kuwait", "الكويت"),
             ("dental-treatment-egypt-qatar", "قطر"), ("dental-treatment-egypt-bahrain", "البحرين"), ("dental-treatment-egypt-oman", "عُمان")]

# 1. Arabic price list
ar_links = "، ".join(f'<a href="{p}.html" {GOLD}>{n}</a>' for p, n in COUNTRIES)
insert_before("dental-prices.html", '<h2 id="examples">',
    '<h2 id="gulf-currencies">لو جاي من الخليج: الأسعار التقريبية بعملتك</h2>' + table(True)
    + '<p class="muted" style="font-size:.9em">أرقام تقريبية بأسعار صرف البنك المركزي المصري في 22 ديسمبر 2026. بتدفع السعر بالجنيه المصري، فالمقابل بعملتك بيتغير مع سعر الصرف. ومش شامل الطيران والإقامة.</p>'
    + f'<p>عدد الرحلات والزيارات لكل علاج في <a href="dental-treatment-egypt-gulf-faq.html" {GOLD}>أسئلة القادمين من الخليج</a>، وصفحة لكل بلد: {ar_links}.</p>')

# 2. English price list (under the pounds, euros and dollars table)
insert_before("en/dental-prices.html", '<h2 id="examples">',
    '<h2 id="gulf-currencies">For patients from the Gulf: riyals, dirhams and dinars</h2>' + table(False)
    + '<p class="muted" style="font-size:.9em">Approximate, using Central Bank of Egypt rates from 22 December 2026. You pay the Egyptian-pound price, so the amount in your currency moves with the exchange rate. Flights and your stay are not included.</p>'
    + f'<p>Trips and visits for each treatment: <a href="dental-treatment-egypt-gulf-faq.html" {GOLD}>questions from Gulf patients</a>.</p>')

# 3. Arabic Hollywood smile page: one line under the price table note
s = read("hollywood-smile.html")
if MARK not in s:
    anchor = '<h2>مناسبة لمين؟</h2>'
    must(s.count(anchor) == 1, "hollywood-smile: anchor not found once")
    must("50,000 جنيه" in s and "من 25,000 جنيه" in s, "hollywood-smile: 10-tooth prices changed, update this line")
    em = "، أو ".join(f"{money(50000, c[3], c[4])} {c[1]}" for c in CUR)
    co = "، أو ".join(f"{money(25000, c[3], c[4])} {c[1]}" for c in CUR)
    line = (f'<p>جاي من الخليج؟ 10 سنان إيماكس بـ50,000 جنيه تساوي نحو {em}. و10 سنان كومبوزيت من 25,000 جنيه، أي من نحو {co}. '
            f'أرقام تقريبية بسعر صرف 22 ديسمبر 2026، والدفع بالجنيه. <a href="dental-treatment-egypt-gulf-faq.html" {GOLD}>تخطيط رحلتك من الخليج</a></p>')
    write("hollywood-smile.html", s.replace(anchor, MARK + line + anchor, 1))

"""Veneer cost estimator on the veneer price page (AR + EN), and links to it from the veneers and
Hollywood smile pages. Built 31 Dec 2026, companion to the implant and root canal estimators.
Prices are read from the site's own price tables, so the estimate can never differ from them.
E.max is a fixed price per tooth; composite and whitening are starting prices, so those totals say "from".
Hidden without JavaScript. Idempotent; stops the build if a price row is missing."""
import sys, re, json, pathlib

root = pathlib.Path(sys.argv[1])
MARK = 'id="veneer-estimate"'
WA = "201033522085"
source = next(pathlib.Path(__file__).parent.glob("*-implant-cost-estimator.py")).read_text(encoding="utf-8")
CSS = "".join(re.findall(r"'([^'\n]*)'", source[source.index("CSS = ("):source.index("PAGES = {")]))

PAGES = {
 "": dict(
  rows=["فينير إيماكس (بورسلين)", "فينير كومبوزيت"], names=["إيماكس (بورسلين)", "كومبوزيت"],
  h="احسب تكلفة الفينير", kind="نوع الفينير", num="عدد السنان", extra="تبييض باقي السنان قبلها",
  opts=["من غير تبييض", "مع تبييض في العيادة"],
  counts={1: "سنة واحدة", 2: "سنتين", **{i: f"{i} سنان" for i in range(3, 11)}, 12: "12 سنة", 16: "16 سنة", 20: "20 سنة"},
  part="الفينير", wpart="التبييض", total="الإجمالي", low="من {} جنيه", cur="{} جنيه", none="من غير تبييض",
  note="ده تقدير مش سعر نهائي. مش شامل الكشف مع الأشعة (500 جنيه) ولا أي علاج تحتاجه قبل الفينير، زي حشو أو علاج لثة.",
  more="الفينير بيفضل بلونه ومش بيتبيّض بعد التركيب، علشان كده لو هتبيّض باقي سنانك بيكون قبله. في الكشف بنحدد معاك العدد المناسب، وبتاخد السعر النهائي مكتوب قبل ما نبدأ.",
  btn="ابعت التقدير على واتساب", msg="أهلاً، عايز أحجز استشارة فينير. التقدير من الموقع: {k}، {n}{w}، الإجمالي {t}.", w="، مع تبييض باقي السنان"),
 "en/": dict(
  rows=["E.max (porcelain) veneer", "Composite veneer"], names=["E.max (porcelain)", "Composite"],
  h="Estimate your veneer cost", kind="Type of veneer", num="Number of teeth", extra="Whiten the other teeth first",
  opts=["No whitening", "With in-clinic whitening"],
  counts={1: "1 tooth", **{i: f"{i} teeth" for i in (*range(2, 11), 12, 16, 20)}},
  part="Veneers", wpart="Whitening", total="Total", low="From EGP {}", cur="EGP {}", none="No whitening",
  note="This is an estimate, not a final price. It doesn't include the check-up with X-ray (EGP 500) or any treatment you need before veneers, such as a filling or gum treatment.",
  more="Veneers keep their colour and can't be whitened once fitted, so if you want your other teeth whiter, that comes first. At the check-up we agree the right number with you, and you get the final price in writing before we start.",
  btn="Send this estimate on WhatsApp", msg="Hello, I'd like to book a veneer consultation. Estimate from the website: {k}, {n}{w}, total {t}.", w=", with whitening of the other teeth"),
}

JS = """<script>(function(){var b=document.getElementById('veneer-estimate');if(!b)return;var d=%s,q=function(s){return b.querySelector(s)},
k=q('#vne-type'),n=q('#vne-count'),x=q('#vne-white'),a=q('a.btn');function m(f,v){return f.replace('{}',v.toLocaleString('en-US'))}
function go(){var o=d.rows[k.value],w=x.value==='1',v=o[1]*n.value,f=o[2]||w?d.low:d.cur,t=m(f,v+(w?d.white:0));
q('.i').textContent=m(o[2]?d.low:d.cur,v);q('.c').textContent=w?m(d.low,d.white):d.none;q('.t').textContent=t;
a.href='https://wa.me/'+d.wa+'?text='+encodeURIComponent(d.msg.replace('{k}',o[0]).replace('{n}',n.options[n.selectedIndex].text).replace('{w}',w?d.w:'').replace('{t}',t.replace(/^From/,'from')))}
[k,n,x].forEach(function(e){e.addEventListener('change',go)});go();b.hidden=false})();</script>"""


def price(html, cell, page, name):
    found = re.findall(rf"<tr><td[^>]*>{cell}</td><td[^>]*>([^<\d]*)([\d,]+)[^<]*</td>", html)
    if len(found) != 1:
        raise SystemExit(f"veneer estimator: price row {name!r} found {len(found)} times in {page}")
    return int(found[0][1].replace(",", "")), bool(found[0][0].replace("EGP", "").strip())


for pre, c in PAGES.items():
    p = root / f"{pre}veneers-cost.html"
    s = p.read_text(encoding="utf-8")
    if MARK in s:
        print(f"veneer estimator {pre or 'ar'}: already"); continue
    rows = []
    for row, name in zip(c["rows"], c["names"]):
        value, low = price(s, re.escape(row), p.name, row)
        rows.append([name, value, low])
    if rows[0][2] or not rows[1][2]:
        raise SystemExit(f"veneer estimator: fixed and starting prices changed: {rows}")
    white, _ = price((root / f"{pre}dental-prices.html").read_text(encoding="utf-8"), 
                     r'<a href="teeth-whitening\.html"[^>]*>[^<]*</a>[^<]*', "dental-prices", "whitening")
    close = "</tbody></table></div>"
    # After the table by number of teeth and its one-line note.
    second = s.index(close, s.index(close) + 1)
    at = s.index("</p>", second) + 4
    if s[second + len(close):second + len(close) + 3] != "<p>":
        raise SystemExit("veneer estimator: page layout changed")
    sel = lambda i, label, opts: (f'<div class="field"><label for="{i}">{label}</label><select id="{i}">'
                                  + "".join(f'<option value="{v}"{" selected" if i == "vne-count" and v == 6 else ""}>{t}</option>' for v, t in opts) + "</select></div>")
    data = json.dumps({k: c[k] for k in ("cur", "low", "none", "msg", "w")} | {"rows": rows, "white": white, "wa": WA}, ensure_ascii=False)
    box = (f'\n{CSS}<div class="est" {MARK} role="group" aria-labelledby="vne-h" hidden><h3 id="vne-h">{c["h"]}</h3><div class="two">'
           + sel("vne-type", c["kind"], enumerate(c["names"])) + sel("vne-count", c["num"], c["counts"].items())
           + f'</div>{sel("vne-white", c["extra"], enumerate(c["opts"]))}'
           f'<dl aria-live="polite"><div><dt>{c["part"]}</dt><dd class="i"></dd></div><div><dt>{c["wpart"]}</dt><dd class="c"></dd></div>'
           f'<div class="sum"><dt>{c["total"]}</dt><dd class="t"></dd></div></dl><p>{c["note"]}</p><p>{c["more"]}</p>'
           f'<a class="btn btn-gold" href="https://wa.me/{WA}" target="_blank" rel="noopener">{c["btn"]}</a></div>{JS % data}')
    p.write_text(s[:at] + box + s[at:], encoding="utf-8")
    print(f"veneer estimator {pre or 'ar'}: added {rows} whitening {white}")

TEXT = {"": "احسب تكلفة الفينير لحالتك", "en/": "Estimate your veneer cost"}
for pre, text in TEXT.items():
    for slug in ("veneers", "hollywood-smile"):
        p = root / f"{pre}{slug}.html"
        s = p.read_text(encoding="utf-8")
        if "veneers-cost.html#veneer-estimate" in s:
            continue
        m = next((m for m in re.finditer(r'<a href="veneers-cost\.html" style="color:var\(--gold\)">[^<]*</a>', s)
                  if not re.match(r"\)?</dd>", s[m.end():m.end() + 8])), None)
        if not m:
            print(f"WARNING veneer estimator link: no place in {pre}{slug}"); continue
        p.write_text(s[:m.end()] + f' · <a href="veneers-cost.html#veneer-estimate" style="color:var(--gold)">{text}</a>' + s[m.end():], encoding="utf-8")
        print(f"veneer estimator link: {pre}{slug}")

# Arabic drop-down arrows: the two halves were swapped, so every Arabic form showed a broken arrow.
css = root / "assets/css/site.css"
s = css.read_text(encoding="utf-8")
old, new = "html[dir=rtl] .field select{background-position:14px 55%,8px 55%}", "html[dir=rtl] .field select{background-position:8px 55%,14px 55%}"
if old in s:
    css.write_text(s.replace(old, new), encoding="utf-8"); print("arabic select arrow: fixed")
elif new not in s:
    print("WARNING arabic select arrow: rule not found")

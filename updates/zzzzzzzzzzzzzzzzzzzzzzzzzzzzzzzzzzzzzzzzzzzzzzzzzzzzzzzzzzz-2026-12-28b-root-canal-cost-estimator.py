"""Root canal cost estimator on the root canal price page (AR + EN), and links to both estimators
from the implant and root canal pages. Built 28 Dec 2026, companion to the implant cost estimator.
Prices are read from the page's own price table, so the estimate can never differ from it.
Root canal prices are starting prices, so every total says "from". Hidden without JavaScript.
Idempotent; stops the build if a price row is missing, and only warns if a link has nowhere to go."""
import sys, re, json, pathlib

root = pathlib.Path(sys.argv[1])
MARK = 'id="root-canal-estimate"'
WA = "201033522085"
source = next(pathlib.Path(__file__).parent.glob("*-implant-cost-estimator.py")).read_text(encoding="utf-8")
CSS = "".join(re.findall(r"'([^'\n]*)'", source[source.index("CSS = ("):source.index("PAGES = {")]))

PAGES = {
 "": dict(
  rows=["حشو العصب", "حشو العصب + تاج (زيركون كوري)", "حشو العصب + تاج (زيركون ألماني)"],
  names=["حشو العصب من غير تاج", "حشو العصب وتاج زيركون كوري", "حشو العصب وتاج زيركون ألماني"],
  h="احسب التكلفة التقريبية", kind="العلاج", num="عدد الأسنان", counts=["سن واحدة", "سنّتين", "3 أسنان"],
  canal="حشو العصب", crowns="التيجان", total="الإجمالي يبدأ من", low="من {} جنيه", cur="{} جنيه", none="من غير تاج",
  note="ده أقل سعر ممكن مش السعر النهائي: الضروس اللي فيها قنوات أكتر أو أصعب بتزيد عنه. السعر مش شامل الكشف مع الأشعة (500 جنيه)، ولا إعادة حشو العصب لأنها بتتسعّر لوحدها.",
  more="بعد الكشف والأشعة بنقولك السن محتاجة تاج ولا لأ، وبتاخد السعر النهائي مكتوب قبل ما نبدأ.",
  btn="ابعت التقدير على واتساب", msg="أهلاً، عايز أحجز كشف لحشو العصب. التقدير من الموقع: {k}، {n}، الإجمالي يبدأ من {t}."),
 "en/": dict(
  rows=["Root canal", "Root canal + crown (Korean zirconia)", "Root canal + crown (German zirconia)"],
  names=["No crown", "Korean zirconia crown", "German zirconia crown"],
  h="Estimate your cost", kind="Crown afterwards", num="Number of teeth", counts=["1 tooth", "2 teeth", "3 teeth"],
  canal="Root canal", crowns="Crowns", total="Total starts from", low="From EGP {}", cur="EGP {}", none="No crown",
  note="This is the lowest possible price, not the final one: teeth with more canals, or difficult canals, cost more. Not included: the check-up with X-ray (EGP 500), or retreatment of an old root canal, which is priced separately.",
  more="After the examination and X-ray we tell you whether the tooth needs a crown, and you get the final price in writing before we start.",
  btn="Send this estimate on WhatsApp", msg="Hello, I'd like to book an examination for a root canal. Estimate from the website: root canal ({k}), {n}, total from {t}."),
}

JS = """<script>(function(){var b=document.getElementById('root-canal-estimate');if(!b)return;var d=%s,q=function(s){return b.querySelector(s)},
k=q('#rce-type'),n=q('#rce-count'),a=q('a.btn');function m(f,v){return f.replace('{}',v.toLocaleString('en-US'))}
function go(){var o=d.rows[k.value],c=+n.value,t=c*(o[1]+o[2]);q('.i').textContent=m(d.low,c*o[1]);q('.c').textContent=o[2]?m(d.cur,c*o[2]):d.none;q('.t').textContent=m(d.cur,t);
a.href='https://wa.me/'+d.wa+'?text='+encodeURIComponent(d.msg.replace('{k}',o[0]).replace('{n}',d.counts[c-1]).replace('{t}',m(d.cur,t)))}
k.addEventListener('change',go);n.addEventListener('change',go);go();b.hidden=false})();</script>"""

for pre, c in PAGES.items():
    p = root / f"{pre}root-canal-cost.html"
    s = p.read_text(encoding="utf-8")
    if MARK in s:
        print(f"root canal estimator {pre or 'ar'}: already"); continue
    prices, end = [], 0
    for name in c["rows"]:
        found = list(re.finditer(rf"<tr><td[^>]*>{re.escape(name)}</td><td[^>]*>[^<\d]*([\d,]+)[^<]*</td></tr>", s))
        if len(found) != 1:
            raise SystemExit(f"root canal estimator: price row {name!r} found {len(found)} times in {p.name}")
        prices.append(int(found[0].group(1).replace(",", ""))); end = max(end, found[0].end())
    if not prices[0] < prices[1] < prices[2]:
        raise SystemExit(f"root canal estimator: unexpected prices {prices}")
    rows = [[name, prices[0], price - prices[0]] for name, price in zip(c["names"], prices)]
    close = "</table></div>"
    at = s.index(close, end) + len(close)
    opts = "".join(f'<option value="{i}">{r[0]}</option>' for i, r in enumerate(rows))
    nums = "".join(f'<option value="{i}">{t}</option>' for i, t in enumerate(c["counts"], 1))
    data = json.dumps({k: c[k] for k in ("counts", "cur", "low", "none", "msg")} | {"rows": rows, "wa": WA}, ensure_ascii=False)
    box = (f'\n{CSS}<div class="est" {MARK} role="group" aria-labelledby="rce-h" hidden><h3 id="rce-h">{c["h"]}</h3>'
           f'<div class="two"><div class="field"><label for="rce-type">{c["kind"]}</label><select id="rce-type">{opts}</select></div>'
           f'<div class="field"><label for="rce-count">{c["num"]}</label><select id="rce-count">{nums}</select></div></div>'
           f'<dl aria-live="polite"><div><dt>{c["canal"]}</dt><dd class="i"></dd></div><div><dt>{c["crowns"]}</dt><dd class="c"></dd></div>'
           f'<div class="sum"><dt>{c["total"]}</dt><dd class="t"></dd></div></dl><p>{c["note"]}</p><p>{c["more"]}</p>'
           f'<a class="btn btn-gold" href="https://wa.me/{WA}" target="_blank" rel="noopener">{c["btn"]}</a></div>{JS % data}')
    p.write_text(s[:at] + box + s[at:], encoding="utf-8")
    print(f"root canal estimator {pre or 'ar'}: added")

# Links to the estimators, placed right after each page's existing link to the matching price page.
IMPLANT, CANAL = ("dental-implant-cost.html", "implant-estimate"), ("root-canal-cost.html", "root-canal-estimate")
TEXT = {("", "implant-estimate"): "احسب تكلفة الزراعة لحالتك", ("en/", "implant-estimate"): "Estimate your implant cost",
        ("", "root-canal-estimate"): "احسب تكلفة حشو العصب", ("en/", "root-canal-estimate"): "Estimate your root canal cost"}
LINKS = {"dental-implants": [IMPLANT], "implant-dentist-6th-of-october": [IMPLANT], "dental-implants-sheikh-zayed": [IMPLANT],
         "root-canal-treatment": [CANAL], "endodontist-6th-of-october": [CANAL], "root-canal-sheikh-zayed": [CANAL],
         "root-canal-vs-extraction": [CANAL, IMPLANT]}
for pre in PAGES:
    for slug, targets in LINKS.items():
        p = root / f"{pre}{slug}.html"
        s = p.read_text(encoding="utf-8")
        for page, anchor in targets:
            if f"{page}#{anchor}" in s:
                continue
            start = s.index("<main") if "<main" in s else 0
            # In running text, not in the "at a glance" list; otherwise the first plain link in the page body.
            spots = [m for m in re.finditer(rf'<a href="{re.escape(page)}"[^>]*>[^<]*</a>', s) if m.start() > start]
            body = [m for m in spots if "color:var(--gold)" in m.group(0) and not re.match(r"\)?</dd>", s[m.end():m.end() + 8])]
            if not (body or spots):
                print(f"WARNING estimator link: no place in {pre}{slug}"); continue
            m = (body or spots)[0]
            style = ' style="color:var(--gold)"' if "color:var(--gold)" in m.group(0) else ""
            s = s[:m.end()] + f' · <a href="{page}#{anchor}"{style}>{TEXT[pre, anchor]}</a>' + s[m.end():]
            p.write_text(s, encoding="utf-8")
            print(f"estimator link: {pre}{slug} -> {anchor}")

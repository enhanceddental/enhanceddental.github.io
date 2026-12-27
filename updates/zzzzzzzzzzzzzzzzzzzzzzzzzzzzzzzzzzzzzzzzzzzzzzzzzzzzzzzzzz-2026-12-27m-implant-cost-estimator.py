"""Implant cost estimator on the implant price page (AR + EN). Roadmap task 21, built 24 Dec 2026; the owner confirmed on 27 Dec that prices include the abutment.
The visitor picks an implant type and how many separate teeth, and sees implants, crowns and the total,
with a WhatsApp message that carries the choice. Every price is read from the page's own price tables, so
the estimate can never differ from them. Hidden without JavaScript: the total table above stays the answer.
Idempotent; stops the build if a price row or the insertion point is missing."""
import sys, re, json, pathlib

root = pathlib.Path(sys.argv[1])
MARK = 'id="implant-estimate"'
WA = "201033522085"

CSS = ('<style>.est{scroll-margin-top:110px;display:grid;gap:22px;margin:34px 0 40px;padding:clamp(24px,3vw,40px);border:1px solid var(--line);background:rgba(213,181,131,.05)}'
       '.est[hidden]{display:none}.est h3{margin:0;color:var(--cream)}'
       '.est .two{display:grid;gap:22px;grid-template-columns:repeat(auto-fit,minmax(210px,1fr))}'
       '.est .field label{color:var(--muted)}.est .field select{color:var(--cream);border-bottom-color:var(--gold-deep)}.est option{color:var(--ink);background:var(--ivory)}'
       '.est .field select:focus-visible{outline:2px solid var(--gold);outline-offset:4px}'
       '.est dl{margin:0;display:grid;gap:10px}.est dl div{display:flex;justify-content:space-between;gap:16px}'
       '.est dt{margin:0;color:var(--muted)}.est dd{margin:0;color:var(--cream)}.est .sum{border-top:1px solid var(--line);padding-top:14px;font-size:1.35em}'
       '.est .sum dt,.est .sum dd{color:var(--gold-hi)}.prose .est p{margin:0;color:var(--muted);font-size:.92em}.est .btn{justify-self:start}'
       '@media(max-width:560px){.est .btn{justify-self:stretch;white-space:normal;padding:0 18px}}</style>')

PAGES = {
 "": dict(
  rows=[("مصرية", "الزرعة المصرية (DUAL)"), ("كورية", "الزرعة الكورية (Neobiotech IS-III)"),
        ("سويسرية (ROOTT)", "الزرعة السويسرية (ROOTT)"), ("سويسرية (Straumann)", "الزرعة السويسرية (Straumann)")],
  h="احسب التكلفة التقريبية", kind="نوع الزرعة", num="عدد الأسنان المنفصلة",
  counts=["سن واحدة", "سنّان", "3 أسنان"], implants="الزرعات", crowns="تيجان الزيركون الألماني", total="الإجمالي التقريبي", cur="{} جنيه",
  note="يشمل السعر الدعامة التي تصل الزرعة بالتاج، ولا يشمل الكشف مع الأشعة (500 جنيه)، ولا ترقيع العظم أو رفع الجيب الأنفي إن احتاجت حالتك إليهما. هذا تقدير وليس عرض سعر: تحصل على السعر النهائي مكتوبًا بعد الكشف والأشعة.",
  more="إن كانت الأسنان المفقودة متجاورة أو أكثر من ثلاث، فقد لا تحتاج إلى زرعة لكل سن. يحدد الطبيب العدد بعد الأشعة.",
  btn="أرسل هذا التقدير على واتساب", msg="أهلاً، أريد حجز كشف لزراعة الأسنان. التقدير من الموقع: {k}، {n}، الإجمالي التقريبي {t}."),
 "en/": dict(
  rows=[("Egyptian", "Egyptian implant (DUAL)"), ("Korean", "Korean implant (Neobiotech IS-III)"),
        ("Swiss (ROOTT)", "Swiss implant (ROOTT)"), ("Swiss (Straumann)", "Swiss implant (Straumann)")],
  h="Estimate your cost", kind="Implant type", num="Separate teeth to replace",
  counts=["1 tooth", "2 teeth", "3 teeth"], implants="Implants", crowns="German zirconia crowns", total="Estimated total", cur="EGP {}",
  note="Included: the implant, the abutment that joins it to the crown, and the crown. Not included: the check-up with X-ray (EGP 500), or a bone graft or sinus lift if your case needs one. This is an estimate, not a quote: you get the final price in writing after the examination and X-ray.",
  more="If the missing teeth are side by side, or there are more than three, you may not need an implant for each one. The dentist decides the number after the X-ray.",
  btn="Send this estimate on WhatsApp", msg="Hello, I'd like to book an implant examination. Estimate from the website: {k}, {n}, estimated total {t}."),
}

JS = """<script>(function(){var b=document.getElementById('implant-estimate');if(!b)return;var d=%s,q=function(s){return b.querySelector(s)},
k=q('#est-type'),n=q('#est-count'),a=q('a.btn');function m(v){return d.cur.replace('{}',v.toLocaleString('en-US'))}
function go(){var o=d.rows[k.value],c=+n.value,t=c*(o[1]+o[2]);q('.i').textContent=m(c*o[1]);q('.c').textContent=m(c*o[2]);q('.t').textContent=m(t);
a.href='https://wa.me/'+d.wa+'?text='+encodeURIComponent(d.msg.replace('{k}',o[0]).replace('{n}',d.counts[c-1]).replace('{t}',m(t)))}
k.addEventListener('change',go);n.addEventListener('change',go);go();b.hidden=false})();</script>"""

for pre, c in PAGES.items():
    p = root / f"{pre}dental-implant-cost.html"
    s = p.read_text(encoding="utf-8")
    if MARK in s:
        print(f"implant estimator {pre or 'ar'}: already"); continue
    rows, end = [], 0
    for short, name in c["rows"]:
        found = list(re.finditer(rf"<tr><td>{re.escape(short)}</td><td>([\d,]+)</td><td>([\d,]+)</td><td><strong>[^<]*?([\d,]+)[^<]*</strong></td></tr>", s))
        if len(found) != 1:
            raise SystemExit(f"implant estimator: total row {short!r} found {len(found)} times in {p.name}")
        imp, crown, total = (int(x.replace(",", "")) for x in found[0].groups())
        if imp + crown != total:
            raise SystemExit(f"implant estimator: {short!r} does not add up ({imp} + {crown} != {total})")
        rows.append([name, imp, crown]); end = max(end, found[0].end())
    close = "</table></div>"
    at = s.index(close, end) + len(close)
    opts = "".join(f'<option value="{i}">{r[0]}</option>' for i, r in enumerate(rows))
    nums = "".join(f'<option value="{i}">{t}</option>' for i, t in enumerate(c["counts"], 1))
    data = json.dumps({k: c[k] for k in ("counts", "cur", "msg")} | {"rows": rows, "wa": WA}, ensure_ascii=False)
    box = (f'\n{CSS}<div class="est" {MARK} role="group" aria-labelledby="est-h" hidden><h3 id="est-h">{c["h"]}</h3>'
           f'<div class="two"><div class="field"><label for="est-type">{c["kind"]}</label><select id="est-type">{opts}</select></div>'
           f'<div class="field"><label for="est-count">{c["num"]}</label><select id="est-count">{nums}</select></div></div>'
           f'<dl aria-live="polite"><div><dt>{c["implants"]}</dt><dd class="i"></dd></div><div><dt>{c["crowns"]}</dt><dd class="c"></dd></div>'
           f'<div class="sum"><dt>{c["total"]}</dt><dd class="t"></dd></div></dl><p>{c["note"]}</p><p>{c["more"]}</p>'
           f'<a class="btn btn-gold" href="https://wa.me/{WA}" target="_blank" rel="noopener">{c["btn"]}</a></div>{JS % data}')
    p.write_text(s[:at] + box + s[at:], encoding="utf-8")
    print(f"implant estimator {pre or 'ar'}: added")

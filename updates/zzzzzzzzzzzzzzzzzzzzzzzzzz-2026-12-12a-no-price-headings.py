"""No prices in page headings (AR + EN), the owner's rule from 11 Dec. Idempotent.
Root canal and whitening price pages: the H1 keeps the question or topic, the price stays
in the answer, the table, the title and the description."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
edits = {
  "root-canal-cost.html": ('<h1 class="display h1">كم سعر حشو العصب؟ يبدأ من 3,000 جنيه</h1>', '<h1 class="display h1">كم سعر حشو العصب؟</h1>'),
  "whitening-cost.html": ('<h1 class="display h1">سعر تبييض الأسنان: من 3,000 جنيه</h1>', '<h1 class="display h1">سعر تبييض الأسنان</h1>'),
  "en/root-canal-cost.html": ('<h1 class="display h1">How Much Does a Root Canal Cost? From 3,000 EGP</h1>', '<h1 class="display h1">How Much Does a Root Canal Cost?</h1>'),
  "en/whitening-cost.html": ('<h1 class="display h1">Teeth Whitening Cost: From EGP 3,000</h1>', '<h1 class="display h1">Teeth Whitening Cost</h1>'),
}
for rel, (old, new) in edits.items():
    p = root / rel
    if not p.exists(): print(rel, "missing"); continue
    s = p.read_text(encoding="utf-8")
    if new in s and old not in s: continue
    if s.count(old) != 1: print(rel, "SKIP", s.count(old)); continue
    p.write_text(s.replace(old, new), encoding="utf-8"); print(rel, "ok")

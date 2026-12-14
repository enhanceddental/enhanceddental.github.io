"""Name 6 October in the main heading of three Arabic price guides (root canal, whitening,
scaling), as was done for the treatment pages on 12 Dec. No prices in headings. Titles,
body and schema unchanged. Implant and veneer price pages are left to the visitors work.
Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
H = '<h1 class="display h1">'
CHANGES = {
    "root-canal-cost.html": ("كم سعر حشو العصب؟", "كم سعر حشو العصب في 6 أكتوبر؟"),
    "whitening-cost.html": ("سعر تبييض الأسنان", "سعر تبييض الأسنان في 6 أكتوبر"),
    "scaling-cost.html": ("تنظيف الجير بكام؟ السعر وإيه اللي بيحدده",
                          "تنظيف الجير بكام في 6 أكتوبر؟ السعر وإيه اللي بيحدده"),
}
for rel, (old, new) in CHANGES.items():
    p = root / rel
    if not p.exists():
        print(rel, "missing"); continue
    s = p.read_text(encoding="utf-8")
    a, b = f"{H}{old}</h1>", f"{H}{new}</h1>"
    if b in s:
        print(rel, "already"); continue
    if s.count(a) != 1:
        print(rel, "SKIP", s.count(a)); continue
    p.write_text(s.replace(a, b), encoding="utf-8"); print(rel, "ok")

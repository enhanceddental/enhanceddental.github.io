"""Arabic implant price pages: search and share titles match how people search.
- korean-vs-swiss-implants: searches like "سعر الزرعة الكوري" and "زرعة سويسرية"
  show this page near page one; the title now opens with the price words.
- dental-implant-cost: the title no longer carries a year, so it does not go
  stale on Jan 1. The page text keeps its own dated price note unchanged.
Headings, prices and body text unchanged."""
import os, re, sys, html
root = sys.argv[1]
NEW = {
  "korean-vs-swiss-implants.html": ("زرعة كورية أم سويسرية أم مصرية؟", "سعر الزرعة الكوري والسويسري والمصري والفرق بينهم | Enhanced"),
  "dental-implant-cost.html": ("سعر زراعة الأسنان في مصر 2026", "سعر زراعة الأسنان والزرعة في مصر: من 6,000 جنيه | Enhanced"),
}
n = 0
for rel, (must, title) in NEW.items():
    p = os.path.join(root, rel)
    s = open(p, encoding="utf-8").read(); o = s
    t = html.escape(title, quote=False)
    m = re.search(r"<title>([^<]*)</title>", s)
    if not m or must not in html.unescape(m.group(1)):
        print("skip (title changed elsewhere):", rel); continue
    s = s.replace(m.group(0), f"<title>{t}</title>", 1)
    for k in ('property="og:title"', 'name="twitter:title"'):
        s = re.sub(r'(<meta ' + k + r' content=")[^"]*(")', lambda x: x.group(1) + t + x.group(2), s, count=1)
    if s != o: open(p, "w", encoding="utf-8").write(s); n += 1
print(f"implant price titles: {n} pages")

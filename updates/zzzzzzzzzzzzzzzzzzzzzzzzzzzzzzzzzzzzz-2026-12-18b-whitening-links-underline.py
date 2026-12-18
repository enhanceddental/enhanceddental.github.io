"""Two small technical fixes. Idempotent.

1. The whitening price page had only 4 internal links pointing to it. Link it from
   the cosmetic dentistry and sensitivity-after-whitening pages (AR + EN).
2. Lighthouse 'links rely on color' (accessibility 92): give in-text links a
   faint gold underline so they are visible without relying on colour alone.
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
n = 0

def edit(rel, old, new, marker):
    global n
    f = root / rel
    if not f.exists():
        print("missing", rel); return
    s = f.read_text(encoding="utf-8")
    if marker in s or old not in s:
        return
    f.write_text(s.replace(old, new, 1), encoding="utf-8")
    n += 1

edit("cosmetic-dentistry.html",
     '<li><a href="veneers-cost.html">سعر الفينير في 6 أكتوبر 2026</a></li></ul>',
     '<li><a href="veneers-cost.html">سعر الفينير في 6 أكتوبر 2026</a></li><li><a href="whitening-cost.html">سعر تبييض الأسنان في 6 أكتوبر 2026</a></li></ul>',
     '<li><a href="whitening-cost.html">')
edit("en/cosmetic-dentistry.html",
     '<li><a href="veneers-cost.html">Veneer Cost in 6th of October (2026)</a></li></ul>',
     '<li><a href="veneers-cost.html">Veneer Cost in 6th of October (2026)</a></li><li><a href="whitening-cost.html">Teeth Whitening Cost in 6th of October (2026)</a></li></ul>',
     '<li><a href="whitening-cost.html">')
edit("sensitivity-after-teeth-whitening.html",
     '<p><a href="teeth-whitening.html" style="color:var(--gold)">اعرف أكتر عن تبييض الأسنان</a></p>',
     '<p><a href="teeth-whitening.html" style="color:var(--gold)">اعرف أكتر عن تبييض الأسنان</a></p><p><a href="whitening-cost.html" style="color:var(--gold)">سعر تبييض الأسنان في 6 أكتوبر</a></p>',
     'href="whitening-cost.html"')
edit("en/sensitivity-after-teeth-whitening.html",
     '<p><a href="teeth-whitening.html" style="color:var(--gold)">More about Teeth Whitening</a></p>',
     '<p><a href="teeth-whitening.html" style="color:var(--gold)">More about Teeth Whitening</a></p><p><a href="whitening-cost.html" style="color:var(--gold)">Teeth Whitening Price in 6th of October</a></p>',
     'href="whitening-cost.html"')

css = root / "assets/css/site.css"
MARK = "/* link-underline 2026-12-18 */"
s = css.read_text(encoding="utf-8")
if MARK not in s:
    s += ("\n" + MARK + "\n"
          ".prose p a,.prose li a,.aeo-facts dd a,.note a,a[style=\"color:var(--gold)\"]"
          "{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:4px;"
          "text-decoration-color:rgba(213,181,131,.5)}\n"
          ".prose p a:hover,.prose li a:hover,.aeo-facts dd a:hover,a[style=\"color:var(--gold)\"]:hover"
          "{text-decoration-color:currentColor}\n")
    css.write_text(s, encoding="utf-8")
    n += 1
print("whitening links + underline:", n, "files")

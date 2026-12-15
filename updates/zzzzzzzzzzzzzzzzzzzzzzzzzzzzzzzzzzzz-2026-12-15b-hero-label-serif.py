"""Owner asked (15 Dec): the small gold label above the home H1 ("Enhanced Dental Clinic ·
6th of October") should use the same serif as "Smiles, refined.", upright, all lowercase
("Not capital"). Lowercase is done in CSS so the page text stays as written for SEO.
Adds class hero-label to that span on the AR and EN home pages and appends its CSS
(EN: Bodoni display serif, lowercase; AR: the Arabic display face). Text unchanged.
Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
OLD = '<span class="eyebrow" style="display:flex;margin:0 0 18px">'
NEW = '<span class="eyebrow hero-label" style="display:flex;margin:0 0 18px">'
for rel in ("index.html", "en/index.html"):
    p = root / rel
    s = p.read_text(encoding="utf-8")
    if NEW in s:
        print(rel, "already"); continue
    if s.count(OLD) != 1:
        print(rel, "SKIP", s.count(OLD)); continue
    p.write_text(s.replace(OLD, NEW), encoding="utf-8"); print(rel, "ok")
css = root / "assets/css/site.css"
c = css.read_text(encoding="utf-8")
MARK = "/* hero-label 2026-12-15 */"
if MARK not in c:
    c += ("\n" + MARK + "\n"
          ".eyebrow.hero-label{font:400 clamp(17px,4.6vw,21px)/1.3 var(--f-display-lat);"
          "letter-spacing:.01em;text-transform:lowercase;font-style:normal;color:var(--gold)}\n"
          "html[lang=ar] .eyebrow.hero-label{font:500 clamp(15px,4vw,18px)/1.5 var(--f-display-ar);"
          "letter-spacing:0}\n")
    css.write_text(c, encoding="utf-8"); print("css ok")

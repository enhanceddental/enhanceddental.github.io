"""Home page FAQ "where can I get implants in October": add a link to the implant price page
next to the existing implant page link (AR + EN). Google lists the Arabic price page as
discovered but not yet crawled; a link from the home page helps it get crawled. Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
JOBS = [
 ("index.html",
  '<a href="dental-implants.html">زراعة الأسنان</a>.</p></details><details><summary>فيه عيادة أسنان كويسة قريبة من الشيخ زايد؟',
  '<a href="dental-implants.html">زراعة الأسنان</a>، و<a href="dental-implant-cost.html">تفاصيل سعر الزراعة</a>.</p></details><details><summary>فيه عيادة أسنان كويسة قريبة من الشيخ زايد؟'),
 ("en/index.html",
  '<a href="dental-implants.html">Dental implants</a>.</p></details><details><summary>Is there a good dental clinic near Sheikh Zayed?',
  '<a href="dental-implants.html">Dental implants</a> and <a href="dental-implant-cost.html">implant prices in detail</a>.</p></details><details><summary>Is there a good dental clinic near Sheikh Zayed?'),
]
for f, old, new in JOBS:
    p = root / f
    s = p.read_text(encoding="utf-8")
    if new in s:
        print(f"home implant price link: {f} already"); continue
    if s.count(old) != 1:
        raise SystemExit(f"home implant price link: anchor not found once in {f} ({s.count(old)})")
    p.write_text(s.replace(old, new), encoding="utf-8")
    print(f"home implant price link: {f} done")

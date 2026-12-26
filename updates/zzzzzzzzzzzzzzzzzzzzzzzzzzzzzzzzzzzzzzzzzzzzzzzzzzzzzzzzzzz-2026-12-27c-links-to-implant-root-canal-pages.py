"""Dr. Ahmed, 27 Dec 2026: lead 6th of October for implants and root canal treatment. The city pages and the home page now link to the
detail pages (prices, full-mouth implants, retreatment). Links only. Idempotent; stops the build on a missing anchor."""
import sys, pathlib

root = pathlib.Path(sys.argv[1])
G = 'style="color:var(--gold)"'
TEXT = {
 "": {"implants": f'<a href="dental-implant-cost.html" {G}>الأسعار</a> · <a href="full-mouth-dental-implants.html" {G}>زراعة الفك بالكامل</a>',
      "root": f'<a href="root-canal-cost.html" {G}>السعر</a> · <a href="root-canal-retreatment.html" {G}>إعادة حشو العصب لو الألم رجع</a>',
      "home": ('<a href="dental-implant-cost.html">تفاصيل سعر الزراعة</a>.', '<a href="dental-implant-cost.html">تفاصيل سعر الزراعة</a>، و<a href="full-mouth-dental-implants.html">زراعة الأسنان بالكامل</a>.')},
 "en/": {"implants": f'<a href="dental-implant-cost.html" {G}>Prices</a> · <a href="full-mouth-dental-implants.html" {G}>Full-mouth implants</a>',
         "root": f'<a href="root-canal-cost.html" {G}>Price</a> · <a href="root-canal-retreatment.html" {G}>Retreatment if the pain is back</a>',
         "home": ('<a href="dental-implants.html">Dental implants</a> and <a href="dental-implant-cost.html">implant prices in detail</a>.',
                  '<a href="dental-implants.html">Dental implants</a>, <a href="dental-implant-cost.html">implant prices in detail</a> and <a href="full-mouth-dental-implants.html">full-mouth implants</a>.')},
}


def must(ok, msg):
    if not ok: raise SystemExit("implant-links: " + msg)


for pre, t in TEXT.items():
    for page in ("dentist-6th-of-october", "dentist-sheikh-zayed"):
        p = root / f"{pre}{page}.html"; s = p.read_text(encoding="utf-8")
        for target, key in (("dental-implants", "implants"), ("root-canal-treatment", "root")):
            if t[key] in s: continue
            rows = [r for r in s.split("<li>") if r.startswith(f'<a href="{target}.html">') and "</a> – " in r]  # the treatment list, not the footer
            must(len(rows) == 1, f"{p.name}: {target} line, expected 1, got {len(rows)}")
            line = rows[0][:rows[0].index("</li>")]; s = s.replace(line + "</li>", f"{line} {t[key]}</li>", 1)
        p.write_text(s, encoding="utf-8")
    p = root / f"{pre}index.html"; s = p.read_text(encoding="utf-8"); old, new = t["home"]
    if new not in s: must(s.count(old) == 1, f"{pre}index.html: implant price link not found"); p.write_text(s.replace(old, new), encoding="utf-8")
print("implant-links: city pages and home page linked, in both languages")

"""30 Dec 2026: the footer treatment list named only some treatments, so braces, gum treatment, bridges, night guards
and full-mouth implants had 11 to 23 pages linking to them against 90 or more for the others.
Adds them to the list on every Arabic and English page. Footer only; idempotent."""
import sys, re, pathlib

root = pathlib.Path(sys.argv[1])
LISTS = {
    "العلاجات": (  # after this link, add (page, words)
        ("dental-implants.html", "full-mouth-dental-implants.html", "زراعة الفم بالكامل"),
        ("dental-crowns.html", "dental-bridges.html", "كوبري الأسنان"),
        ("dental-bridges.html", "orthodontics.html", "تقويم الأسنان"),
        ("orthodontics.html", "gum-treatment.html", "علاج اللثة"),
        ("gum-treatment.html", "night-guard-bruxism-6-october.html", "نايت جارد للجز على الأسنان"),
    ),
    "Treatments": (
        ("dental-implants.html", "full-mouth-dental-implants.html", "Full-Mouth Implants"),
        ("dental-crowns.html", "dental-bridges.html", "Dental Bridges"),
        ("dental-bridges.html", "orthodontics.html", "Braces &amp; Orthodontics"),
        ("orthodontics.html", "gum-treatment.html", "Gum Treatment"),
        ("gum-treatment.html", "night-guard-bruxism-6-october.html", "Night Guards"),
    ),
}
changed = 0
for p in root.rglob("*.html"):
    s = old = p.read_text(encoding="utf-8")
    for title, adds in LISTS.items():
        m = re.search(rf'(<h2 class="fh">{title}</h2><ul>)(.*?)(</ul>)', s, re.S)
        if not m: continue
        ul = m.group(2)
        for after, page, words in adds:
            if f'href="{page}"' in ul: continue
            if not (p.parent / page).exists(): raise SystemExit(f"footer: {p.parent / page} is missing")
            ul, n = re.subn(rf'(<li><a href="{re.escape(after)}">[^<]*</a></li>)', lambda k: k.group(1) + f'<li><a href="{page}">{words}</a></li>', ul, count=1)
            if n != 1: raise SystemExit(f"footer: {p.relative_to(root)} has no {after} link to follow")
        s = s[:m.start(2)] + ul + s[m.end(2):]
    if s != old: p.write_text(s, encoding="utf-8"); changed += 1
if changed and changed < 150: raise SystemExit(f"footer: only {changed} pages changed")
print(f"footer treatments: {changed} pages")

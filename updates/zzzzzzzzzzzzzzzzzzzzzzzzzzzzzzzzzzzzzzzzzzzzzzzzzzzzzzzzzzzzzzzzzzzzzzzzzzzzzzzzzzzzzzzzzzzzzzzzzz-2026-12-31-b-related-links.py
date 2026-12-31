"""31 Dec 2026: extractions, dentures, clear aligners, Hollywood smile, cosmetic dentistry and the Sheikh Zayed root canal
page had few pages linking to them. Adds each to the "Read next" list of the pages where a patient would want it.
Idempotent: a page that already links to the target in its text is left alone."""
import sys, re, pathlib

root = pathlib.Path(sys.argv[1])
PLAN = {
    "extractions-wisdom-teeth.html": ("خلع الأسنان وضروس العقل في 6 أكتوبر", "Tooth extraction and wisdom teeth in 6th of October",
        "dental-implants dental-bridges dentures implant-vs-bridge-vs-denture toothache-at-night broken-tooth gum-treatment orthodontics "
        "kids-dentistry tooth-nerve-inflammation dr-mahmoud-atef bone-grafting-for-implants root-canal-treatment is-it-a-dental-emergency root-canal-cost"),
    "dentures.html": ("طقم الأسنان الكامل والجزئي في 6 أكتوبر", "Full and partial dentures in 6th of October",
        "extractions-wisdom-teeth full-mouth-rehabilitation bone-grafting-for-implants implant-dentist-6th-of-october general-dentistry how-long-do-implants-last"),
    "clear-aligners.html": ("التقويم الشفاف في 6 أكتوبر", "Clear aligners in 6th of October",
        "veneers hollywood-smile teeth-whitening gum-treatment english-speaking-dentist-6th-of-october"),
    "hollywood-smile.html": ("ابتسامة هوليود في 6 أكتوبر", "Hollywood smile in 6th of October",
        "teeth-whitening dental-crowns cosmetic-fillings orthodontics whitening-before-wedding whitening-or-veneers"),
    "cosmetic-dentistry.html": ("تجميل الأسنان في 6 أكتوبر", "Cosmetic dentistry in 6th of October",
        "dr-ahmed-nasser dr-shada-gamal veneers-vs-crowns veneers-cost whitening-or-veneers orthodontics"),
    "root-canal-sheikh-zayed.html": ("حشو العصب لسكان الشيخ زايد", "Root canal treatment for Sheikh Zayed patients",
        "root-canal-retreatment does-root-canal-hurt"),
}
HEAD = re.compile(r'<h2[^>]*>(?:اقرأ أيضًا|Read next|Related)[^<]*</h2>\s*(?:<p[^>]*>.*?</p>)?\s*<ul[^>]*>')
added = 0
for target, (ar, en, sources) in PLAN.items():
    for folder, words in (("", ar), ("en", en)):
        if not (root / folder / target).exists(): raise SystemExit(f"related links: {folder}/{target} is missing")
        for name in sources.split():
            p = root / folder / f"{name}.html"
            if not p.exists(): continue
            s = p.read_text(encoding="utf-8")
            body = s.split("<footer", 1)[0]
            if f'href="{target}"' in body: continue
            m = HEAD.search(body)
            if not m: raise SystemExit(f"related links: {folder}/{name}.html has no reading list")
            end = s.index("</ul>", m.end())
            p.write_text(s[:end] + f'<li><a href="{target}">{words}</a></li>' + s[end:], encoding="utf-8"); added += 1
print(f"related links: {added} added")

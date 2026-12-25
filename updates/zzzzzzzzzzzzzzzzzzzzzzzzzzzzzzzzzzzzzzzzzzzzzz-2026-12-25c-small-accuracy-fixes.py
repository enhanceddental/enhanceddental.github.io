"""DRAFT, waiting for the owner's go-ahead. Three small corrections, both languages:
1. Dr. Mahmoud Atef is a maxillofacial surgeon with a master's in implantology on his own page, but "implant dentist" beside his name
   elsewhere. His title now matches everywhere, wisdom teeth and extractions included. The "implant dentist" page keeps its name and
   title, and so does the menu link to it, because patients search for those words.
2. The English bridges page gives the check-up fee, as the Arabic page already does.
3. Four English titles over 60 characters are shortened so Google doesn't cut them.
Idempotent; stops the build if an anchor is missing or an old title is left beside his name."""
import sys, re, pathlib

root = pathlib.Path(sys.argv[1])


def must(ok, msg):
    if not ok: raise SystemExit("small-accuracy: " + msg)


ROLE = [
    (r"(Dr\. Mahmoud Atef(?:</a>)?), implant dentist", r"\1, maxillofacial surgeon"),
    (r"Dr\. Atef is an implant dentist with", "Dr. Atef is a maxillofacial surgeon with"),
    (r"Our implant dentist, Dr\. Mahmoud Atef\.", "Dr. Mahmoud Atef, our maxillofacial surgeon."),
    (r"a dentist for implants and wisdom teeth", "a maxillofacial surgeon for implants and wisdom teeth"),
    (r"(د\. محمود عاطف(?:</a>)?)، طبيب زراعة الأسنان", r"\1، جراح وجه وفكين"),
    (r"طبيب زراعة الأسنان د\. محمود عاطف\.", "د. محمود عاطف، جراح الوجه والفكين."),
    # doctor lists and structured data: only the entry that carries his name
    (r"(<h3>(?:<a [^>]*>)?(?:Dr\. Mahmoud Atef|د\. محمود عاطف)(?:(?!</h3>).)*</h3>(?:<div>)?<p>)Implant dentist", r"\1Maxillofacial surgeon"),
    (r"(<h3>(?:<a [^>]*>)?(?:Dr\. Mahmoud Atef|د\. محمود عاطف)(?:(?!</h3>).)*</h3>(?:<div>)?<p>)طبيب زراعة الأسنان", r"\1جراح وجه وفكين"),
    (r'("alternateName": "(?:Dr\. Mahmoud Atef|د\. محمود عاطف)", "jobTitle": )"Implant dentist"', r'\1"Maxillofacial surgeon"'),
    (r'("alternateName": "(?:Dr\. Mahmoud Atef|د\. محمود عاطف)", "jobTitle": )"طبيب زراعة الأسنان"', r'\1"جراح وجه وفكين"'),
]
LEFT = re.compile(r"Mahmoud Atef(?:</a>)?, implant dentist|محمود عاطف(?:</a>)?، طبيب زراعة|\"jobTitle\": \"(?:Implant dentist|طبيب زراعة الأسنان)\"|<p>(?:Implant dentist|طبيب زراعة الأسنان)\b")
pages = 0
for p in [*sorted(root.rglob("*.html")), root / "llms.txt"]:
    s = old = p.read_text(encoding="utf-8")
    for pat, new in ROLE: s = re.sub(pat, new, s, flags=re.S)
    left = LEFT.search(s)
    must(not left, f"{p.name}: old title left: {left and left[0]}")
    if s != old: p.write_text(s, encoding="utf-8"); pages += 1

p = root / "en/dental-bridges.html"; s = p.read_text(encoding="utf-8")
fee = ' The <a href="dental-prices.html" style="color:var(--gold)">check-up with X-ray</a> is EGP 500.'
if fee not in s:
    s, n = re.subn(r"(bridges are planned by our prosthodontist after an examination and X-ray, and the price is given after the examination\.)(?=</p>)", lambda m: m[0] + fee, s, count=1)
    must(n == 1, "English bridges page: opening paragraph changed")
    p.write_text(s, encoding="utf-8")

TITLES = {
    "do-dental-implants-hurt": ("Do Dental Implants Hurt? What You Feel Before, During and After", "Do Dental Implants Hurt? Before, During and After"),
    "tooth-nerve-inflammation": ("Tooth Nerve Inflammation: Symptoms and When You Need a Root Canal", "Tooth Nerve Inflammation: Symptoms and Treatment"),
    "toothache-at-night": ("Toothache at Night: What to Do Right Now | Enhanced Dental Clinic", "Toothache at Night: What to Do Right Now | Enhanced Dental"),
    "veneers-vs-lumineers": ("Veneers vs Lumineers: What&#x27;s the Difference and Which Suits You", "Veneers vs Lumineers: Differences and Which Suits You"),
}
for page, (now, new) in TITLES.items():
    p = root / f"en/{page}.html"; s = p.read_text(encoding="utf-8")
    must(len(new) <= 60, f"{page}: title still over 60 characters")
    if f"<title>{new}</title>" in s: continue
    must(f"<title>{now}</title>" in s, f"{page}: title changed")
    s, n = re.subn(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{new}">', s.replace(f"<title>{now}</title>", f"<title>{new}</title>"), count=1)
    must(n == 1, f"{page}: share title not found")
    p.write_text(s, encoding="utf-8")
print(f"small-accuracy: Dr. Mahmoud's title on {pages} pages, bridges check-up fee, {len(TITLES)} titles")

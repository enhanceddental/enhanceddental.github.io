"""24 Dec 2026: accurate wording about who treats you, and clearer links for AI search.
1. "Specialist" is kept for dentists who hold that title. Blanket lines ("every treatment by a specialist") now say
   that each treatment has its own dentist.
2. llms.txt lists every Arabic page and the clinic's directory profiles; sameAs gains the correct ones.
3. localplanet-verify.txt proves to Local Egypt that the clinic owns this website.
Idempotent; stops the build if a blanket line survives."""
import sys, re, html, pathlib

root = pathlib.Path(sys.argv[1])
WORDS = [
    # Arabic
    ("كل علاج بيعمله أخصائي:", "كل علاج له الدكتور بتاعه:"),
    ("فريق من الأخصائيين: د.", "كل علاج له الدكتور بتاعه: د."),
    ("فريق من الأخصائيين، علشان كل جزء من علاجك يكون مع المتخصص فيه.", "كل علاج له الدكتور بتاعه، علشان كل جزء من علاجك يكون في الإيد المناسبة."),
    ("أخصائيين في كل تخصص تحت سقف واحد", "دكتور لكل علاج تحت سقف واحد"),
    ("طب أسنان عام، وأخصائيون في علاج الجذور، والجراحة والزراعة، والتركيبات والتجميل، وأسنان الأطفال والتقويم.", "طب أسنان عام، وطبيب لكل علاج: الجذور، والزراعة والخلع، والتركيبات والتجميل، وأسنان الأطفال، والتقويم."),
    ("أخصائيون تحت سقف واحد: علاج الجذور، والجراحة والزراعة،", "طبيب لكل علاج تحت سقف واحد: علاج الجذور، والزراعة والخلع،"),
    ("طب أسنان عام، وأخصائيون في علاج الجذور، والجراحة والزراعة، وأسنان الأطفال، والتركيبات والتقويم.", "طب أسنان عام، وطبيب لكل علاج: الجذور، والزراعة والخلع، وأسنان الأطفال، والتركيبات، والتقويم."),
    ("لأسنان الأطفال وأخصائيين للعصب والزراعة والتقويم والتجميل", "لأسنان الأطفال، ودكتور لكل من العصب والزراعة والتقويم والتجميل"),
    ("أخصائيون في كل تخصص", "طبيب لكل علاج"),
    ("مع أخصائي في كل تخصص", "مع طبيب لكل علاج"),
    ("أخصائي لكل علاج", "طبيب لكل علاج"),
    ("العنوان والمواعيد والأخصائيين", "العنوان والمواعيد والأطباء"),
    ("مين الأخصائي اللي هيعالجك", "مين الدكتور اللي هيعالجك"),
    ("والزراعة والجراحة د. محمود عاطف", "والزراعة والخلع د. محمود عاطف"),
    ("دكتور أسنان متخصص لكل حالة", "الدكتور المناسب لكل حالة"),
    # English
    ("implants and surgery by Dr. Mahmoud Atef", "implants and extractions by Dr. Mahmoud Atef"),
    ("Specialist-led dental clinic", "Private dental clinic"),
    ("each treatment is done by a specialist:", "each treatment has its own dentist:"),
    ("A team of specialists: Dr.", "A different dentist for each treatment: Dr."),
    ("A team of specialists, so every part of your treatment is in the right hands.", "Each treatment has its own dentist, so every part of your care is in the right hands."),
    ("Specialists for every part of your treatment under one roof", "A dentist for every part of your treatment under one roof"),
    ("General dentistry plus specialists in endodontics, oral surgery &amp; implants,", "General dentistry, plus a dentist for each field: endodontics, implants &amp; extractions,"),
    ("Specialists under one roof: endodontics, oral surgery &amp; implants,", "A dentist for each field under one roof: endodontics, implants &amp; extractions,"),
    ("specialists in root canal, oral surgery and implants,", "root canals, implants, extractions,"),
    ("and specialists for root canals, implants, orthodontics and cosmetic work", "and a dentist for each of root canals, implants, orthodontics and cosmetic work"),
    ("each with a specialist", "each with its own dentist"),
    ("specialist for every treatment", "dentist for every treatment"),
    ("location, hours, specialists", "location, hours, dentists"),
    ("ask which specialist will treat you", "ask which dentist will treat you"),
    ("Specialist dentists for every case", "The right dentist for every case"),
]
YP = "https://yellowpages.com.eg/en/profile/enhanced-dental-clinic/711093"
WC = "https://www.whatclinic.com/dentists/egypt/gizeh/enhanced-dental-clinic"
LE = "https://localegypt.net/business/enhanced-dental-clinic-6th-of-october-city"

pages = sorted(root.glob("*.html")) + sorted((root / "en").glob("*.html"))
changed = 0
for p in pages + [root / "llms.txt"]:
    s = t = p.read_text(encoding="utf-8")
    for a, b in WORDS:
        t = t.replace(a, b)
    if p.suffix == ".html":
        t = t.replace(f'"{YP}"]', f'"{YP}", "{WC}", "{LE}"]')
    if t != s:
        p.write_text(t, encoding="utf-8"); changed += 1

BLANKET = r"فريق من الأخصائيين|أخصائي لكل علاج|كل علاج بيعمله أخصائي|أخصائيون (في كل|تحت سقف)|[Tt]eam of specialists|done by a specialist|specialist for every treatment"
left = [p.name for p in pages if re.search(BLANKET, p.read_text(encoding="utf-8"))]
if left:
    sys.exit(f"blanket specialist wording left in {left}")

# llms.txt: every Arabic page in the sitemap that is not listed yet, plus directory profiles
f = root / "llms.txt"
t = f.read_text(encoding="utf-8")
HEAD = "### كل الصفحات بالعربي"
if HEAD not in t:
    site = "https://enhanceddentalclinic.com/"
    lines = []
    for u in re.findall(r"<loc>(.*?)</loc>", (root / "sitemap.xml").read_text(encoding="utf-8")):
        name = u[len(site):]
        if name.startswith("en/") or name == "privacy.html" or not name.endswith(".html") or u in t:
            continue
        title = html.unescape(re.search(r"<title>(.*?)</title>", (root / name).read_text(encoding="utf-8"), re.S)[1]).strip()
        lines.append(f"- {re.split(r' [|–] (?=إنهانسد|عيادة إنهانسد)', title)[0]}: {u}")
    t = t.replace("\n## Dentists\n", f"\n{HEAD}\n" + "\n".join(lines) + "\n\n## Dentists\n", 1)
    changed += 1
if WC not in t:
    t = t.replace(f"- Yellow Pages Egypt: {YP}", f"- Yellow Pages Egypt: {YP}\n- WhatClinic: {WC}\n- Local Egypt: {LE}", 1)
    changed += 1
if HEAD not in t or WC not in t:
    sys.exit("llms.txt anchor missing")
f.write_text(t, encoding="utf-8")

v = root / "localplanet-verify.txt"
if not v.exists():
    v.write_text("lpv-9283cc91b6fd4af4636b\n", encoding="utf-8"); changed += 1
print("accurate titles + AI links:", changed, "changes")

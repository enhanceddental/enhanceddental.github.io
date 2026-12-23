"""23 Dec 2026: the endodontist and implant dentist pages rank best for local searches but only about 12 pages linked
to them. Link both from the footer, point the 6th of October page at the two treatment pages with local anchors, and
quote real Google reviews about implants and root canals on the treatment pages. AR + EN. Idempotent."""
import sys, re, pathlib

root = pathlib.Path(sys.argv[1])
ENDO, IMP = "endodontist-6th-of-october.html", "implant-dentist-6th-of-october.html"
changed = set()


def save(p, old, new):
    if new != old: p.write_text(new, encoding="utf-8"); changed.add(str(p.relative_to(root)))


def once(s, old, new, name):
    if new in s: return s
    if s.count(old) != 1: raise SystemExit(f"{name}: expected 1 match, got {s.count(old)}: {old[:70]!r}")
    return s.replace(old, new)


# 1. Footer links to both specialist pages
FOOT = [("", "زراعة الأسنان", "حشو العصب", "دكتور زراعة الأسنان", "أخصائي علاج الجذور"),
        ("en/", "Dental Implants", "Root Canal Treatment", "Our implant dentist", "Our endodontist")]
linked = 0
for folder, imp, rc, imp_doc, endo_doc in FOOT:
    old = f'<li><a href="dental-implants.html">{imp}</a></li><li><a href="root-canal-treatment.html">{rc}</a></li>'
    new = (f'<li><a href="dental-implants.html">{imp}</a></li><li><a href="{IMP}">{imp_doc}</a></li>'
           f'<li><a href="root-canal-treatment.html">{rc}</a></li><li><a href="{ENDO}">{endo_doc}</a></li>')
    for p in sorted((root / folder).glob("*.html")):
        s = p.read_text(encoding="utf-8")
        i = s.rfind('<footer class="site-footer"')
        if i < 0: continue
        save(p, s, s[:i] + s[i:].replace(old, new))
        linked += new in p.read_text(encoding="utf-8")
if linked < 100: raise SystemExit(f"footer links: only {linked} pages matched")

# 2. Local anchors on the 6th of October page
for path, pairs in {
    "dentist-6th-of-october.html": [
        ('<li><a href="dental-implants.html">زراعة الأسنان</a> –', '<li><a href="dental-implants.html">زراعة الأسنان في 6 أكتوبر</a> –'),
        ('<li><a href="root-canal-treatment.html">حشو العصب</a> –', '<li><a href="root-canal-treatment.html">حشو العصب في 6 أكتوبر</a> –')],
    "en/dentist-6th-of-october.html": [
        ('<li><a href="dental-implants.html">Dental Implants</a> –', '<li><a href="dental-implants.html">Dental implants in 6th of October</a> –'),
        ('<li><a href="root-canal-treatment.html">Root Canal Treatment</a> –', '<li><a href="root-canal-treatment.html">Root canal treatment in 6th of October</a> –')],
}.items():
    p = root / path; s = o = p.read_text(encoding="utf-8")
    for a, b in pairs: s = once(s, a, b, path)
    save(p, o, s)

# 3. Real Google reviews, word for word ("…" marks a cut), on the matching treatment pages
QUOTE = ('<blockquote style="margin:0 0 22px;padding:0;padding-inline-start:18px;border-inline-start:2px solid var(--gold)"><p>“{}”</p>'
         '<p class="muted" style="margin:6px 0 0;font-size:.85rem">{}</p></blockquote>')
AR_IMP = QUOTE.format("من احسن عيادات الأسنان الي رحتها المكان نضيف جدا ماشاءالله والدكتور شاطر اوي عملت عنده زراعة اسنان بالكامل ومحستش بي اي حاجه وكان فيه متابعه يوميا مع الدكتور", "تقييم على جوجل · أكتوبر 2025")
AR_RC = QUOTE.format("العيادة ما شاء الله مريحة ونضيفة، والدكاترة بيستقبلوا كل الأسئلة برحابة صدر وبيجاوبوا عليها بكل صبر، وبيشرحوا كل خطوة قبل ما يبلشوا. … عملت حشو عصب وقلع وزراعة، والحمد لله كل شي صار بسهولة وبدون ألم", "تقييم على جوجل · أغسطس 2025")
EN_IMP = QUOTE.format("He was honest that the tooth might not be savable, and when it turned out it wasn't he explained the implant process properly instead of pushing me. … Extraction and implant in one 40-minute session the next day. No pain at all.", "Google review · December 2026")
AR_NOTE = '<p>التجربة بتختلف من حالة للتانية. <a href="patient-reviews.html" style="color:var(--gold)">آراء مرضى تانيين</a></p>'
EN_NOTE = '<p>Every case is different. <a href="patient-reviews.html" style="color:var(--gold)">More patient reviews</a></p>'
for path, before, head, body in [
    ("dental-implants.html", "<h2>أسئلة شائعة</h2>", "<h2>مريض زرع أسنانه عندنا كتب إيه؟</h2>", AR_IMP + AR_NOTE),
    ("root-canal-treatment.html", "<h2>أسئلة شائعة</h2>", "<h2>مريض عمل حشو عصب عندنا كتب إيه؟</h2>", AR_RC + AR_NOTE),
    ("en/dental-implants.html", "<h2>Questions patients ask</h2>", "<h2>What an implant patient wrote</h2>", EN_IMP + EN_NOTE),
    ("en/implant-dentist-6th-of-october.html", "<h2>Common questions</h2>", "<h2>What an implant patient wrote</h2>", EN_IMP + EN_NOTE)]:
    p = root / path; s = p.read_text(encoding="utf-8")
    if head not in s: save(p, s, once(s, before, head + body + before, path))
p = root / "en/patient-reviews.html"; s = p.read_text(encoding="utf-8")
if EN_IMP not in s:
    h = "<h2>Reviews from Google</h2>"
    save(p, s, once(s, h, h + EN_IMP, "en/patient-reviews.html"))

# 4. Visible and structured "last updated" dates on pages whose content changed
for path, a, b in [("root-canal-treatment.html", "2 ديسمبر 2026", "23 ديسمبر 2026"),
                   ("en/patient-reviews.html", "5 December 2026", "23 December 2026")]:
    p = root / path; s = p.read_text(encoding="utf-8")
    n = re.sub(r'"dateModified": "2026-12-0\d"', '"dateModified": "2026-12-23"', s)
    n = re.sub(r'<time datetime="2026-12-0\d">([^<]*?)' + a, lambda m: f'<time datetime="2026-12-23">{m.group(1)}{b}', n)
    save(p, s, n)

print(f"specialist links: footer on {linked} pages, {len(changed)} files changed")

"""24 Dec 2026, local search in 6 October: root canal and implants. Existing pages only; every clinic fact
used here is already published on this website.
1. Endodontist pages (AR + EN): title names Sheikh Zayed; new section on whether a tooth can be saved, with costs.
2. Real, already published Google reviews also shown on the Arabic endodontist and implant dentist pages.
3. Root canal retreatment pages: title names Sheikh Zayed. Root canal pages: one question for Sheikh Zayed patients.
4. Treatment pages that name the clinic only by reference in their structured data carry its name, address and phone.
5. Booking form: the four treatments that were missing. llms.txt: full price of one implant tooth, crown included.
6. Small gold labels on ivory use a darker gold, so they pass the WCAG AA contrast minimum.
Idempotent; stops the build on a missing anchor."""
import sys, re, json, pathlib

root = pathlib.Path(sys.argv[1])
SITE = "https://enhanceddentalclinic.com/"
CLINIC = SITE + "#clinic"
GOLD = ' style="color:var(--gold)"'
changed = set()


def must(ok, msg):
    if not ok: raise SystemExit("october-local: " + msg)


def once(s, old, new, what):
    if new in s: return s
    must(s.count(old) == 1, f"{what}: expected 1 match, got {s.count(old)}: {old[:60]!r}")
    return s.replace(old, new)


def edit(rel, *steps):
    p = root / rel
    must(p.exists(), f"{rel} is missing")
    old = new = p.read_text(encoding="utf-8")
    for step in steps: new = step(new)
    if new != old:
        p.write_text(new, encoding="utf-8")
        changed.add(rel)


def title(old, new):
    def fn(s):
        if f"<title>{new}</title>" in s: return s
        must(s.count(f"<title>{old}</title>") == 1, f"title not found: {old}")
        return s.replace(f"<title>{old}</title>", f"<title>{new}</title>").replace(f'og:title" content="{old}"', f'og:title" content="{new}"')
    return fn


def before(anchor, block):
    return lambda s: s if block in s else once(s, anchor, block + anchor, "anchor")


def updated(ar):
    label = "آخر تحديث: 24 ديسمبر 2026" if ar else "Last updated: 24 December 2026"

    def fn(s):
        s, n = re.subn(r'<time datetime="2026-12-\d\d">[^<]*</time>', f'<time datetime="2026-12-24">{label}</time>', s)
        must(n == 1, "update date not found")
        s, n = re.subn(r'"dateModified": "2026-12-\d\d"', '"dateModified": "2026-12-24"', s)
        must(n == 1, "dateModified not found")
        return s
    return fn


def question(q, a, a_html=None):
    """Adds one question at the end of the visible list and of the matching FAQPage data."""
    def fn(s):
        if f"<summary>{q}</summary>" in s: return s
        must(s.count("</details></div>") == 1, "question list not found")
        s = s.replace("</details></div>", f"</details><details><summary>{q}</summary><p>{a_html or a}</p></details></div>")
        blocks = [m for m in re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S) if '"FAQPage"' in m[2]]
        must(len(blocks) == 1, "FAQPage data not found")
        m = blocks[0]
        data = json.loads(m[2])
        data["mainEntity"].append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
        return s[:m.start(2)] + json.dumps(data, ensure_ascii=False) + s[m.end(2):]
    return fn


def review(heading, text, when):
    return (f'<h2>{heading}</h2><blockquote style="margin:0 0 22px;padding:0;padding-inline-start:18px;border-inline-start:2px solid var(--gold)">'
            f'<p>“{text}”</p><p class="muted" style="margin:6px 0 0;font-size:.85rem">تقييم على جوجل · {when}</p></blockquote>'
            f'<p>التجربة بتختلف من حالة للتانية. <a href="patient-reviews.html"{GOLD}>آراء مرضى تانيين</a></p>')


SAVE_AR = (
    '<h2>السن ينفع يتنقذ ولا لازم يتخلع؟</h2><p>ده أول سؤال بنجاوب عليه بعد الكشف والأشعة، قبل أي علاج. القرار بيعتمد على:</p>'
    '<ul><li>قد إيه فاضل من السن السليم فوق اللثة يشيل حشو أو طربوش.</li><li>هل الجذر مشروخ. لو الشرخ واصل للجذر، الخلع غالبًا بيكون الأحسن.</li>'
    '<li>العظم واللثة حوالين السن.</li><li>لو السن متحشي عصب قبل كده: هل ينفع القنوات تتنضف وتتقفل من جديد.</li></ul>'
    '<p>حشو العصب مع التاج بيبدأ من 6,400 جنيه، والزرعة مع التاج بعد الخلع من 12,500 جنيه غير الخلع. لو السن مينفعش يتنقذ بنقولك ده بصراحة، وبتاخد تكلفة الاختيارين مكتوبة. '
    f'<a href="root-canal-vs-extraction.html"{GOLD}>حشو عصب ولا خلع؟ المقارنة كاملة</a></p>\n')
SAVE_EN = (
    '<h2>Can the tooth be saved?</h2><p>This is the first question we answer after the examination and X-ray, before any treatment. It depends on:</p>'
    '<ul><li>How much healthy tooth remains above the gum to hold a filling or crown.</li><li>Whether the root is cracked. When a crack reaches the root, extraction is usually the better choice.</li>'
    '<li>The bone and gum support around the tooth.</li><li>For a tooth that was root-treated before: whether the canals can be cleaned and sealed again.</li></ul>'
    '<p>A root canal with a crown starts from EGP 6,400; an implant with a crown after extraction starts from EGP 12,500, extraction not included. If the tooth can\'t be saved we tell you plainly, and you get the cost of both options in writing. '
    f'<a href="root-canal-vs-extraction.html"{GOLD}>Root canal or extraction: the full comparison</a></p>\n')

edit("endodontist-6th-of-october.html",
     title("أخصائي علاج عصب وجذور في 6 أكتوبر | د. مؤمن جبر – إنهانسد", "أخصائي علاج عصب وجذور في 6 أكتوبر قرب الشيخ زايد | د. مؤمن جبر"),
     before("<h2>د. مؤمن جبر</h2>", SAVE_AR),
     before("<h2>أسئلة شائعة</h2>", review("مريض عمل حشو عصب عندنا كتب إيه؟",
            "العيادة ما شاء الله مريحة ونضيفة، والدكاترة بيستقبلوا كل الأسئلة برحابة صدر وبيجاوبوا عليها بكل صبر، وبيشرحوا كل خطوة قبل ما يبلشوا. … عملت حشو عصب وقلع وزراعة، والحمد لله كل شي صار بسهولة وبدون ألم", "أغسطس 2025")),
     updated(True))
edit("en/endodontist-6th-of-october.html",
     title("Endodontist in 6th of October | Dr. Momen Gabr – Enhanced", "Endodontist in 6th of October, near Sheikh Zayed | Dr. Gabr"),
     before("<h2>Dr. Momen Gabr</h2>", SAVE_EN), updated(False))
edit("implant-dentist-6th-of-october.html",
     before("<h2>أسئلة شائعة</h2>", review("مريض زرع أسنانه عندنا كتب إيه؟",
            "من احسن عيادات الأسنان الي رحتها المكان نضيف جدا ماشاءالله والدكتور شاطر اوي عملت عنده زراعة اسنان بالكامل ومحستش بي اي حاجه وكان فيه متابعه يوميا مع الدكتور", "أكتوبر 2025")),
     updated(True))

edit("root-canal-retreatment.html", title("إعادة حشو العصب في 6 أكتوبر | عيادة إنهانسد", "إعادة حشو العصب في 6 أكتوبر قرب الشيخ زايد | إنهانسد"), updated(True))
edit("en/root-canal-retreatment.html", title("Root Canal Retreatment in 6th of October | Enhanced", "Root Canal Retreatment, 6th of October &amp; near Sheikh Zayed"), updated(False))

AR_A = ("أيوه. إنهانسد في ويست جيت بيزنس هب بالحي الأول في 6 أكتوبر، على مسافة قصيرة بالعربية من الشيخ زايد. حشو العصب بيعمله د. مؤمن جبر، أخصائي علاج الجذور، "
        "ومن 3,000 جنيه حسب السن وعدد القنوات. لو عندك أشعة هاتها معاك، والسعر بتاخده مكتوب قبل ما تبدأ.")
EN_A = ("Yes. Enhanced is at Westgate Business Hub in the 1st District of 6th of October, a short drive from Sheikh Zayed. Root canals are done by Dr. Momen Gabr, endodontist, "
        "from EGP 3,000 depending on the tooth and number of canals. Bring any X-ray you have; you get the price in writing before you start.")
edit("root-canal-treatment.html", question("ساكن في الشيخ زايد وعايز أعمل حشو عصب، ينفع؟", AR_A), updated(True))
edit("en/root-canal-treatment.html", question("I live in Sheikh Zayed. Can I have a root canal at Enhanced?", EN_A), updated(False))

NODE = {"@context": "https://schema.org", "@type": ["Dentist", "MedicalClinic"], "@id": CLINIC, "name": "Enhanced Dental Clinic",
        "url": SITE, "telephone": "+201033522085",
        "address": {"@type": "PostalAddress", "streetAddress": "1st District, Westgate Business Hub, 2nd Floor, Clinic 317",
                    "addressLocality": "6th of October City", "addressRegion": "Giza", "postalCode": "3233456", "addressCountry": "EG"}}


def clinic_node(s):
    blocks = [json.loads(b) for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)]
    if not any(b.get("@type") == "Service" for b in blocks): return s
    if any(b.get("@id") == CLINIC and b.get("name") for b in blocks): return s
    return s.replace("</head>", f'<script type="application/ld+json">{json.dumps(NODE, ensure_ascii=False)}</script>\n</head>', 1)


def booking(ar):
    extra = [("dental-bridges", "كوبري الأسنان", "Dental Bridges"), ("dentures", "طقم الأسنان", "Dentures"),
             ("gum-treatment", "علاج اللثة", "Gum Treatment"), ("general-dentistry", "طب الأسنان العام", "General Dentistry")]

    def fn(s):
        m = re.search(r'(<select id="treatment" name="treatment">)(.*?)(</select>)', s, re.S)
        must(m, "booking form has no treatment list")
        add = "".join(f'<option value="{v}">{a if ar else e}</option>' for v, a, e in extra if f'value="{v}"' not in m[2])
        return s[:m.end(2)] + add + s[m.end(2):]
    return fn


for p in sorted(root.glob("*.html")) + sorted(root.glob("en/*.html")):
    edit(p.relative_to(root).as_posix(), clinic_node)
edit("book.html", booking(True))
edit("en/book.html", booking(False))

IMPLANT = "- Dental implant (implant only): 6,000 Egyptian (DUAL), 11,000 Korean (Neobiotech IS-III), 13,000 Swiss (ROOTT by TRATE AG), 25,000 Swiss (Straumann)\n"
edit("llms.txt", lambda s: once(s, IMPLANT, IMPLANT +
     "- One missing tooth, complete (implant + German zirconia crown): 12,500 Egyptian, 17,500 Korean, 19,500 Swiss ROOTT, 31,500 Swiss Straumann; bone graft, if needed, is extra\n"
     "- Root canal + crown on a back tooth: from 6,400\n", "llms.txt price list"))

edit("assets/css/site.css",
     lambda s: once(s, ".on-ivory .eyebrow{color:var(--gold-deep)}", ".on-ivory .eyebrow{color:#7D6038}", "eyebrow colour"),
     lambda s: once(s, "letter-spacing:.24em;color:var(--gold-deep);text-transform:uppercase}", "letter-spacing:.24em;color:#7D6038;text-transform:uppercase}", "label colour"))
print(f"october-local: {len(changed)} files changed: {', '.join(sorted(changed))}")

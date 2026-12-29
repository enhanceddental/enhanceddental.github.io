"""29 Dec 2026: evidence for individual specialties, only from what is already verified.
Real Google reviews that name a treatment go on that treatment's page; before-and-after cases already captioned with a
dentist's name in the gallery go on that dentist's page. Idempotent; stops the build on a missing anchor."""
import sys, re, pathlib

root = pathlib.Path(sys.argv[1])
GOLD = 'style="color:var(--gold)"'
FAQ = r'<h2[^>]*>(?:Common questions|Questions patients ask|Questions people ask|Frequently asked questions|أسئلة شائعة|أسئلة يسألها المرضى|أسئلة المرضى)</h2>'
NEXT = r'<h2[^>]*>(?:Read next|اقرأ أيضًا)</h2>'
changed = 0


def must(ok, msg):
    if not ok: raise SystemExit("specialty proof: " + msg)


def insert(path, key, block):
    global changed
    p = root / path; s = p.read_text(encoding="utf-8")
    mark = f"<!--proof-{key}-->"
    if mark in s: return
    m = re.search(FAQ, s) or re.search(NEXT, s); must(m, f"{path}: no place to insert")
    p.write_text(s[:m.start()] + mark + block + s[m.start():], encoding="utf-8"); changed += 1


def quote(en, text, translated):
    head, src, note = (("What a patient wrote", "Google review · December 2026", "Every case is different.") if en else
                       ("من تقييمات المرضى", "تقييم على جوجل · ديسمبر 2026", "تختلف التجربة من حالة إلى أخرى."))
    if translated: src += " · translated from Arabic"
    more = f'<a href="patient-reviews.html" {GOLD}>{"More patient reviews" if en else "آراء مرضى آخرين"}</a>'
    return (f'<h2>{head}</h2><blockquote style="margin:0 0 12px;padding:0;padding-inline-start:18px;border-inline-start:2px solid var(--gold)">'
            f'<p>“{text}”</p><p class="muted" style="margin:6px 0 0;font-size:.85rem">{src}</p></blockquote>'
            f'<p class="muted" style="margin:0 0 28px">{note} {more}</p>')


WISDOM = ("I had my wisdom tooth extracted, and although the case wasn&#x27;t easy, the procedure was completed very quickly and smoothly. … He explained everything before each step, including what to expect, which made a huge difference and put me at ease.",
          "عملت خلع لضرس العقل، ورغم إن الحالة مكنتش سهلة، لكن العملية تمت في وقت قصير جدًا وبكل سهولة. … وكان بيشرحلي قبل كل خطوة هيعمل إيه وإيه الإحساس المتوقع، وده فرق معايا جدًا وخلاني أكون مرتاحة ومش متوترة.")
SCALING = ("I had a filling and tartar removal done, and the doctor was very skilled and explained every step beforehand. … the work turned out beautifully.",
           "عملت حشو وتنظيف جير، والدكتور كان شاطر جداً وبيشرح كل خطوة قبل ما يعملها. … والشغل طلع حلو جداً.")
VISITOR = ("They make sure to explain every step to the patient before beginning, which gives them confidence and peace of mind. … Today I had a dental implant placed … (From Kuwait)",
           "ويحرصان على شرح كل خطوة للمريض قبل البدء، مما يمنحه الثقة والطمأنينة. … واليوم قمت بزراعة مسمار الأسنان … (من الكويت)")
for page, (en_text, ar_text) in (("wisdom-tooth-removal", WISDOM), ("extractions-wisdom-teeth", WISDOM),
                                 ("scaling-and-polishing", SCALING), ("dental-implants-egypt-international-patients", VISITOR)):
    insert(f"en/{page}.html", "review", quote(True, en_text, True))
    insert(f"{page}.html", "review", quote(False, ar_text, False))


def figures(pre, nums):
    g = (root / f"{pre}gallery.html").read_text(encoding="utf-8"); out = []
    for n in nums:
        m = re.search(rf'<figure[^>]*>(?:(?!</figure>).)*?/case-{n}\.jpg(?:(?!</figure>).)*</figure>', g, re.S)
        must(m, f"{pre}gallery.html: case-{n} not found")
        out.append(re.sub(r'<figure[^>]*>', '<figure class="rv" style="margin:0">', m[0], count=1))
    return "".join(out)


def grid(pre, nums):
    return f'<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,300px));gap:16px;margin:8px 0 12px">{figures(pre, nums)}</div>'


for doctor, nums, en_name, ar_name in (("dr-ahmed-nasser", (8, 14, 9, 12), "Dr. Ahmed Nasser", "د. أحمد ناصر"),
                                       ("dr-shada-gamal", (20, 21), "Dr. Shada Gamal", "د. شذى جمال")):
    for pre, en in (("en/", True), ("", False)):
        head, note, link = ((f"Cases by {en_name}", "Shared with each patient&#x27;s permission. Every case is different, and results vary.", "See all cases") if en else
                            (f"حالات من علاج {ar_name}", "منشورة بموافقة المرضى. كل حالة مختلفة، وتختلف النتيجة من شخص إلى آخر.", "شاهد كل الحالات"))
        insert(f"{pre}{doctor}.html", "cases", f'<h2>{head}</h2>{grid(pre, nums)}<p class="muted" style="margin:0 0 28px">{note} <a href="gallery.html" {GOLD}>{link}</a></p>')

print(f"specialty proof: {changed} pages changed")

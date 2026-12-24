"""DRAFT, waiting for the owner's go-ahead. 24 Dec 2026: the in-clinic whitening gel is activated with a UV light, not a laser (confirmed by Dr. Ahmed).
Replaces every laser-whitening claim (AR/EN) with light-activated wording and adds one honest FAQ to the two
whitening pages. "Laser filling" explanations stay: they already say the curing light is not a laser.
Idempotent; stops the build if a laser-whitening claim survives."""
import sys, re, pathlib

root = pathlib.Path(sys.argv[1])
EN = [
    # two search descriptions, kept under 160 characters
    ("In-clinic laser teeth whitening from EGP 3,000, supervised", "In-clinic teeth whitening from EGP 3,000, supervised"),
    ("near Sheikh Zayed. Laser teeth whitening from EGP 3,000.", "near Sheikh Zayed. Teeth whitening from EGP 3,000."),
    ("How much is one laser teeth whitening session?", "How much is one in-clinic teeth whitening session?"),
    ("activated with a laser", "activated with a UV light"),
    ("A laser whitening session", "An in-clinic whitening session"),
    ("in-clinic laser teeth whitening", "in-clinic light-activated teeth whitening"),
    ("In-clinic laser teeth whitening", "In-clinic light-activated teeth whitening"),
    ("in-clinic laser whitening", "in-clinic light-activated whitening"),
    ("In-clinic laser whitening", "In-clinic light-activated whitening"),
    ("Laser teeth whitening", "Light-activated teeth whitening"),
    (">laser teeth whitening<", ">light-activated teeth whitening<"),
]
AR = [
    ("وتنشيطها بالليزر", "وتنشيطها بضوء UV"),
    ("بيتنشّط بالليزر", "بيتنشّط بضوء UV"),
    ("تبييض الأسنان بالليزر", "تبييض الأسنان بالضوء"),
    ("تبييض بالليزر", "تبييض بالضوء"),
    ("التبييض بالليزر", "التبييض بالضوء"),
    ("تبييض في العيادة بالليزر", "تبييض في العيادة بالضوء"),
]
FAQ = {
    "teeth-whitening.html": ("هل التبييض عندكم بالليزر؟",
        "لا. ناس كتير بتسميه «تبييض ليزر»، لكن إحنا بنستخدم ضوء UV لتنشيط مادة التبييض، مع حماية اللثة ومتابعة الدكتور."),
    "en/teeth-whitening.html": ("Is your whitening done with a laser?",
        "No. Many people call it “laser whitening”, but we use a UV light to activate the gel, with your gums protected and the dentist monitoring."),
}
for p in sorted(root.rglob("*.html")):
    rel = p.relative_to(root).as_posix()
    old = s = p.read_text(encoding="utf-8")
    for a, b in (EN if rel.startswith("en/") else AR):
        s = s.replace(a, b)
    if rel in FAQ:
        q, a = FAQ[rel]
        if q not in s:
            card = f"<details><summary>{q}</summary><p>{a}</p></details>"
            ld = f'{{"@type": "Question", "name": "{q}", "acceptedAnswer": {{"@type": "Answer", "text": "{a}"}}}}, '
            for anchor, new in (('<div class="faq"><details>', '<div class="faq">' + card + "<details>"),
                                ('"mainEntity": [{"@type": "Question"', '"mainEntity": [' + ld + '{"@type": "Question"')):
                if s.count(anchor) != 1:
                    raise SystemExit(f"whitening-light: {rel}: expected 1 match, got {s.count(anchor)}: {anchor}")
                s = s.replace(anchor, new)
    left = re.sub(r"«?تبييض ليزر»?|“laser whitening”|whitening done with a laser|التبييض عندكم بالليزر", "", s)
    if re.search(r"[Ll]aser (teeth )?whitening|with a laser\b|بيض[^<>.]{0,25}ليزر|تنشيطها بالليزر", left):
        raise SystemExit(f"whitening-light: laser-whitening claim left in {rel}")
    if s != old:
        p.write_text(s, encoding="utf-8")
print("whitening-light: done")

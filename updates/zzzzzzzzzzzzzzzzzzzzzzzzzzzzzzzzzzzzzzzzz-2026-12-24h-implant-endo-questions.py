"""24 Dec 2026: implant and root canal questions Google shows for 6 October searches that the pages did not answer yet.
Visible FAQ and FAQPage data, Arabic and English. Prices and people are already published on this website.
Idempotent; stops the build on a missing anchor."""
import sys, re, json, pathlib

root = pathlib.Path(sys.argv[1])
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


def link(href, text):
    item = f'<li><a href="{href}">{text}</a></li>'
    def fn(s):
        m = re.search(r'<h2>اقرأ (?:أيضًا|كمان)</h2>\s*<ul[^>]*>', s)
        must(m, f"no related list for {href}")
        if f'href="{href}"' in s[m.end():s.index("</ul>", m.end())]: return s
        return s[:m.end()] + item + s[m.end():]
    return fn


edit("root-canal-treatment.html",
     question("إيه عيوب حشو العصب؟",
     "السن بعد حشو العصب بيبقى أضعف، خصوصًا الضروس، وعشان كده غالبًا بيحتاج تاج يحميه. ممكن تحس بوجع بسيط كام يوم بعد الجلسة، وأحيانًا لون السن بيغمق مع الوقت. وفي نسبة من الحالات الالتهاب بيرجع والسن يحتاج إعادة حشو. ومع ده، لو السن ينفع يتنقذ، فغالبًا الحفاظ عليه أفضل من خلعه."),
     question("حشو العصب محتاج كام حقنة بنج؟",
     "غالبًا حقنة أو اتنين بنج موضعي حوالين السن، وبنتأكد إن المكان نمّل قبل ما نبدأ. لو لسه حاسس، قول للدكتور وهو يزوّد البنج."), updated(True))
edit("en/root-canal-treatment.html",
     question("What are the disadvantages of a root canal?",
     "A tooth is weaker after a root canal, especially a molar, so it often needs a crown. It can be sore for a few days, the tooth sometimes darkens over time, and in some cases infection returns and retreatment is needed. Even so, if the tooth can be saved, keeping it is usually better than extracting it."),
     question("How many injections do you need for a root canal?",
     "Usually one or two injections of local anaesthetic near the tooth. We check that the area is numb before starting, and the dentist can add more if you still feel anything."), updated(False))
edit("dental-implants.html",
     question("إيه الفرق بين زراعة الأسنان وتركيب الأسنان؟",
     "الزراعة بتعوّض جذر السنة المفقودة بزرعة جوه عظم الفك، وبعدها بيتركب عليها تاج. التركيب معناه تاج أو كوبري بيتثبت على أسنان موجودة، والكوبري بيحتاج برد السنان اللي جنب الفراغ. الزراعة بتاخد وقت أطول، لكنها مش بتعتمد على السنان المجاورة. الكشف والأشعة بيوضحوا الأنسب لحالتك."), updated(True))
edit("en/dental-implants.html",
     question("What is the difference between a dental implant and a fixed bridge?",
     "An implant replaces the root of the missing tooth inside the jawbone, and a crown is fitted on top. A bridge is fixed to the teeth on either side of the gap, which have to be trimmed first. An implant takes longer but does not rely on the neighbouring teeth. The examination and X-ray show which suits you."), updated(False))
edit("implant-dentist-6th-of-october.html",
     question("أسأل عن إيه قبل ما أحجز زراعة أسنان في 6 أكتوبر؟",
     "اسأل عن ماركة الزرعة وبلدها، ومين اللي هيزرع ومؤهله، وهل السعر شامل التاج والأشعة، وهل الخطة مكتوبة. عندنا في إنهانسد: أربعة أنظمة بأسعار معلنة من 6,000 لـ 25,000 جنيه للزرعة، والتاج 6,500 جنيه لوحده، والكشف 500 جنيه شامل الأشعة، والزراعة مع د. محمود عاطف، ماجستير زراعة الأسنان من جامعة MSA. وبتاخد الخطة والسعر مكتوبين."), updated(True))
edit("en/implant-dentist-6th-of-october.html",
     question("What should I ask before booking an implant in 6th of October?",
     "Ask which implant brand is used and where it is from, who places it and what their training is, whether the price includes the crown and X-ray, and whether you get a written plan. At Enhanced there are four systems from EGP 6,000 to 25,000 per implant, the crown is EGP 6,500 separately, and the consultation is EGP 500 including the X-ray. Dr. Mahmoud Atef, who has a master's in implantology from MSA University, places the implants, and the plan and price are given in writing."), updated(False))
print(f"implant-endo-questions: {len(changed)} files changed: {', '.join(sorted(changed))}")

"""24 Dec 2026, second round for 6 October: searches just below page one (kids' dentist, orthodontist, dental bridge).
One question each on three Arabic pages, and internal links to the bridge and kids' pages. Facts already on the website only.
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


edit("kids-dentistry.html", question("ساكن في الشيخ زايد وعايز دكتور أسنان أطفال، ينفع؟",
     "أيوه. عيادة إنهانسد في ويست جيت بيزنس هب بالحي الأول في 6 أكتوبر، على مسافة قصيرة بالعربية من الشيخ زايد. كشف وعلاج أسنان الأطفال مع د. فاطمة هشام، ومفتوحين من السبت للخميس من 2 لـ 10 مساءً."), updated(True))
edit("orthodontics.html", question("مين دكتور تقويم الأسنان في إنهانسد 6 أكتوبر؟",
     "د. رامي محمد ود. عاصم شرباش، أخصائيين تقويم الأسنان. بنبدأ بكشف وصور وأشعة، وبعدها خطة مكتوبة فيها المدة ومواعيد المتابعة والتكلفة."), updated(True))
edit("dental-bridges.html", question("تركيب كوبري الأسنان بيتعمل إزاي؟",
     "بعد الكشف والأشعة بنجهز السنان الحاملة ببنج موضعي وناخد المقاسات، وبتلبس كوبري مؤقت لحد ما النهائي يجهز. وبعدين نجرب المقاس والعضة واللون ونثبته."), updated(True))
for page in ("dental-implants.html", "root-canal-vs-extraction.html"):
    edit(page, link("dental-bridges.html", "كوبري الأسنان في 6 أكتوبر"))
for page in ("cosmetic-fillings.html", "emergency-dental-care.html"):
    edit(page, link("kids-dentistry.html", "دكتور أسنان أطفال في 6 أكتوبر"))
print(f"october-near-wins: {len(changed)} files changed: {', '.join(sorted(changed))}")

#!/usr/bin/env python3
"""Owner's go-ahead, 31 Dec 2026 (technical website work, no Google or Instagram posts):
whitening page title, opening line, comfort and sensitivity section and two answers;
one spelling of the office number (CL317) on every page; repeated language links in the sitemap. Idempotent."""
import html, json, pathlib, re, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
if not (root / "teeth-whitening.html").exists():
    sys.exit(0)
NAME = "whitening-technical"


def must(ok, msg):
    if not ok:
        raise SystemExit(f"{NAME}: {msg}")


def save(p, old, new):
    if new != old:
        p.write_text(new, encoding="utf-8")


PAGES = {
    "teeth-whitening.html": dict(
        title=None,
        lead="تبييض بالليزر في العيادة قريب من الشيخ زايد، من 3,000 جنيه. بنكشف على سنانك الأول ونقولك المتوقع بصراحة.",
        before="<h2>تبييض في العيادة ولا في البيت؟</h2>",
        h2="الراحة والعناية بالحساسية",
        care="فيه ناس بتحس بحساسية بعد التبييض، فبنعمل حسابها من الأول. قولنا قبل الجلسة لو فيه سنة بتوجعك من الساقع أو السخن. بنشوف السبب، وبنعالج التسوس أو الشرخ أو التهاب اللثة، وبنغطي اللثة أثناء الجلسة. ولو التبييض مش مناسب ليك دلوقتي هنقولك.",
        enamel=("تبييض الأسنان آمن على المينا؟",
                "التبييض الطبي تحت إشراف الطبيب إجراء آمن ومنتشر طالما الأسنان واللثة سليمة. وممكن تحصل حساسية أو تهيّج مؤقت في اللثة. في عيادة إنهانسد الدكتور بيكشف الأول وبيتابع الجلسة."),
        steps=("إيه اللي بيحصل في جلسة التبييض بالليزر؟",
               "الدكتور في عيادة إنهانسد بيكشف على السنان واللثة، ولو محتاج تنظيف جير بيتعمل الأول، وبيغطي اللثة، وبيحط المادة على مراحل ويشغّلها بالليزر، وبعدين بيقارن اللون قبل وبعد. غالبًا زيارة واحدة.")),
    "en/teeth-whitening.html": dict(
        title="Laser Teeth Whitening in 6th of October | Enhanced",
        lead="In-clinic laser whitening near Sheikh Zayed, from EGP 3,000. We examine your teeth first and tell you honestly what to expect.",
        before="<h2>In-clinic or at-home whitening?</h2>",
        h2="Comfort and sensitivity care",
        care="Some people feel sensitivity after whitening, so we plan for it. Tell us before the session if a tooth reacts to cold or hot. We look for the cause first, treat decay, cracks or gum inflammation, and cover your gums during the session. If whitening is not right for you now, we will say so.",
        enamel=("Is teeth whitening safe for enamel?",
                "Professional whitening under a dentist's supervision is a widely used, safe procedure when your teeth and gums are healthy. Temporary sensitivity or gum irritation can happen. At Enhanced Dental Clinic, the dentist examines you first and monitors the session."),
        steps=("What happens in a laser whitening session?",
               "At Enhanced Dental Clinic the dentist checks your teeth and gums, does scaling first if needed, covers the gums, applies the gel in cycles activated with a laser, and compares your shade before and after. It is usually one visit.")),
}

for path, c in PAGES.items():
    p = root / path
    old = s = p.read_text(encoding="utf-8")
    if c["title"]:
        current = re.search(r"<title>(.*?)</title>", s, re.S).group(1)
        for a, b in ((f"<title>{current}</title>", f"<title>{c['title']}</title>"),
                     (f'property="og:title" content="{current}"', f'property="og:title" content="{c["title"]}"'),
                     (f'"name": "{html.unescape(current)}", "inLanguage"', f'"name": "{c["title"]}", "inLanguage"')):
            s = s.replace(a, b)
    s, n = re.subn(r'<p class="lead">.*?</p>(?=<!--whitening-cta-->)', lambda m: f'<p class="lead">{c["lead"]}</p>', s, count=1, flags=re.S)
    must(n == 1, f"{path}: opening line not found")
    if 'id="comfort-care"' not in s:
        # before the in-clinic/at-home heading, after the case photo that closes the risks section
        must(s.count(c["before"]) == 1, f"{path}: section anchor not found")
        s = s.replace(c["before"], f'<h2 id="comfort-care">{c["h2"]}</h2><p>{c["care"]}</p>{c["before"]}')

    # visible answers and FAQ structured data must stay the same words
    q, a = c["enamel"]
    s, n = re.subn(rf"(<summary>{re.escape(q)}</summary>\s*<p>)(.*?)(</p>)",
                   lambda m: m.group(1) + html.escape(a, quote=False) + (re.search(r"\s*<a .*", m.group(2), re.S) or [""])[0] + m.group(3), s, count=1, flags=re.S)
    must(n == 1, f"{path}: enamel answer not found")
    sq, sa = c["steps"]
    if f"<summary>{sq}</summary>" not in s:
        s, n = re.subn(rf"<details[^>]*>\s*<summary>{re.escape(q)}</summary>", lambda m: f"<details><summary>{sq}</summary><p>{sa}</p></details>" + m.group(0), s, count=1)
        must(n == 1, f"{path}: answer list not found")

    def faq(m):
        d = json.loads(m.group(1))
        if not isinstance(d, dict) or d.get("@type") != "FAQPage":
            return m.group(0)
        items = d["mainEntity"]
        for it in items:
            if it["name"] == q:
                it["acceptedAnswer"]["text"] = a
        if not any(it["name"] == sq for it in items):
            i = next((i for i, it in enumerate(items) if it["name"] == q), len(items))
            items.insert(i, {"@type": "Question", "name": sq, "acceptedAnswer": {"@type": "Answer", "text": sa}})
        return f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>'

    s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', faq, s, flags=re.S)
    must(s.count(sq) == 2, f"{path}: session question not in page and structured data")
    s = re.sub(r'"dateModified": "[0-9-]+"', '"dateModified": "2026-12-31"', s)
    s = re.sub(r'<time datetime="[0-9-]+">(آخر تحديث|Last updated): [^<]*</time>',
               lambda m: f'<time datetime="2026-12-31">{m.group(1)}: {"31 ديسمبر 2026" if m.group(1) != "Last updated" else "31 December 2026"}</time>', s)
    # the new opening line carries the price, so the line under it no longer repeats it
    s = s.replace("من 3,000 جنيه في العيادة، وغالبًا جلسة واحدة. السعر النهائي بعد الكشف.", "غالبًا جلسة واحدة. السعر النهائي بعد الكشف.")
    s = s.replace("From EGP 3,000 in the clinic, usually one session. Final price after an examination.", "Usually one session. Final price after an examination.")
    save(p, old, s)

# one spelling of the office number everywhere, matching the structured data and the Google profile
office = re.compile(r"(Clinic|clinic|عيادة|Klinik|clínica|клиника|क्लिनिक) 317(?!\d)")
office_zh = re.compile(r"(?<![A-Za-z0-9])317 诊所")
for p in list(root.rglob("*.html")) + [root / "llms.txt"]:
    old = p.read_text(encoding="utf-8")
    save(p, old, office_zh.sub("CL317 诊所", office.sub(r"\1 CL317", old)))

llms = root / "llms.txt"
old = llms.read_text(encoding="utf-8")
save(llms, old, old.replace("In-clinic whitening with a professional whitening gel, supervised by the dentist, with your gums fully protected.",
                            "In-clinic laser whitening from EGP 3,000: a professional gel activated with a laser, supervised by the dentist, with your gums protected."))

# sitemap: keep each language link once per address
sm = root / "sitemap.xml"
old = sm.read_text(encoding="utf-8")


def once(m):
    seen = set()

    def keep(link):
        if link.group(1) in seen:
            return ""
        seen.add(link.group(1))
        return link.group(0)

    return re.sub(r'<xhtml:link rel="alternate" hreflang="([^"]+)"[^>]*/>', keep, m.group(0))


save(sm, old, re.sub(r"<url>.*?</url>", once, old, flags=re.S))

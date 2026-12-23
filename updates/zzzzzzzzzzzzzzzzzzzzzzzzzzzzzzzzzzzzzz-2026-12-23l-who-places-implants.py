"""23 Dec 2026: the main implants page had no question on who places the implants, which is what ChatGPT quotes
for competitors. Add it from published facts and link the implant dentist page. AR + EN. Idempotent."""
import sys, json, pathlib

root = pathlib.Path(sys.argv[1])
GOLD = 'style="color:var(--gold)"'
IMP = "implant-dentist-6th-of-october.html"
done = 0


def edit(path, pairs, faq=None, link=None):
    global done
    p = root / path; s = o = p.read_text(encoding="utf-8")
    for old, new in pairs:
        if new in s: continue
        if old not in s: raise SystemExit(f"{path}: not found: {old[:80]!r}")
        s = s.replace(old, new)
    if faq and f"<summary>{faq[0]}</summary>" not in s:
        q, a = faq
        i = s.find('<div class="faq">'); k = s.find('"mainEntity": [')
        if min(i, k) < 0: raise SystemExit(f"{path}: FAQ not found")
        item = json.dumps({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}, ensure_ascii=False)
        for pos, add in sorted([(i + 17, f"<details><summary>{q}</summary><p>{a}</p></details>"), (k + 15, item + ", ")], reverse=True):
            s = s[:pos] + add + s[pos:]
    if link and f'href="{IMP}"' not in s:
        i = s.rfind("<h2", 0, s.find('<div class="faq">'))
        if i < 0: raise SystemExit(f"{path}: heading not found")
        s = s[:i] + f'<p><a href="{IMP}" {GOLD}>{link}</a></p>' + s[i:]
    if s != o: p.write_text(s, encoding="utf-8"); done += 1


edit("dental-implants.html", [], (
    "مين بيعمل زراعة الأسنان في إنهانسد؟",
    "د. محمود عاطف، طبيب زراعة الأسنان، حاصل على ماجستير زراعة الأسنان من جامعة MSA وضمن فريق التدريس فيها. بيشتغل بتلات أنظمة: DUAL المصري، Neobiotech IS-III الكوري، وROOTT السويسري. كل حالة بتبدأ بكشف وأشعة، وبعدها خطة وسعر مكتوبين."),
    "دكتور زراعة الأسنان: د. محمود عاطف")
edit("en/dental-implants.html", [], (
    "Who places dental implants at Enhanced?",
    "Dr. Mahmoud Atef, implant dentist, who holds a master's in implantology from MSA University and is a Teaching Staff Member there. Three systems are available: DUAL (Egyptian), Neobiotech IS-III (Korean) and ROOTT (Swiss). Every case starts with an examination and X-ray, then a written plan and price."),
    "Our implant dentist: Dr. Mahmoud Atef")
edit("how-to-choose-a-dentist-6th-of-october.html", [], link="دكتور زراعة الأسنان: د. محمود عاطف")
edit("en/how-to-choose-a-dentist-6th-of-october.html", [], link="Our implant dentist: Dr. Mahmoud Atef")

print(f"who places implants: {done} files changed")

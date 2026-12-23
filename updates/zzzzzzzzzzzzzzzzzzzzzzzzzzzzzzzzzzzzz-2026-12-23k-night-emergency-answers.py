"""23 Dec 2026: Search Console shows patients asking for a 24-hour dentist and where to go with severe pain at
night. Answer it plainly on the emergency page: not open 24 hours, how the emergency line works. AR + EN. Idempotent."""
import sys, json, pathlib

root = pathlib.Path(sys.argv[1])
GOLD = 'style="color:var(--gold)"'
ENDO = "endodontist-6th-of-october.html"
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
    if link and f'href="{ENDO}"' not in s:
        i = s.rfind("<h2", 0, s.find('<div class="faq">'))
        if i < 0: raise SystemExit(f"{path}: heading not found")
        s = s[:i] + f'<p><a href="{ENDO}" {GOLD}>{link}</a></p>' + s[i:]
    if s != o: p.write_text(s, encoding="utf-8"); done += 1


edit("emergency-dental-care.html", [], (
    "ألم شديد في الضرس بالليل، أروح فين في 6 أكتوبر؟ وهل العيادة 24 ساعة؟",
    "العيادة مش مفتوحة 24 ساعة. مواعيدنا من السبت للخميس من 2 لـ 10 مساءً، وبعدها عندنا خط طوارئ: كلّمنا أو ابعت واتساب على 010 33522085، وطبيب بيرتّب معاك ويفتحلك العيادة. إحنا في ويست جيت بيزنس هب، الحي الأول، 6 أكتوبر، قريب من الشيخ زايد. ولو فيه تورم بينتشر أو حرارة عالية أو صعوبة في التنفس أو البلع، روح طوارئ المستشفى فورًا."))
edit("en/emergency-dental-care.html", [], (
    "I have severe toothache at night in 6th of October. Where can I go, and are you open 24 hours?",
    "The clinic is not open 24 hours. Our hours are Saturday to Thursday, 2 PM to 10 PM. After that, call or WhatsApp our emergency line on 010 33522085 and a dentist arranges to open the clinic for you. We are at Westgate Business Hub, 1st District, 6th of October, near Sheikh Zayed. For spreading swelling, a high fever, or trouble breathing or swallowing, go to a hospital emergency department straight away."))

print(f"night emergency answers: {done} files changed")

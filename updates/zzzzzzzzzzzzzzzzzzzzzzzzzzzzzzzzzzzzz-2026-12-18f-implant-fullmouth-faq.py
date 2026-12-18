"""Implant cost pages (AR + EN): add one FAQ on full-mouth / full-arch implant cost, built only
from prices already on the page (per-implant types) and the page's own rule that the plan and
final price come after the exam and X-ray. Added to the visible FAQ and the FAQPage schema.
Idempotent."""
import sys, json, pathlib
root = pathlib.Path(sys.argv[1])
ITEMS = {
 "dental-implant-cost.html": (
   "هستنى قد إيه لحد ما السنة تتركب؟",
   "عادةً من 3 لـ 6 شهور فترة التئام قبل التاج. وفي بعض الحالات المناسبة ممكن التحميل الفوري وتركيب السن في نفس يوم الزراعة.",
   "زراعة الفك كامل أو الفم كله بتتكلف قد إيه؟",
   "بتتحسب على عدد الزرعات اللي حالتك محتاجاها، وده بيتحدد بعد الكشف والأشعة. كل زرعة بسعر نوعها (6,000 جنيه مصري، 11,000 كوري، 13,000 سويسري)، وفوقها التركيبة الثابتة وسعرها بيتحدد بعد الكشف حسب عدد السنان. بتاخد الخطة والتكلفة كاملة مكتوبة قبل ما تقرر."),
 "en/dental-implant-cost.html": (
   "How long until the tooth is fitted?",
   "Usually a 3 to 6 month healing period before the crown. In suitable cases, immediate loading lets us fit the tooth on the day of surgery.",
   "How much do full-mouth dental implants cost?",
   "It depends on how many implants your case needs, which is decided after the examination and X-ray. Each implant is priced by type (EGP 6,000 Egyptian, 11,000 Korean, 13,000 Swiss), plus the fixed teeth on top, priced after the examination by the number of teeth. You get the full plan and cost in writing before you decide."),
}
for rel, (lq, la, q, a) in ITEMS.items():
    p = root / rel
    s = p.read_text(encoding="utf-8")
    if q in s:
        print("full-mouth FAQ already:", rel); continue
    old_html = f"<summary>{lq}</summary><p>{la}</p></details>"
    new_html = old_html + f"<details><summary>{q}</summary><p>{a}</p></details>"
    old_ld = json.dumps({"@type": "Question", "name": lq, "acceptedAnswer": {"@type": "Answer", "text": la}}, ensure_ascii=False)
    new_ld = old_ld + ", " + json.dumps({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}, ensure_ascii=False)
    if s.count(old_html) != 1 or s.count(old_ld) != 1:
        raise SystemExit(f"full-mouth FAQ: anchor not found once in {rel}: {s.count(old_html)} {s.count(old_ld)}")
    s = s.replace(old_html, new_html).replace(old_ld, new_ld)
    p.write_text(s, encoding="utf-8"); print("full-mouth FAQ added:", rel)

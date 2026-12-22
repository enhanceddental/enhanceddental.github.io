"""23 Dec 2026: braces prices given by Dr. Ahmed: EGP 20,000 to 35,000 by case; 30% down and the rest
over the treatment, no interest; cash or Visa; retainer 5,000 per jaw; follow-up 500 every 6 months.
Fixed braces only: clear aligners stay priced after the examination. Idempotent; stops the build on
a missing anchor."""
import sys, re, json, pathlib

root = pathlib.Path(sys.argv[1])
TD = '<td style="padding:10px 12px;border-bottom:1px solid var(--line)">'
GOLD = 'style="color:var(--gold)"'
done = 0


def edit(path, pairs, dates=True):
    global done
    p = root / path; s = o = p.read_text(encoding="utf-8")
    for old, new, count in pairs:
        if new in s: continue
        if s.count(old) != count: raise SystemExit(f"{path}: expected {count} of {old[:70]!r}, found {s.count(old)}")
        s = s.replace(old, new)
    if dates: s = re.sub(r'"dateModified": "2026-1[12]-\d\d"', '"dateModified": "2026-12-23"', s)
    if s != o: p.write_text(s, encoding="utf-8"); done += 1


def faq_pairs(old_q, old_a, new_a, extra):
    """Replace one answer (visible + schema) and add questions after it."""
    schema = lambda q, a: json.dumps({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}, ensure_ascii=False)
    show = lambda q, a: f"<details><summary>{q}</summary><p>{a}</p></details>"
    qa = [(old_q, new_a)] + extra
    return [(show(old_q, old_a), "".join(show(*x) for x in qa), 1), (schema(old_q, old_a), ", ".join(schema(*x) for x in qa), 1)]


AR_COST = "سعر التقويم الثابت في إنهانسد من 20,000 إلى 35,000 جنيه حسب الحالة. بعد الكشف والأشعة بتاخد خطة مكتوبة فيها سعر حالتك قبل ما تبدأ."
EN_COST = "Fixed braces at Enhanced cost EGP 20,000 to 35,000, depending on the case. After the examination and X-rays you get a written plan with your price before you start."
AR_PLAN = ("ينفع أقسّط التقويم؟", "أيوه. بتدفع 30% مقدم، والباقي بيتقسم على مدة العلاج من غير فوائد. الدفع كاش أو فيزا.")
EN_PLAN = ("Can I pay for braces in instalments?", "Yes. You pay 30% in advance and the rest over the treatment period, with no interest. You can pay in cash or by Visa.")
AR_AFTER = ("إيه التكلفة بعد ما التقويم يخلص؟", "المثبّت بـ 5,000 جنيه للفك الواحد، والمتابعة كل 6 شهور بـ 500 جنيه.")
EN_AFTER = ("What does it cost after the braces come off?", "A retainer is EGP 5,000 per jaw, and a follow-up visit every 6 months is EGP 500.")

edit("orthodontics.html", [
    ("<dd>يعتمد على الحالة، وتحصل على خطة مكتوبة تتضمن التكلفة بعد الكشف والأشعة</dd>",
     f'<dd>التقويم الثابت من 20,000 إلى 35,000 جنيه حسب الحالة، بمقدم 30% والباقي على مدة العلاج بدون فوائد (<a href="dental-prices.html" {GOLD}>كل الأسعار</a>)</dd>', 1),
    ("ويست جيت بيزنس هب. كشف وأشعة وخطة واضحة.\">", "ويست جيت بيزنس هب. من 20,000 إلى 35,000 جنيه، والتقسيط بدون فوائد.\">", 2),
    ('<time datetime="2026-11-21">آخر تحديث: 21 نوفمبر 2026</time>', '<time datetime="2026-12-23">آخر تحديث: 23 ديسمبر 2026</time>', 1),
] + faq_pairs("تقويم الأسنان بكام؟", "السعر بيعتمد على نوع الجهاز ومدة العلاج. بعد الكشف والأشعة بتاخد خطة مكتوبة فيها التكلفة قبل ما تبدأ.", AR_COST, [AR_PLAN, AR_AFTER]))

edit("en/orthodontics.html", [
    ("<dd>Depends on the case; written plan with the cost after the examination and X-rays</dd>",
     f'<dd>Fixed braces EGP 20,000 to 35,000 depending on the case; 30% in advance and the rest over the treatment, no interest (<a href="dental-prices.html" {GOLD}>all prices</a>)</dd>', 1),
    ("with two orthodontists at Enhanced Dental Clinic, Westgate Business Hub. Examination, X-rays and a clear plan.\">",
     "with two orthodontists at Enhanced. EGP 20,000 to 35,000 by case, interest-free instalments.\">", 2),
    ('<time datetime="2026-11-21">Last updated: 21 November 2026</time>', '<time datetime="2026-12-23">Last updated: 23 December 2026</time>', 1),
] + faq_pairs("How much do braces cost?", "It depends on the type of appliance and the length of treatment. After the examination and X-rays you get a written plan with the cost before you start.", EN_COST, [EN_PLAN, EN_AFTER]))

row = lambda a, b, c: f"<tr>{TD}{a}</td>{TD}{b}</td>{TD}{c}</td></tr>"
AB, AA = f'<a href="orthodontics.html" {GOLD}>', f'<a href="clear-aligners.html" {GOLD}>'
edit("dental-prices.html", [
    (row(f"{AB}التقويم</a> و{AA}التقويم الشفاف</a>", "حسب الحالة", "خطة مكتوبة بالتكلفة بعد الكشف والأشعة"),
     row(f"{AB}التقويم الثابت</a>", "من 20,000 إلى 35,000 جنيه", "حسب الحالة. 30% مقدم والباقي على مدة العلاج بدون فوائد")
     + row("مثبّت بعد التقويم", "5,000 جنيه", "للفك الواحد") + row("متابعة بعد التقويم", "500 جنيه", "كل 6 شهور")
     + row(f"{AA}التقويم الشفاف</a>", "حسب الحالة", "خطة مكتوبة بالتكلفة بعد الكشف والأشعة"), 1),
    ('<time datetime="2026-12-02">آخر تحديث للأسعار: 11 ديسمبر 2026</time>', '<time datetime="2026-12-23">آخر تحديث للأسعار: 23 ديسمبر 2026</time>', 1),
] + faq_pairs("ينفع أدفع بالتقسيط؟", "اسألنا وإنت بتحجز، طرق الدفع بتعتمد على خطة العلاج.",
              "للتقويم الثابت أيوه: 30% مقدم والباقي على مدة العلاج من غير فوائد. لباقي العلاجات اسألنا وإنت بتحجز.", []))
edit("en/dental-prices.html", [
    (row(f"{AB}Braces</a> and {AA}clear aligners</a>", "Depends on the case", "Written plan with the cost after examination and X-rays"),
     row(f"{AB}Fixed braces</a>", "EGP 20,000 – 35,000", "Depends on the case. 30% in advance, the rest over the treatment, no interest")
     + row("Retainer after braces", "EGP 5,000", "Per jaw") + row("Follow-up after braces", "EGP 500", "Every 6 months")
     + row(f"{AA}Clear aligners</a>", "Depends on the case", "Written plan with the cost after examination and X-rays"), 1),
    ('<time datetime="2026-12-02">Prices updated: 11 December 2026</time>', '<time datetime="2026-12-23">Prices updated: 23 December 2026</time>', 1),
] + faq_pairs("Can I pay in instalments?", "Ask us when you book. Payment options depend on the treatment plan.",
              "For fixed braces, yes: 30% in advance and the rest over the treatment period, with no interest. For other treatments, ask us when you book.", []))

edit("clear-aligners-vs-braces.html", [
    ("<li>تعتمد التكلفة والمدة على حالتك، وتحصل عليهما مكتوبتين بعد الكشف.</li>",
     f'<li>التقويم الثابت في إنهانسد من 20,000 إلى 35,000 جنيه حسب الحالة (<a href="orthodontics.html" {GOLD}>التفاصيل والتقسيط</a>). أما سعر التقويم الشفاف فيُحدد بعد الكشف. وتحصل على التكلفة والمدة مكتوبتين.</li>', 1),
    ('<time datetime="2026-11-21">آخر تحديث: 21 نوفمبر 2026</time>', '<time datetime="2026-12-23">آخر تحديث: 23 ديسمبر 2026</time>', 1)])
edit("en/clear-aligners-vs-braces.html", [
    ("<li>Cost and length depend on your case; you get them in writing after the examination.</li>",
     f'<li>Fixed braces at Enhanced cost EGP 20,000 to 35,000 depending on the case (<a href="orthodontics.html" {GOLD}>details and instalments</a>). Clear aligners are priced after the examination. You get the cost and length in writing.</li>', 1),
    ('<time datetime="2026-11-21">Last updated: 21 November 2026</time>', '<time datetime="2026-12-23">Last updated: 23 December 2026</time>', 1)])

edit("llms.txt", [
    ("- Braces and clear aligners: depends on the case",
     "- Fixed braces: EGP 20,000 to 35,000 depending on the case; 30% in advance and the rest over the treatment, no interest; cash or Visa\n"
     "- After braces: retainer EGP 5,000 per jaw; follow-up EGP 500 every 6 months\n- Clear aligners: priced after the examination", 1),
    ("(Saudi Arabia, UAE, Qatar)", "(Saudi Arabia, UAE, Kuwait, Qatar)", 1)], dates=False)

print(f"braces prices: {done} files changed")

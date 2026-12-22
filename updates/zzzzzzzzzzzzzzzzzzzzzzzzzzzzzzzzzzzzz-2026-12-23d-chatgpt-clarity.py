"""23 Dec 2026: answer the gaps found in the live AI tests (owner asked to keep improving
ChatGPT visibility). A clinic facts + dentists block on the About page, a Sheikh Zayed implant
answer on the implant pages, and a Saudi implant answer on the Gulf FAQ. AR + EN. Only facts
already published or supplied by the owner; no specialist titles beyond the documented ones.
Idempotent; stops the build if an anchor is missing."""
import sys, re, json, pathlib

root = pathlib.Path(sys.argv[1])
done = 0


def rw(path, fn):
    global done
    p = root / path; s = p.read_text(encoding="utf-8"); t = fn(s, path)
    if t != s: p.write_text(t, encoding="utf-8"); done += 1


def once(s, anchor, path):
    if s.count(anchor) != 1: raise SystemExit(f"{path}: expected one {anchor[:60]!r}, found {s.count(anchor)}")


def details(qa):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in qa)


def question(q, a):
    return {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}


def faq_after(s, path, last_q, q, a):
    if f"<summary>{q}</summary>" in s: return s
    i = s.find(f"<details><summary>{last_q}</summary>")
    k = s.find('{"@type": "Question", "name": "' + last_q + '"')
    if i < 0 or k < 0: raise SystemExit(f"{path}: FAQ anchor not found")
    j = s.find("</details>", i) + len("</details>")
    e = s.find("}}", k) + 2
    for pos, add in sorted([(j, details([(q, a)])), (e, ", " + json.dumps(question(q, a), ensure_ascii=False))], reverse=True):
        s = s[:pos] + add + s[pos:]
    return s


# 1. About page: who the clinic is and who works there
ABOUT = {
 "about.html": ("معلومات العيادة باختصار", [
  ("إيه هي عيادة إنهانسد لطب الأسنان؟", "عيادة أسنان في 6 أكتوبر، ويست جيت بيزنس هب، الدور الثاني، عيادة 317، قريبة من الشيخ زايد. مفتوحة من السبت للخميس من 2 الظهر لحد 10 بالليل، والتليفون والواتساب ‎+20 10 33522085."),
  ("مين الدكاترة في إنهانسد؟", "د. أحمد ناصر، مؤسس العيادة (طب الأسنان الترميمي). د. مؤمن جبر، علاج الجذور (ماجستير ودكتوراه من جامعة عين شمس). د. محمود عاطف، زراعة الأسنان (ضمن فريق التدريس بجامعة MSA). ومعاهم د. فاطمة هشام (أسنان الأطفال)، د. شذى جمال (التركيبات والتجميل)، د. رامي محمد ود. عاصم شرباش (التقويم)، ود. صلاح الدين (أطقم الأسنان)."),
  ("إيه العلاجات المتاحة؟", "زراعة الأسنان، حشو العصب، الفينير، التيجان، التبييض، التقويم، أسنان الأطفال، أطقم الأسنان وطب الأسنان العام. كل علاج بيبدأ بكشف وخطة وسعر مكتوبين."),
 ], "صفحة الأطباء"),
 "en/about.html": ("The clinic at a glance", [
  ("What is Enhanced Dental Clinic?", "A dental clinic in 6th of October City, Egypt, at Westgate Business Hub, 2nd floor, Clinic 317, close to Sheikh Zayed. Open Saturday to Thursday, 2 PM to 10 PM. Phone and WhatsApp: +20 10 33522085."),
  ("Who are the dentists at Enhanced?", "Dr. Ahmed Nasser, founder (restorative dentistry). Dr. Momen Gabr, root canal treatment (MSc and PhD, Ain Shams University). Dr. Mahmoud Atef, dental implants (Teaching Staff Member at MSA University). With them are Dr. Fatma Hesham (children's dentistry), Dr. Shada Gamal (crowns and cosmetic dentistry), Dr. Ramy Mohamed and Dr. Assem Sharabash (orthodontics) and Dr. Salah El Din (dentures)."),
  ("Which treatments are available?", "Dental implants, root canal treatment, veneers, crowns, whitening, braces, children's dentistry, dentures and general dentistry. Every treatment starts with an examination and a written plan and price."),
 ], "Meet the dentists"),
}
for path, (h, qa, more) in ABOUT.items():
    def fn(s, path, h=h, qa=qa, more=more):
        if "<!--facts-->" in s: return s
        cta = '<section class="section cta">'
        once(s, cta, path); once(s, "</head>", path)
        block = (f'<!--facts--><section class="section"><div class="wrap"><div class="prose rv"><h2>{h}</h2><div class="faq">{details(qa)}</div>'
                 f'<p><a href="doctors.html" style="color:var(--gold)">{more}</a></p></div></div></section>')
        ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [question(q, a) for q, a in qa]}
        s = s.replace(cta, block + cta)
        return s.replace("</head>", f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>')
    rw(path, fn)

# 2. Implant pages: Sheikh Zayed, and a way through to the Gulf questions
IMPL = {
 "dental-implants.html": ("زراعة الأسنان في 6 أكتوبر | أشعة وخطة مكتوبة – إنهانسد", "زراعة الأسنان في 6 أكتوبر والشيخ زايد | إنهانسد",
  "العيادة فين بالنسبة للحصري والشيخ زايد؟", "ساكن في الشيخ زايد وعايز تزرع، ينفع؟",
  "أيوه. إنهانسد في ويست جيت بيزنس هب بالحي الأول في 6 أكتوبر، قريبة من الشيخ زايد. الزراعة بيعملها د. محمود عاطف، والسن الواحدة (زرعة وتاج زيركون ألماني) من 12,500 جنيه، بعد كشف وأشعة وخطة مكتوبة.",
  "جاي من السعودية أو الخليج؟ أسئلة القادمين من الخليج"),
 "en/dental-implants.html": ("Dental Implants in 6th of October | Enhanced Dental", "Dental Implants in 6th of October & Sheikh Zayed | Enhanced",
  "Where is the clinic from Al Hosary and Sheikh Zayed?", "I live in Sheikh Zayed. Can I have implants at Enhanced?",
  "Yes. Enhanced is at Westgate Business Hub in the 1st District of 6th of October, close to Sheikh Zayed. Dr. Mahmoud Atef places the implants, and one tooth (implant and German zirconia crown) starts from EGP 12,500, after an examination, X-ray and written plan.",
  "Travelling from the Gulf? Questions from Gulf patients"),
}
for path, (old_t, new_t, last, q, a, gulf) in IMPL.items():
    def fn(s, path, old_t=old_t, new_t=new_t, last=last, q=q, a=a, gulf=gulf):
        s = faq_after(s, path, last, q, a)
        if old_t in s: s = s.replace(old_t, new_t)
        elif new_t not in s: raise SystemExit(f"{path}: title not found")
        link = f'<p><a href="dental-treatment-egypt-gulf-faq.html" style="color:var(--gold)">{gulf}</a></p>'
        if link not in s:
            anchor = '<p class="muted" style="margin-top:28px"><time datetime='
            once(s, anchor, path); s = s.replace(anchor, link + anchor)
        return s
    rw(path, fn)

# 3. Gulf FAQ: implants from Saudi Arabia
GULF = {
 "dental-treatment-egypt-gulf-faq.html": ("هل يمكنني الجمع بين العلاج وإجازة عائلية في القاهرة؟",
  "أنا من السعودية وأريد زراعة أسنان في مصر، ماذا تقدم إنهانسد؟",
  "عيادتنا في مدينة 6 أكتوبر بالقاهرة الكبرى. يقوم بالزراعة د. محمود عاطف، ولدينا ثلاثة أنظمة: DUAL المصري وNeobiotech IS-III الكوري وROOTT السويسري. تكلفة السن الواحدة مع تلبيسة الزيركون الألماني 12,500 أو 17,500 أو 19,500 جنيه مصري. خطط لرحلتين على الأقل، وأرسل أشعتك على واتساب قبل السفر. الخطة النهائية بعد الفحص في العيادة."),
 "en/dental-treatment-egypt-gulf-faq.html": ("Can I combine treatment with a family holiday in Cairo?",
  "I live in Saudi Arabia and want dental implants in Egypt. What does Enhanced offer?",
  "Our clinic is in 6th of October City, Greater Cairo. Dr. Mahmoud Atef places the implants, and we offer three systems: DUAL (Egyptian), Neobiotech IS-III (Korean) and ROOTT (Swiss). One tooth with a German zirconia crown costs EGP 12,500, 17,500 or 19,500. Plan at least two trips and send your X-ray on WhatsApp before you travel. The final plan is made after we examine you."),
}
for path, (last, q, a) in GULF.items():
    rw(path, lambda s, path, last=last, q=q, a=a: faq_after(s, path, last, q, a))

print(f"chatgpt clarity: {done} files changed")

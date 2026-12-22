"""23 Dec 2026: answer the remaining gaps from the live AI tests (owner: "do everything else now"):
veneers, veneers for Saudi patients, and tourists. AR + EN, using only prices, visits and
dentists already published. Also brings llms.txt in line with the approved doctor titles.
Idempotent; stops the build if an anchor is missing."""
import sys, re, json, pathlib

root = pathlib.Path(sys.argv[1])
done = 0


def rw(path, fn):
    global done
    p = root / path; s = p.read_text(encoding="utf-8"); t = fn(s, path)
    if t != s: p.write_text(t, encoding="utf-8"); done += 1


def faq_after(s, path, last_q, q, a):
    if f"<summary>{q}</summary>" in s: return s
    i = s.find(f"<details><summary>{last_q}</summary>")
    k = s.find('{"@type": "Question", "name": ' + json.dumps(last_q.replace("&#x27;", "'"), ensure_ascii=False))
    if i < 0 or k < 0: raise SystemExit(f"{path}: FAQ anchor not found: {last_q}")
    j = s.find("</details>", i) + len("</details>")
    e = s.find("}}", k) + 2
    item = {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
    html = f"<details><summary>{q}</summary><p>{a}</p></details>"
    for pos, add in sorted([(j, html), (e, ", " + json.dumps(item, ensure_ascii=False))], reverse=True):
        s = s[:pos] + add + s[pos:]
    return s


# page: (question to follow, [(question, answer), ...])
FAQ = {
 "veneers.html": ("ينفع أبيّض الفينير؟", [
  ("عايز أعمل فينير في مصر، إنهانسد بتقدّم إيه؟", "فينير إيماكس وكومبوزيت في عيادتنا في 6 أكتوبر، مع د. شذى جمال (التركيبات والتجميل). الفينير بـ 5,000 جنيه للسن، وغالبًا من 2 لـ 3 زيارات. بنبدأ بكشف وصور، وتختار معانا الشكل والدرجة، وبتاخد خطة وسعر مكتوبين قبل ما نبدأ."),
  ("ساكن في الشيخ زايد، ينفع أعمل الفينير عندكم؟", "أيوه. إنهانسد في ويست جيت بيزنس هب بالحي الأول في 6 أكتوبر، قريبة من الشيخ زايد وفيه مكان تركن فيه. مفتوحين من السبت للخميس من 2 الظهر لحد 10 بالليل."),
 ]),
 "en/veneers.html": ("Can veneers be whitened?", [
  ("I want veneers in Egypt. What does Enhanced offer?", "E.max and composite veneers at our clinic in 6th of October City, Greater Cairo, with Dr. Shada Gamal (crowns and cosmetic dentistry). Veneers are EGP 5,000 per tooth and usually take 2 to 3 visits. We start with an examination and photos, you choose the shape and shade with us, and you get a written plan and price before anything starts."),
  ("I live in Sheikh Zayed. Can I have veneers at Enhanced?", "Yes. Enhanced is at Westgate Business Hub in the 1st District of 6th of October, close to Sheikh Zayed, with parking on site. We are open Saturday to Thursday, 2 PM to 10 PM."),
 ]),
 "dental-treatment-egypt-gulf-faq.html": ("أنا من السعودية وأريد زراعة أسنان في مصر، ماذا تقدم إنهانسد؟", [
  ("أنا من السعودية وأريد تركيب فينير في مصر، ماذا تقدم إنهانسد؟", "نقدم فينير الإيماكس والكومبوزيت في عيادتنا بمدينة 6 أكتوبر، القاهرة الكبرى، مع د. شذى جمال (التركيبات والتجميل). السعر 5,000 جنيه مصري للسن، وهو نفس السعر للمرضى المصريين. خطط لزيارتين إلى ثلاث زيارات لفينير الإيماكس، وأرسل صور ابتسامتك ومواعيد سفرك على واتساب قبل حجز الطيران. الخطة النهائية بعد الفحص في العيادة."),
 ]),
 "en/dental-treatment-egypt-gulf-faq.html": ("I live in Saudi Arabia and want dental implants in Egypt. What does Enhanced offer?", [
  ("I live in Saudi Arabia and want veneers in Egypt. What does Enhanced offer?", "We offer E.max and composite veneers at our clinic in 6th of October City, Greater Cairo, with Dr. Shada Gamal (crowns and cosmetic dentistry). The price is EGP 5,000 per tooth, the same as for Egyptian patients. Plan for two to three visits for E.max veneers, and send photos of your smile and your travel dates on WhatsApp before you book a flight. The final plan is made after we examine you."),
 ]),
 "dental-care-for-visitors-to-egypt.html": ("ينفع أدفع بالدولار أو اليورو؟", [
  ("أنا سائح في القاهرة ومحتاج دكتور أسنان، إنهانسد بتقدّم إيه؟", "عيادتنا في 6 أكتوبر بالقاهرة الكبرى، وبنتكلم عربي وإنجليزي. الكشف والأشعة الأول، وبعدها خطة وسعر مكتوبين، بنفس أسعار المرضى المصريين. الكشف وتنضيف الجير والحشو غالبًا زيارة واحدة، أما الفينير والتيجان والزراعة فمحتاجين وقت أطول. ابعتلنا على واتساب ‎+20 10 33522085 مواعيد سفرك ومشكلتك."),
 ]),
 "en/dental-care-for-visitors-to-egypt.html": ("Can I pay in dollars or euros?", [
  ("I am a tourist in Cairo and need a dentist. What does Enhanced offer?", "Our clinic is in 6th of October City, Greater Cairo, and we speak English and Arabic. You have an examination and X-ray first, then a written plan and price, at the same prices Egyptian patients pay. A check-up, scaling or a filling usually takes one visit; veneers, crowns and implants need longer. Send your travel dates and the problem on WhatsApp: +20 10 33522085."),
 ]),
}
for path, (last, qas) in FAQ.items():
    def fn(s, path, last=last, qas=qas):
        prev = last
        for q, a in qas: s = faq_after(s, path, prev, q, a); prev = q
        return s
    rw(path, fn)

TITLES = {
 "veneers.html": ("الفينير في 6 أكتوبر | فينير إيماكس وكومبوزيت – إنهانسد", "الفينير في 6 أكتوبر والشيخ زايد | إيماكس وكومبوزيت – إنهانسد"),
 "en/veneers.html": ("Veneers in 6th of October | E.max &amp; Composite – Enhanced", "Veneers in 6th of October &amp; Sheikh Zayed | Enhanced"),
}
for path, (old, new) in TITLES.items():
    def fn(s, path, old=old, new=new):
        if old in s: return s.replace(old, new)
        if new not in s: raise SystemExit(f"{path}: title not found")
        return s
    rw(path, fn)


def llms(s, path):
    swaps = [
     ("- كل علاج مع أخصائي: علاج الجذور مع د. مؤمن جبر، الزراعة والجراحة مع د. محمود عاطف،", "- الأطباء حسب العلاج: علاج الجذور مع د. مؤمن جبر، زراعة الأسنان مع د. محمود عاطف،"),
     ("designed around your face, skin tone and the smile you want, chosen with you before we begin.\n", "designed around your face, skin tone and the smile you want, chosen with you before we begin. EGP 5,000 per tooth, usually 2 to 3 visits.\n"),
     ("## Links\n", "## Patients from abroad\n\n- [Questions from Gulf patients (Saudi Arabia, UAE, Qatar)](https://enhanceddentalclinic.com/en/dental-treatment-egypt-gulf-faq.html): trips, visits and prices for implants and veneers.\n- [Dental care for visitors to Egypt](https://enhanceddentalclinic.com/en/dental-care-for-visitors-to-egypt.html): same prices as Egyptian patients; Arabic and English spoken.\n\n## Links\n"),
    ]
    for old, new in swaps:
        if new in s: continue
        if s.count(old) != 1: raise SystemExit(f"{path}: expected one {old[:50]!r}, found {s.count(old)}")
        s = s.replace(old, new)
    return s


rw("llms.txt", llms)
print(f"veneers and visitors: {done} files changed")

"""Dr. Ahmed, 30 Dec 2026: "Continue seo dominance". The searches closest to page one in December (bridges, dental emergency, braces centre near me)
get the words people type on their existing pages, and the home pages link to the treatments Google reads less often.
No price, hour or clinical-result claim is new. Idempotent; stops the build on a missing anchor."""
import sys, re, json, html, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from guide_page_lib import Release, GOLD

r = Release(sys.argv[1], "closest-pages", "2026-12-30")
MARK, NG = "<!--closest-pages-->", "night-guard-bruxism-6-october"
EDIT = {
 "emergency-dental-care": dict(h1="طوارئ أسنان في 6 أكتوبر",
  faq=("طوارئ أسنان مفتوح الآن في 6 أكتوبر؟", "عيادة إنهانسد بتستقبل الطوارئ من السبت للخميس من 2 لـ 10 مساءً. ابعت واتساب أو اتصل على 010 33522085 قبل ما تتحرك علشان نأكدلك الميعاد. بعد 10 مساءً ويوم الجمعة العيادة مقفولة، ولو فيه تورم بيزيد أو صعوبة في البلع أو التنفس روح طوارئ المستشفى فورًا.")),
 "en/emergency-dental-care": dict(h1="Emergency Dentist in 6th of October",
  faq=("Is there an emergency dentist open now in 6th of October?", "Enhanced Dental Clinic sees emergencies Saturday to Thursday, 2 PM to 10 PM. WhatsApp or call 010 33522085 before you set off so we can confirm a time. We are closed after 10 PM and on Fridays. If swelling is spreading or you have trouble swallowing or breathing, go to a hospital emergency department at once.")),
 "dental-bridges": dict(title="كوبري أسنان في 6 أكتوبر: مين يناسبه وكوبري ولا زرعة | Enhanced",
  desc="كوبري أسنان ثابت يعوّض السنة المفقودة: مين يناسبه، محتاج كام وحدة، عيوبه، وكوبري للأسنان ولا زرعة. الكشف بالأشعة 500 جنيه في 6 أكتوبر.",
  faq=("ينفع كوبري للأسنان الأمامية؟", "في حالات كتير أيوه. الخامة واللون بيتختاروا على حسب مكان السنة والعضة، والكشف والأشعة بيحددوا لو السنتين اللي جنب الفراغ يقدروا يشيلوا الكوبري، ولا الزرعة أنسب.")),
 "en/dental-bridges": dict(faq=("Can a bridge replace a front tooth?", "Often, yes. The material and shade are chosen for the tooth's position and your bite, and the examination and X-ray show whether the teeth beside the gap can carry a bridge or an implant suits you better.")),
 "orthodontics": dict(faq=("بتدور على مركز تقويم أسنان قريب منك في 6 أكتوبر؟", "عيادة إنهانسد في ويست جيت بيزنس هب، الحي الأول، 6 أكتوبر، وفيها أخصائيان للتقويم: د. رامي محمد ود. عاصم شرباش، للأطفال والكبار. التقويم الثابت من 20,000 إلى 35,000 جنيه حسب الحالة، بمقدم 30% والباقي على مدة العلاج بدون فوائد.")),
 "en/orthodontics": dict(faq=("Looking for an orthodontic clinic near you in 6th of October?", "Enhanced Dental Clinic is at Westgate Business Hub, 1st District, 6th of October, with two orthodontists, Dr. Ramy Mohamed and Dr. Assem Sharabash, for children and adults. Fixed braces cost EGP 20,000 to 35,000 by case, with 30% in advance and the rest over the treatment, interest-free.")),
}
# home answer "which treatments": link the pages, and name the night guard and jaw joint care
HOME = {
 "": (("، والخلع، والطوارئ.", "، والخلع، وواقي الأسنان الليلي ومفصل الفك، والطوارئ."),
      (("الجسور", "dental-bridges"), ("التقويم المعدني والشفاف", "orthodontics"), ("أسنان الأطفال", "kids-dentistry"), ("واقي الأسنان الليلي ومفصل الفك", NG), ("الطوارئ", "emergency-dental-care"))),
 "en/": ((", extractions and emergency care.", ", extractions, night guards and jaw joint (TMJ) care, and emergency care."),
      (("crowns and bridges", "dental-bridges"), ("braces and clear aligners", "orthodontics"), ("children&#x27;s dentistry", "kids-dentistry"), ("night guards and jaw joint (TMJ) care", NG), ("emergency care", "emergency-dental-care"))),
}


def add_faq(s, q, t, what):
    m = re.search(r'<script type="application/ld\+json">((?:(?!</script>).)*"FAQPage".*?)</script>', s, re.S); r.must(m, f"{what}: FAQ data not found")
    d = json.loads(m[1]); node = next((n for n in d.get("@graph", [d]) if n.get("@type") == "FAQPage"), None); r.must(node, f"{what}: FAQ node not found")
    node["mainEntity"].append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}})
    s = s.replace(m[1], json.dumps(d, ensure_ascii=False)); r.must(s.count('<div class="faq">') == 1, f"{what}: question list not found")
    j = s.index("</div>", s.index('<div class="faq">'))
    return s[:j] + f"<details><summary>{html.escape(q, quote=False)}</summary><p>{html.escape(t, quote=False)}</p></details>" + s[j:]


for page, e in EDIT.items():
    path = f"{page}.html"; s = r.read(path)
    if MARK in s: continue
    if "title" in e:
        for pat, rep in ((r"<title>.*?</title>", f"<title>{e['title']}</title>"), (r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e["title"]}">')):
            s = r.sub1(pat, rep, s, path + " title")
    if "desc" in e:
        for k in ('name="description"', 'property="og:description"'): s = r.sub1(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{html.escape(e["desc"])}">', s, f"{path} {k}")
    if "h1" in e: s = r.sub1(r'<h1 class="display h1">.*?</h1>', f'<h1 class="display h1">{e["h1"]}</h1>', s, path + " heading")
    s = add_faq(s, *e["faq"], path)
    r.write(path, s.replace("</main>", MARK + "</main>", 1) if "</main>" in s else s.replace("</body>", MARK + "</body>", 1))

for pre, ((old, new), links) in HOME.items():
    path = f"{pre}index.html"; s = r.read(path)
    if f'href="{NG}.html"' in s and new in s: continue
    r.must(s.count(old) == 2, f"{path}: treatments answer expected twice (page and data), found {s.count(old)}")
    s = s.replace(old, new)
    lead = "طب الأسنان العام، والتبييض" if not pre else "General dentistry, teeth whitening"
    i = s.index(f"<p>{lead}"); j = s.index("</p>", i); para = s[i:j]
    for words, page in links:
        w = words if words in para else html.unescape(words)
        r.must(para.count(w) == 1, f"{path}: '{w}' not found in the treatments answer")
        para = para.replace(w, f'<a href="{page}.html" {GOLD}>{w}</a>')
    r.write(path, s[:i] + para + s[j:])
print("closest-pages: done")

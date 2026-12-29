"""Dr. Ahmed, 29 Dec 2026: gingivectomy is done at the clinic depending on the case, and TMJ (jaw joint) problems are treated by Dr. Mahmoud Atef.
Say so on the gum, night guard and Dr. Mahmoud pages (AR/EN). No method, dentist for gingivectomy, outcome or price is claimed. Idempotent."""
import sys, re, json, html, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from guide_page_lib import Release, a

r = Release(sys.argv[1], "gum-and-tmj", "2026-12-29")
NG, MARK = "night-guard-bruxism-6-october", "<!--gum-tmj-->"
EDIT = {
 "gum-treatment": dict(
  swap=[("في الكشف بنقولك لو حالتك محتاجاه وإيه الاختيارات قدامك.</p>", "في إنهانسد بنعمل قص اللثة للحالات اللي محتاجاه: في الكشف بنقولك لو حالتك منها، وإيه الاختيارات قدامك، والسعر حسب الحالة.</p>")],
  faq=[("بتعملوا قص اللثة في العيادة؟", "أيوه، حسب الحالة. بنكشف على اللثة الأول، ولو قص اللثة مناسب ليك بنقولك السعر قبل ما نبدأ.")]),
 "en/gum-treatment": dict(
  swap=[("At the examination we tell you whether your case needs it and what your options are.</p>", "We do gingivectomies at Enhanced for the cases that need them: at the examination we tell you whether yours is one, what your options are, and the price for your case.</p>")],
  faq=[("Do you do gingivectomy at the clinic?", "Yes, depending on the case. We examine your gums first, and if a gingivectomy suits you, we tell you the price before we start.")]),
 NG: dict(
  desc="نايت جارد (واقي ليلي) وجبيرة إطباقية، وعلاج مشاكل مفصل الفك مع د. محمود عاطف في عيادة إنهانسد، 6 أكتوبر. علامات الجز على الأسنان والخطوات.",
  swap=[("ولو فيه ألم أو <a href=\"dental-terms.html\" style=\"color:var(--gold)\">مشكلة في مفصل الفك</a> محتاجة تقييم مختلف، الدكتور هيقولك بصراحة ويوجّهك.",
         "ود. محمود بيعالج كمان <a href=\"dental-terms.html\" style=\"color:var(--gold)\">مشاكل مفصل الفك</a> (TMJ)، وخطة العلاج بتتحدد حسب السبب اللي يظهر في الكشف."),
        ("ويقولك لو واقي ليلي أو جبيرة ممكن يساعدوا، أو محتاج تتوجه لتخصص تاني.", "ود. محمود عاطف بيعالج مشاكل مفصل الفك: بيحدد لو واقي ليلي أو جبيرة أو علاج تاني هو المناسب ليك.")],
  faq=[("بتعالجوا مشاكل مفصل الفك (TMJ)؟", "أيوه، د. محمود عاطف، جراح الوجه والفكين، بيعالج مشاكل مفصل الفك. بيكشف على الفك والعضة والسنان الأول، والعلاج بيتحدد حسب السبب.")]),
 "en/" + NG: dict(
  desc="Night guards, occlusal splints and jaw joint (TMJ) treatment with Dr. Mahmoud Atef at Enhanced Dental Clinic, 6th of October. Bruxism signs, jaw pain and steps.",
  swap=[("If you have pain or a <a href=\"dental-terms.html\" style=\"color:var(--gold)\">jaw joint (TMJ) problem</a> that needs a different assessment, he will tell you plainly and point you to the right care.",
         "Dr. Mahmoud also treats <a href=\"dental-terms.html\" style=\"color:var(--gold)\">jaw joint (TMJ) problems</a>, with a plan that depends on the cause found at the examination."),
        ("and tells you whether a night guard or splint may help, or whether you need another specialist.", "and Dr. Mahmoud Atef, who treats jaw joint problems, decides whether a night guard, a splint or other treatment suits you.")],
  faq=[("Do you treat TMJ (jaw joint) problems?", "Yes. Dr. Mahmoud Atef, maxillofacial surgeon, treats jaw joint problems. He examines your jaw, bite and teeth first, and the treatment depends on the cause.")]),
}


def add_faq(s, items, what):
    m = re.search(r'<script type="application/ld\+json">((?:(?!</script>).)*"FAQPage".*?)</script>', s, re.S); r.must(m, f"{what}: FAQ data not found")
    d = json.loads(m[1]); node = next((n for n in d.get("@graph", [d]) if n.get("@type") == "FAQPage"), None); r.must(node, f"{what}: FAQ node not found")
    node["mainEntity"] += [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in items]
    s = s.replace(m[1], json.dumps(d, ensure_ascii=False)); r.must(s.count('<div class="faq">') == 1, f"{what}: question list not found")
    j = s.index("</div>", s.index('<div class="faq">'))
    return s[:j] + "".join(f"<details><summary>{html.escape(q, quote=False)}</summary><p>{html.escape(t, quote=False)}</p></details>" for q, t in items) + s[j:]


for page, e in EDIT.items():
    path = f"{page}.html"; s = r.read(path)
    if MARK in s: continue
    if "desc" in e:
        for k in ('name="description"', 'property="og:description"'): s = r.sub1(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{html.escape(e["desc"])}">', s, f"{path} {k}")
    for old, new in e["swap"]: r.must(old in s, f"{path}: {old[:60]} not found"); s = s.replace(old, new)
    s = add_faq(s, e["faq"], path)
    r.write(path, s.replace("</main>", MARK + "</main>", 1) if "</main>" in s else s.replace("</body>", MARK + "</body>", 1))

for pre in ("", "en/"):
    path = f"{pre}dr-mahmoud-atef.html"; s = r.read(path)
    text = "علاج مشاكل مفصل الفك" if not pre else "Treatment of jaw joint (TMJ) problems"
    if text in s: continue
    m = re.search(rf'<li><a href="{NG}\.html"[^>]*>.*?</li>', s); r.must(m, f"{path}: splint line not found")
    r.write(path, s[:m.end()] + f'<li><a href="{NG}.html#jaw-pain" style="color:var(--gold)">{text}</a>.</li>' + s[m.end():])
print("gum-and-tmj: done")

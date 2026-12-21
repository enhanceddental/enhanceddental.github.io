"""Root canal push (21 Dec). Search Console: 'اعادة حشو العصب' ~position 11.6 (retreatment page)
and 'root canal retreatment cost' only on the cost pages, which never mention retreatment.
1) Root canal price pages (AR + EN): one FAQ on what retreatment costs (no figure: priced in
   writing after exam and X-ray, as the retreatment page already says), linking the
   retreatment page; visible + FAQPage schema.
2) Retreatment page H1 names 6 October, like the other treatment pages (title already does).
3) Site-wide boilerplate still in formal Arabic (disclaimer note, 'reading sources' intro) ->
   Egyptian Arabic, same meaning.
Exact-string replacements; idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])

def faq(path, last_vis, last_json, q, vis, txt, label):
    p = root / path; s = p.read_text(encoding="utf-8")
    new_vis = "<details><summary>" + q + "</summary><p>" + vis + "</p></details>"
    new_json = "{\"@type\": \"Question\", \"name\": \"" + q + "\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"" + txt + "\"}}"
    n = 0
    for old, new in ((last_vis, last_vis + new_vis), (last_json, last_json + ", " + new_json)):
        if new in s: continue
        if old not in s: raise SystemExit(label + ": not found: " + old[:60])
        s = s.replace(old, new, 1); n += 1
    p.write_text(s, encoding="utf-8"); return n

n = 0
n += faq("root-canal-cost.html",
    "<details><summary>حشو العصب بياخد كام جلسة؟</summary><p>أحيانًا جلسة واحدة وأحيانًا أكتر، حسب عدد القنوات ووجود التهاب، والطبيب بيقولك بعد الكشف.</p></details>",
    "{\"@type\": \"Question\", \"name\": \"حشو العصب بياخد كام جلسة؟\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"أحيانًا جلسة واحدة وأحيانًا أكتر، حسب عدد القنوات ووجود التهاب، والطبيب بيقولك بعد الكشف.\"}}",
    "إعادة حشو العصب بكام؟",
    "إعادة حشو العصب سعرها مختلف عن أول حشو عصب، لأنها بتعتمد على السن وعدد القنوات وصعوبة شيل الحشو القديم. بتاخد السعر مكتوب بعد الكشف والأشعة قبل ما تبدأ. اعرف أكتر عن <a href=\"root-canal-retreatment.html\">إعادة حشو العصب</a>.",
    "إعادة حشو العصب سعرها مختلف عن أول حشو عصب، لأنها بتعتمد على السن وعدد القنوات وصعوبة شيل الحشو القديم. بتاخد السعر مكتوب بعد الكشف والأشعة قبل ما تبدأ.",
    "rc-cost AR")
n += faq("en/root-canal-cost.html",
    "<details><summary>How many visits does a root canal take?</summary><p>Sometimes one, sometimes more, depending on the number of canals and whether there is infection. Your dentist tells you after the examination.</p></details>",
    "{\"@type\": \"Question\", \"name\": \"How many visits does a root canal take?\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"Sometimes one, sometimes more, depending on the number of canals and whether there is infection. Your dentist tells you after the examination.\"}}",
    "How much does root canal retreatment cost?",
    "Retreatment is priced separately from a first root canal: it depends on the tooth, the number of canals and how hard the old filling is to remove. You get the price in writing after the examination and X-ray, before we start. More on <a href=\"root-canal-retreatment.html\">root canal retreatment</a>.",
    "Retreatment is priced separately from a first root canal: it depends on the tooth, the number of canals and how hard the old filling is to remove. You get the price in writing after the examination and X-ray, before we start.",
    "rc-cost EN")

p = root / "root-canal-retreatment.html"; s = p.read_text(encoding="utf-8")
old = "<h1 class=\"display h1\">إعادة حشو العصب: لما السن المتحشي يرجع يوجع</h1>"
new = "<h1 class=\"display h1\">إعادة حشو العصب في 6 أكتوبر: لما السن المتحشي يرجع يوجع</h1>"
if new not in s:
    if old not in s: raise SystemExit("retreatment H1 not found")
    s = s.replace(old, new); n += 1
p.write_text(s, encoding="utf-8")

BOIL = [
 ("هذه الصفحة معلومات عامة وليست بديلًا عن الكشف. وإن لم تكن متأكدًا، فاتصل بنا.", "الصفحة دي معلومات عامة ومش بديل عن الكشف. ولو مش متأكد، كلّمنا."),
 ("مصادر مستقلة (باللغة الإنجليزية) لمعلومات عامة عن العلاج. وهي ليست بديلًا عن الكشف.", "مصادر مستقلة (بالإنجليزي) لمعلومات عامة عن العلاج، ومش بديل عن الكشف."),
]
b = 0
for f in root.glob("*.html"):
    s = f.read_text(encoding="utf-8"); t = s
    for old, new in BOIL: t = t.replace(old, new)
    if t != s: f.write_text(t, encoding="utf-8"); b += 1
print(f"rc retreatment FAQ: {n} changes, boilerplate Egyptian on {b} pages")

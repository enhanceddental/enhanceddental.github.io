"""Root canal price pages (AR + EN): FAQ on the cost of a root canal plus a crown, using only
the published prices (root canal from 3,000; crown on a natural tooth 3,400 Korean / 5,400
German). Visible + FAQPage schema, appended after the retreatment FAQ. Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])

def faq(path, last_q, q, vis, txt, label):
    p = root / path; s = p.read_text(encoding="utf-8")
    if "<summary>" + q + "</summary>" in s: return 0
    i = s.find("<details><summary>" + last_q + "</summary>")
    if i < 0: raise SystemExit(label + ": visible anchor not found")
    j = s.find("</details>", i) + len("</details>")
    s = s[:j] + "<details><summary>" + q + "</summary><p>" + vis + "</p></details>" + s[j:]
    key = "{\"@type\": \"Question\", \"name\": \"" + last_q + "\""
    k = s.find(key)
    if k < 0: raise SystemExit(label + ": schema anchor not found")
    e = s.find("}}", k) + 2
    s = s[:e] + ", {\"@type\": \"Question\", \"name\": \"" + q + "\", \"acceptedAnswer\": {\"@type\": \"Answer\", \"text\": \"" + txt + "\"}}" + s[e:]
    p.write_text(s, encoding="utf-8"); return 1

ar_txt = "حشو العصب بيبدأ من 3,000 جنيه، والتاج على سن طبيعية 3,400 جنيه بخامة كورية أو 5,400 جنيه بخامة ألمانية، يعني سن محتاجة الاتنين بتبدأ من 6,400 جنيه. مش كل سن محتاجة تاج بعد حشو العصب، والضروس الخلفية غالبًا بتحتاجه، والدكتور بيقولك بعد الأشعة."
en_txt = "A root canal starts from EGP 3,000, and a crown on a natural tooth is EGP 3,400 (Korean material) or EGP 5,400 (German material), so a tooth that needs both starts from EGP 6,400. Not every root-treated tooth needs a crown; back teeth usually do, and your dentist tells you after the X-ray."
n = faq("root-canal-cost.html", "إعادة حشو العصب بكام؟", "حشو العصب مع التاج (التلبيسة) بكام؟",
        ar_txt + " الأسعار كلها في <a href=\"dental-prices.html\">قائمة الأسعار</a>.", ar_txt, "AR")
n += faq("en/root-canal-cost.html", "How much does root canal retreatment cost?", "How much is a root canal plus a crown?",
        en_txt + " All prices are on the <a href=\"dental-prices.html\">price list</a>.", en_txt, "EN")
print(f"rc crown faq: {n} added")

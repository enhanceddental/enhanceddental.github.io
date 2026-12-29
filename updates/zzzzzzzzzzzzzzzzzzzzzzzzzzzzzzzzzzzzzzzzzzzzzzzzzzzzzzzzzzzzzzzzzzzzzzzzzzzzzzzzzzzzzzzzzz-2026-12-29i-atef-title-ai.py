"""Dr. Mahmoud Atef's title made the same everywhere AI tools read it.
The pages and the Google profile call him a maxillofacial surgeon with a
master's in implantology (MSA University), as the owner said; the AI summary
file (llms.txt) and the structured data on 12 English pages still said
"Implant dentist". Only those two places change."""
import os, re, sys, json
root = sys.argv[1]
EN = "Maxillofacial surgeon · Master's in implantology, MSA University"
n_pages = 0
for dp, _, fs in os.walk(root):
    for fn in fs:
        if not fn.endswith(".html"): continue
        p = os.path.join(dp, fn)
        s = open(p, encoding="utf-8").read(); o = s
        def fix(m):
            body = m.group(2)
            try: d = json.loads(body)
            except Exception: return m.group(0)
            hit = [0]
            def walk(x):
                if isinstance(x, dict):
                    if "Mahmoud Atef" in str(x.get("name", "")) and x.get("jobTitle") == "Implant dentist":
                        x["jobTitle"] = EN; hit[0] += 1
                    for v in x.values(): walk(v)
                elif isinstance(x, list):
                    for v in x: walk(v)
            walk(d)
            if not hit[0]: return m.group(0)
            return m.group(1) + json.dumps(d, ensure_ascii=False) + m.group(3)
        s = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', fix, s, flags=re.S)
        if s != o: open(p, "w", encoding="utf-8").write(s); n_pages += 1
lp = os.path.join(root, "llms.txt")
t = open(lp, encoding="utf-8").read(); t2 = t.replace(
    "- Dr. Mahmoud Atef: Implant dentist. Teaching Staff Member",
    "- Dr. Mahmoud Atef: Maxillofacial surgeon. Teaching Staff Member")
if t2 != t: open(lp, "w", encoding="utf-8").write(t2)
print(f"Atef title: structured data on {n_pages} pages, llms.txt {'updated' if t2 != t else 'unchanged'}")

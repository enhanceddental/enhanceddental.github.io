"""Clinic structured data: list the three services that have their own pages but
were missing from availableService: night guards, gum treatment and full-mouth
rehabilitation (AR/EN). JSON-LD only; nothing visible changes."""
import os, re, json, sys
root = sys.argv[1]
ADD = [("Night Guards for Teeth Grinding", "night-guard-bruxism-6-october.html"),
       ("Gum Treatment", "gum-treatment.html"),
       ("Full-Mouth Rehabilitation", "full-mouth-rehabilitation.html")]
BLOCK = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
def fix_list(lst):
    urls = [i.get("url", "") for i in lst if isinstance(i, dict)]
    base = next((u.rsplit("/", 1)[0] for u in urls if u.endswith("/dentures.html")), None)
    if base is None: return 0
    n = 0
    for name, slug in ADD:
        u = f"{base}/{slug}"
        if u not in urls:
            lst.append({"@type": "MedicalProcedure", "name": name, "url": u}); n += 1
    return n
def walk(x):
    n = 0
    if isinstance(x, dict):
        for k, v in x.items():
            if k == "availableService" and isinstance(v, list): n += fix_list(v)
            else: n += walk(v)
    elif isinstance(x, list):
        for v in x: n += walk(v)
    return n
pages = 0
for d, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith(".html"): continue
        p = os.path.join(d, f); s = open(p, encoding="utf-8").read()
        if "availableService" not in s: continue
        changed = [0]
        def rep(m):
            try: data = json.loads(m.group(2))
            except Exception: return m.group(0)
            k = walk(data)
            if not k: return m.group(0)
            changed[0] += k
            return m.group(1) + json.dumps(data, ensure_ascii=False) + m.group(3)
        s2 = BLOCK.sub(rep, s)
        if changed[0]:
            open(p, "w", encoding="utf-8").write(s2); pages += 1
print(f"schema services added on {pages} pages")

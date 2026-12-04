#!/usr/bin/env python3
"""Link each treatment's Service schema to the dentist the page already names
("الطبيب المعالج: د. …" / "Your dentist: Dr. …"), so search and AI systems can tie
the treatment to a specialist entity (Person @ids defined site-wide). Only pages
that name exactly one known dentist are touched. Idempotent."""
import os, re, sys, json

root = sys.argv[1] if len(sys.argv) > 1 else "public"
BASE = "https://enhanceddentalclinic.com/#"
CLINIC = BASE + "clinic"
DOCS = {
    "dr-ahmed-nasser": ("أحمد ناصر", "Ahmed Nasser"),
    "dr-momen-gabr": ("مؤمن جبر", "Momen Gabr"),
    "dr-mahmoud-atef": ("محمود عاطف", "Mahmoud Atef"),
    "dr-fatma-hesham": ("فاطمة هشام", "Fatma Hesham"),
    "dr-shada-gamal": ("شذى جمال", "Shada Gamal"),
    "dr-ramy-mohamed": ("رامي محمد", "Ramy Mohamed"),
    "dr-assem-sharabash": ("عاصم شرباش", "Assem Sharabash"),
}
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)


def doctor_of(html):
    m = re.search(r"(?:الطبيب المعالج|Your dentist)\s*:\s*(?:<[^>]+>\s*)*(?:د\.|Dr\.)\s*([^<،,(]+)", html)
    if not m:
        return None
    name = m.group(1).strip()
    hits = [k for k, (ar, en) in DOCS.items() if name.startswith(ar) or name.startswith(en)]
    return hits[0] if len(hits) == 1 else None


def fix(node, doc):
    changed = False
    if isinstance(node, list):
        for x in node:
            changed |= fix(x, doc)
    elif isinstance(node, dict):
        if node.get("@type") == "Service":
            p = node.get("provider")
            ids = [x.get("@id") for x in (p if isinstance(p, list) else [p]) if isinstance(x, dict)]
            if CLINIC in ids and BASE + doc not in ids:
                node["provider"] = [{"@id": CLINIC}, {"@id": BASE + doc}]
                changed = True
        for v in node.values():
            if isinstance(v, (dict, list)):
                changed |= fix(v, doc)
    return changed


n = 0
for dp, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith(".html"):
            continue
        p = os.path.join(dp, f)
        s = open(p, encoding="utf-8").read()
        doc = doctor_of(s)
        if not doc:
            continue
        hit = [False]

        def rep(m):
            try:
                d = json.loads(m.group(2))
            except ValueError:
                return m.group(0)
            if fix(d, doc):
                hit[0] = True
                return m.group(1) + json.dumps(d, ensure_ascii=False) + m.group(3)
            return m.group(0)

        t = LD.sub(rep, s)
        if hit[0]:
            open(p, "w", encoding="utf-8").write(t)
            n += 1
print("service provider linked to dentist in", n, "files")

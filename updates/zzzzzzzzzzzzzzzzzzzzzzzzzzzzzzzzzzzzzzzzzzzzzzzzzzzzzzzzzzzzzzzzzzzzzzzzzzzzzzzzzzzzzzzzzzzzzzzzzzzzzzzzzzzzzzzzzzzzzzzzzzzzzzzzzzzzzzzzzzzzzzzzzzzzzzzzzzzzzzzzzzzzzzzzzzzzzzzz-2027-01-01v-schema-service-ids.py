#!/usr/bin/env python3
"""Structured data: every service the site references by @id now exists. Root canal, root canal
cost and scaling cost Service nodes get their own #service @id (other pages already point to the
root canal one), and the general dentistry pages (AR/EN), which other pages link to as a service,
get a Service node with provider = the clinic. Facts only from the page itself; nothing new claimed."""
import sys, re, json, pathlib
root = pathlib.Path(sys.argv[1]); SITE = "https://enhanceddentalclinic.com/"
RX = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
changed = 0
GD = ("general-dentistry.html", "en/general-dentistry.html")
for p in root.rglob("*.html"):
    rel = str(p.relative_to(root)); url = SITE + rel
    t = p.read_text(encoding="utf-8"); o = t
    def fix(m):
        j = json.loads(m.group(2)); graph = j.get("@graph") if isinstance(j, dict) else None
        nodes = graph if graph is not None else [j]
        touched = False
        for n in nodes:
            if isinstance(n, dict) and n.get("@type") == "Service" and "@id" not in n and n.get("url") == url:
                n["@id"] = url + "#service"; touched = True
        if rel in GD:
            for n in nodes:
                if isinstance(n, dict) and n.get("@type") == "MedicalWebPage" and "about" not in n:
                    n["about"] = {"@id": url + "#service"}; touched = True
        return m.group(1) + json.dumps(j, ensure_ascii=False) + m.group(3) if touched else m.group(0)
    t = RX.sub(fix, t)
    if rel in GD and f'"@id": "{url}#service", "@type"' not in t and '"@type": "Service", "@id": "' + url + '#service"' not in t:
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
        name = re.sub(r"<[^>]+>", "", h1.group(1)).strip() if h1 else "General dentistry"
        node = {"@context": "https://schema.org", "@type": "Service", "@id": url + "#service", "name": name,
                "serviceType": "General dentistry", "url": url,
                "inLanguage": "en" if rel.startswith("en/") else "ar",
                "provider": {"@id": SITE + "#clinic"}}
        t = t.replace("</head>", '<script type="application/ld+json">' + json.dumps(node, ensure_ascii=False) + "</script></head>", 1)
    if t != o:
        p.write_text(t, encoding="utf-8"); changed += 1
print(f"service @id fixes: {changed} files")

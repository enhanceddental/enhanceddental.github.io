#!/usr/bin/env python3
"""Connect clinic, dentists, services and location in the JSON-LD (AR/EN). Run by the deploy workflow after every script in updates/, whatever their names.
Structured data only: no visible text, titles or headings change. Idempotent.
Finds entities by @type/@id, so pages added by earlier scripts are picked up."""
import sys, re, json, html, pathlib

root = pathlib.Path(sys.argv[1])
SITE = "https://enhanceddentalclinic.com/"
CLINIC = SITE + "#clinic"
BLOCK = re.compile(r'(<script[^>]*application/ld\+json[^>]*>)(.*?)(</script>)', re.S)
AREAS = [{"@type": "City", "name": n} for n in ("6th of October City", "Sheikh Zayed City")]

# slug: (Arabic name, English name, dentists, names used by the clinic's service list)
SERVICES = {
    "dental-implants": ("زراعة الأسنان", "Dental Implants", ["mahmoud-atef"], ["Dental Implants"]),
    "full-mouth-dental-implants": ("زراعة الأسنان بالكامل", "Full-Mouth Dental Implants", ["mahmoud-atef", "shada-gamal"], []),
    "root-canal-treatment": ("حشو العصب وعلاج الجذور", "Root Canal Treatment", ["momen-gabr"], ["Root Canal Treatment"]),
    "root-canal-retreatment": ("إعادة حشو العصب", "Root Canal Retreatment", ["momen-gabr"], ["Root Canal Retreatment"]),
    "teeth-whitening": ("تبييض الأسنان", "Teeth Whitening", ["ahmed-nasser"], ["Teeth Whitening"]),
    "cosmetic-fillings": ("الحشوات التجميلية", "Cosmetic Fillings", ["ahmed-nasser"], ["Cosmetic Fillings"]),
    "veneers": ("الفينير", "Veneers", ["shada-gamal"], ["Veneers & Smile Design"]),
    "hollywood-smile": ("ابتسامة هوليوود", "Hollywood Smile", ["shada-gamal"], ["Hollywood Smile (Smile Design)"]),
    "dental-crowns": ("تركيبات وتيجان الأسنان", "Dental Crowns", ["shada-gamal"], ["Dental Crowns"]),
    "dental-bridges": ("كباري الأسنان", "Dental Bridges", ["shada-gamal"], ["Dental Bridges"]),
    "dentures": ("أطقم الأسنان", "Dentures", ["salah-el-din"], ["Dentures"]),
    "extractions-wisdom-teeth": ("خلع الأسنان وضرس العقل", "Extractions & Wisdom Teeth", ["mahmoud-atef"], ["Extractions & Wisdom Teeth"]),
    "wisdom-tooth-removal": ("خلع ضرس العقل", "Wisdom Tooth Removal", ["mahmoud-atef"], ["Wisdom Tooth Removal"]),
    "kids-dentistry": ("أسنان الأطفال", "Children's Dentistry", ["fatma-hesham"], ["Children's Dentistry"]),
    "orthodontics": ("تقويم الأسنان", "Orthodontics (Braces)", ["ramy-mohamed", "assem-sharabash"], ["Orthodontics (Braces)"]),
    "clear-aligners": ("التقويم الشفاف", "Clear Aligners", ["ramy-mohamed", "assem-sharabash"], ["Clear Aligners"]),
    "scaling-and-polishing": ("تنظيف الجير والتلميع", "Scaling & Polishing", [], ["Scaling & Polishing"]),
    "emergency-dental-care": ("طوارئ الأسنان", "Emergency Dental Care", [], ["Emergency Dental Care"]),
    "cosmetic-dentistry": ("تجميل الأسنان", "Cosmetic Dentistry", [], ["Cosmetic Dentistry"]),
    "general-dentistry": ("طب الأسنان العام", "General Dentistry", [], []),
    "gum-treatment": ("علاج اللثة", "Gum Treatment", [], []),
    "night-guard-bruxism-6-october": ("واقي الأسنان الليلي للجز على الأسنان", "Night Guards for Teeth Grinding",
                                      ["mahmoud-atef"], ["Night Guards for Teeth Grinding"]),
    "tmj-treatment-6-october": ("علاج مفصل الفك", "TMJ (Jaw Joint) Treatment", ["mahmoud-atef"], ["TMJ (Jaw Joint) Treatment"]),
}
SERVICES["root-canal-cost"] = ("حشو العصب وعلاج الجذور", "Root Canal Treatment", ["momen-gabr"], [])
SERVICES["scaling-cost"] = ("تنظيف الجير والتلميع", "Scaling & Polishing", [], [])
# Pages copied from another service's template: replace whatever their Service block inherited.
RESET = {"night-guard-bruxism-6-october", "tmj-treatment-6-october"}
TOPICS_AR = {"momen-gabr": ["علاج الجذور", "حشو العصب", "إعادة حشو العصب"],
             "mahmoud-atef": ["زراعة الأسنان", "زراعة العظم", "خلع ضرس العقل"]}

def nodes(o):
    if isinstance(o, dict):
        yield o
        for v in list(o.values()):
            yield from nodes(v)
    elif isinstance(o, list):
        for v in o:
            yield from nodes(v)

def types(n):
    t = n.get("@type", [])
    return [t] if isinstance(t, str) else t

def url(path):
    return SITE + path.replace("index.html", "")

def merge_refs(old, new):
    out = old if isinstance(old, list) else ([old] if old else [])
    have = {x.get("@id") for x in out if isinstance(x, dict)}
    return out + [{"@id": i} for i in new if i not in have]

# The full clinic entity on each home page is the source of truth.
full = {}
for lang, rel in (("ar", "index.html"), ("en", "en/index.html")):
    for m in BLOCK.finditer((root / rel).read_text(encoding="utf-8")):
        d = json.loads(m.group(2))
        if d.get("@id") == CLINIC:
            full[lang] = d
SHARED = ("alternateName", "geo", "openingHoursSpecification", "hasMap", "sameAs", "areaServed", "image")

changed = 0
for lang, prefix in (("ar", ""), ("en", "en/")):
    for f in sorted((root / prefix).glob("*.html")):
        rel = prefix + f.name
        slug = f.stem
        s = f.read_text(encoding="utf-8")
        found = [json.loads(m.group(2)) for m in BLOCK.finditer(s)]
        if not found:
            continue
        before = json.dumps(found, sort_keys=True)
        sid = url(rel) + "#service"
        for d in found:
            for n in nodes(d):
                if n.get("@id") == CLINIC and len(n) > 1 and {"Dentist", "MedicalClinic"} & set(types(n)):
                    for k in SHARED:
                        if k in full.get(lang, {}):
                            n.setdefault(k, full[lang][k])
                    for item in n.get("availableService", []):
                        for key, (ar, en, _, listed) in SERVICES.items():
                            page = prefix + key + ".html"
                            if item.get("name") in listed and (root / page).exists():
                                item["url"] = url(page)
                if "Person" in types(n) and lang == "ar":
                    for doc, topics in TOPICS_AR.items():
                        if n.get("@id") == SITE + "#dr-" + doc and "knowsAbout" in n:
                            n["knowsAbout"] += [t for t in topics if t not in n["knowsAbout"]]
        new = None
        if slug in SERVICES:
            ar, en, doctors, _ = SERVICES[slug]
            providers = [CLINIC] + [SITE + "#dr-" + d for d in doctors]
            svc = next((d for d in found if "Service" in types(d)), None)
            if svc is None:
                desc = re.search(r'<meta name="description" content="([^"]*)"', s)
                svc = new = {"@context": "https://schema.org", "@type": "Service",
                             "name": ar if lang == "ar" else en, "serviceType": en,
                             "url": url(rel)}
                if desc:
                    svc["description"] = html.unescape(desc.group(1))
            if slug in RESET:
                svc["name"], svc["serviceType"] = (ar if lang == "ar" else en), en
                svc.pop("provider", None)
                desc = re.search(r'<meta name="description" content="([^"]*)"', s)
                if desc:
                    svc["description"] = html.unescape(desc.group(1))
            svc.setdefault("@id", sid)
            svc["provider"] = merge_refs(svc.get("provider"), providers)
            svc.setdefault("areaServed", AREAS)
            for d in found:
                if {"MedicalWebPage", "WebPage"} & set(types(d)):
                    d.setdefault("mainEntity", {"@id": svc["@id"]})
        if new is None and json.dumps(found, sort_keys=True) == before:
            continue
        it = iter(found)
        s = BLOCK.sub(lambda m: m.group(1) + json.dumps(next(it), ensure_ascii=False).replace("</", "<\\/") + m.group(3), s)
        if new:
            s = s.replace("</head>", '<script type="application/ld+json">' +
                          json.dumps(new, ensure_ascii=False).replace("</", "<\\/") + "</script>\n</head>", 1)
        f.write_text(s, encoding="utf-8")
        changed += 1
print("entity-graph: pages changed", changed)

# Second pass, every language: each indexable page says which site and business it
# belongs to (WebSite, WebPage), and every full clinic node carries the same facts.
PAGE_TYPES = {"WebPage", "MedicalWebPage", "ProfilePage", "CollectionPage", "AboutPage", "ContactPage", "FAQPage"}
WEBSITE = {"@type": "WebSite", "@id": SITE + "#website", "url": SITE, "name": "Enhanced Dental Clinic",
           "publisher": {"@id": CLINIC}}
FACTS = SHARED + ("priceRange",)
base = full["en"]
pages = 0
for f in sorted(root.rglob("*.html")):
    s = f.read_text(encoding="utf-8")
    canon = re.search(r'<link rel="canonical" href="([^"]+)"', s)
    if not canon or re.search(r'<meta name="robots" content="[^"]*noindex', s):
        continue
    here = canon.group(1)
    if not here.startswith(SITE):
        continue
    found = [json.loads(m.group(2)) for m in BLOCK.finditer(s)]
    before = json.dumps(found, sort_keys=True)
    lang = (re.search(r'<html[^>]*\blang="([^"]+)"', s) or [None, "ar"])[1]
    for d in found:
        for n in nodes(d):
            if n.get("@id") == CLINIC and len(n) > 3 and {"Dentist", "MedicalClinic"} & set(types(n)):
                for k in FACTS:
                    src = full.get(lang, base)
                    if k in src:
                        n.setdefault(k, src[k])
    # Schema Markup Validator: Service has no inLanguage, and SurgicalProcedure is a type, not a procedureType value.
    for d in found:
        for n in nodes(d):
            spec = n.get("medicalSpecialty")
            if spec:  # an enumeration: only Dentistry is a Schema.org value; keep the rest as topics
                spec = spec if isinstance(spec, list) else [spec]
                extra = [x for x in spec if isinstance(x, str) and not x.endswith("Dentistry") or x == "Pediatric Dentistry"]
                if extra:
                    have = n.get("knowsAbout", [])
                    have = have if isinstance(have, list) else [have]
                    n["knowsAbout"] = have + [x for x in extra if x not in have]
                n["medicalSpecialty"] = "https://schema.org/Dentistry"
            if {"Article", "MedicalWebPage"} & set(types(n)):
                for k in ("datePublished", "dateModified"):  # Rich Results Test wants a time zone
                    if re.fullmatch(r"\d{4}-\d\d-\d\d", str(n.get(k, ""))):
                        n[k] += "T00:00:00+02:00"
            if "Service" in types(n):
                n.pop("inLanguage", None)
            if str(n.get("procedureType", "")).endswith("SurgicalProcedure"):
                del n["procedureType"]
    crumbs = next((d for d in found if "BreadcrumbList" in types(d)), None)
    if crumbs is not None:
        crumbs.setdefault("@id", here + "#breadcrumb")
    # An FAQPage is itself a page type but stays as it is; the page gets its own WebPage node.
    page = next((d for d in found if (PAGE_TYPES - {"FAQPage"}) & set(types(d))), None)
    new = None
    if page is None:
        title = re.search(r'<title>(.*?)</title>', s, re.S)
        desc = re.search(r'<meta name="description" content="([^"]*)"', s)
        page = new = {"@context": "https://schema.org", "@type": "WebPage", "url": here,
                      "name": html.unescape(title.group(1).strip()) if title else here}
        if desc:
            page["description"] = html.unescape(desc.group(1))
        svc = next((d for d in found if "Service" in types(d) and "@id" in d), None)
        if svc:
            page["mainEntity"] = {"@id": svc["@id"]}
    page.setdefault("@id", here + "#webpage")
    page.setdefault("url", here)
    page.setdefault("inLanguage", lang)
    page.setdefault("isPartOf", WEBSITE)
    page.setdefault("about", {"@id": CLINIC})
    if crumbs is not None:
        page.setdefault("breadcrumb", {"@id": crumbs["@id"]})
    if new is None and json.dumps(found, sort_keys=True) == before:
        continue
    it = iter(found)
    s = BLOCK.sub(lambda m: m.group(1) + json.dumps(next(it), ensure_ascii=False).replace("</", "<\\/") + m.group(3), s)
    if new:
        s = s.replace("</head>", '<script type="application/ld+json">' +
                      json.dumps(new, ensure_ascii=False).replace("</", "<\\/") + "</script>\n</head>", 1)
    f.write_text(s, encoding="utf-8")
    pages += 1
print("entity-graph: site and page nodes on", pages, "pages")

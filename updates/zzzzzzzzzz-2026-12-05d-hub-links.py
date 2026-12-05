#!/usr/bin/env python3
"""Connect the 5 Dec pages to the rest of the site (owner-approved SEO work, 5 Dec 2026). Idempotent.
1. Treatments hub (AR + EN): a "More treatments and prices" section linking the newer pages,
   and the hub's ItemList schema extended with bridges, dentures and wisdom tooth removal.
2. Footer (every page): "Patient reviews" link after the gallery link.
3. Clinic schema (every page that carries it): bridges, dentures and wisdom tooth removal in
   availableService; Dr. Salah El Din (dentures, per owner) in employee.
4. Doctors page (AR + EN): Dr. Salah El Din added (dentures; full name/degree still to confirm)."""
import json, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"
BASE = "https://enhanceddentalclinic.com/"
MARK = "<!--more-treatments-->"


def rd(p):
    return open(p, encoding="utf-8").read()


def wr(p, s):
    open(p, "w", encoding="utf-8").write(s)


def is_ar(s):
    return re.search(r'<html[^>]*lang="ar"', s) is not None


MORE = {
    "en": ("More treatments and prices", [
        ("dental-bridges.html", "Dental bridges"), ("dentures.html", "Dentures (full and partial)"),
        ("wisdom-tooth-removal.html", "Wisdom tooth removal"), ("bone-grafting-for-implants.html", "Bone grafting for implants"),
        ("root-canal-retreatment.html", "Root canal retreatment"), ("endodontist-6th-of-october.html", "Endodontist (root canal specialist)"),
        ("gum-treatment.html", "Gum treatment"), ("whitening-cost.html", "Teeth whitening cost"),
        ("dental-implant-cost.html", "Dental implant cost"), ("veneers-cost.html", "Veneers cost"),
        ("root-canal-cost.html", "Root canal cost"), ("scaling-cost.html", "Scaling cost"),
        ("patient-reviews.html", "Patient reviews")]),
    "ar": ("علاجات وأسعار تانية", [
        ("dental-bridges.html", "كوبري الأسنان"), ("dentures.html", "طقم الأسنان (كامل وجزئي)"),
        ("wisdom-tooth-removal.html", "خلع ضرس العقل"), ("bone-grafting-for-implants.html", "ترقيع العظم قبل الزراعة"),
        ("root-canal-retreatment.html", "إعادة حشو العصب"), ("endodontist-6th-of-october.html", "أخصائي علاج الجذور"),
        ("gum-treatment.html", "علاج اللثة"), ("whitening-cost.html", "سعر تبييض الأسنان"),
        ("dental-implant-cost.html", "سعر زراعة الأسنان"), ("veneers-cost.html", "سعر الفينير"),
        ("root-canal-cost.html", "سعر حشو العصب"), ("scaling-cost.html", "سعر تنظيف الجير"),
        ("patient-reviews.html", "آراء المرضى")]),
}
NEW_ITEMS = {
    "en": [("dental-bridges.html", "Dental Bridges"), ("dentures.html", "Dentures"), ("wisdom-tooth-removal.html", "Wisdom Tooth Removal")],
    "ar": [("dental-bridges.html", "كوبري الأسنان"), ("dentures.html", "طقم الأسنان"), ("wisdom-tooth-removal.html", "خلع ضرس العقل")],
}
SERVICES = ["Dental Bridges", "Dentures", "Wisdom Tooth Removal"]
SALAH = {"@type": "Person", "@id": BASE + "#dr-salah-el-din", "name": "Dr. Salah El Din", "alternateName": "د. صلاح الدين",
         "jobTitle": "Dentist (dentures)", "worksFor": {"@id": BASE + "#clinic"}}
ROW = {"en": '<div class="doc-row rv"><h3>Dr. Salah El Din<small lang="ar">د. صلاح الدين</small></h3><p>Dentures (full and partial)</p></div>',
       "ar": '<div class="doc-row rv"><h3>د. صلاح الدين<small lang="en">Dr. Salah El Din</small></h3><p>أطقم الأسنان (الكاملة والجزئية)</p></div>'}
REVIEWS_LABEL = {"en": "Patient reviews", "ar": "آراء المرضى"}


def jsonld(s, fn):
    def rep(m):
        try:
            d = json.loads(m.group(1))
        except ValueError:
            return m.group(0)
        if fn(d):
            return '<script type="application/ld+json">%s</script>' % json.dumps(d, ensure_ascii=False)
        return m.group(0)
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', rep, s, flags=re.S)


def clinic_schema(d):
    if not (isinstance(d.get("@type"), list) and "Dentist" in d["@type"]) and d.get("@type") != "Dentist":
        return False
    changed = False
    svc = d.get("availableService")
    if isinstance(svc, list):
        have = {x.get("name") for x in svc if isinstance(x, dict)}
        for n in SERVICES:
            if n not in have:
                svc.append({"@type": "MedicalProcedure", "name": n}); changed = True
    emp = d.get("employee")
    if isinstance(emp, list) and not any(isinstance(x, dict) and x.get("@id") == SALAH["@id"] for x in emp):
        emp.append(SALAH); changed = True
    return changed


n = 0
for dp, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith(".html"):
            continue
        p = os.path.join(dp, f)
        s = t = rd(p)
        lang = "ar" if is_ar(s) else "en"
        # 2. footer link
        fi = t.find('<footer')
        if fi >= 0 and 'href="patient-reviews.html">%s<' % REVIEWS_LABEL[lang] not in t[fi:]:
            foot = t[fi:]
            foot2, k = re.subn(r'(<li><a href="gallery.html">[^<]*</a></li>)',
                               lambda m: m.group(1) + '<li><a href="patient-reviews.html">%s</a></li>' % REVIEWS_LABEL[lang], foot, count=1)
            if k:
                t = t[:fi] + foot2
        # 3. clinic schema
        if '"availableService"' in t:
            t = jsonld(t, clinic_schema)
        # 1. treatments hub
        if f == "treatments.html" and MARK not in t:
            h2, links = MORE[lang]
            items = "".join('<li><a href="%s" style="color:var(--gold)">%s</a></li>' % (h, x) for h, x in links)
            block = (MARK + '<section class="section"><div class="wrap rv"><h2 class="display h2">%s</h2>'
                     '<ul style="columns:2 260px;column-gap:40px;line-height:2.1;margin-top:18px">%s</ul></div></section>' % (h2, items))
            k = t.find('<section class="section cta">')
            if k > 0:
                t = t[:k] + block + t[k:]

            def itemlist(d):
                if d.get("@type") != "CollectionPage" and d.get("@type") != "ItemList" and "mainEntity" not in d:
                    return False
                lst = d.get("mainEntity") if isinstance(d.get("mainEntity"), dict) else d
                els = lst.get("itemListElement") if isinstance(lst, dict) else None
                if not isinstance(els, list):
                    return False
                urls = {e.get("url") for e in els if isinstance(e, dict)}
                prefix = BASE + ("" if lang == "ar" else "en/")
                added = False
                for h, name in NEW_ITEMS[lang]:
                    if prefix + h not in urls:
                        els.append({"@type": "ListItem", "position": len(els) + 1, "url": prefix + h, "name": name}); added = True
                return added
            t = jsonld(t, itemlist)
        # 4. doctors page
        if f == "doctors.html" and "Salah El Din" not in t.split('<div class="doc-list">')[-1].split("</section>")[0]:
            i = t.find('<div class="doc-list">')
            j = t.find('</p></div></div></div></section>', i)
            if i > 0 and j > 0:
                t = t[:j] + '</p></div>' + ROW[lang] + t[j + len('</p></div>'):]
        if t != s:
            wr(p, t); n += 1
print("hub links / footer / schema / doctors updated in", n, "files")

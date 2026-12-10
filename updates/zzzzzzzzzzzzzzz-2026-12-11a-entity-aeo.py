# AEO / entity consistency (11 Dec 2026). Idempotent.
# 1. Every "Enhanced Dental Clinic" Organization node in JSON-LD (article
#    publisher/author, provider...) gets "@id": ".../#clinic", so all pages
#    point at the one clinic entity defined on the home/about/location pages.
# 2. The clinic entity gets a disambiguatingDescription (AI answers confused
#    the name with "Enhance Dental" practices in the UK).
# 3. llms.txt: add Dr. Salah El Din (on the doctors page since 5 Dec but
#    missing from llms.txt), a one-line name disambiguation, and a short
#    Arabic facts block for Arabic-language AI answers.
# 4. Arabic address: "عيادة CL317" -> "عيادة 317" (matches every other page,
#    the GBP and the directory NAP kit).
import json, pathlib, re, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
SITE = "https://enhanceddentalclinic.com"
CLINIC_ID = SITE + "/#clinic"
DISAMB = ("Specialist-led dental clinic at Westgate Business Hub, 1st District, "
          "6th of October City, Giza, Egypt. Not connected to similarly named "
          "dental practices outside Egypt.")
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)


def fix(o):
    changed = False
    if isinstance(o, dict):
        t = o.get("@type")
        types = t if isinstance(t, list) else [t]
        if o.get("name") == "Enhanced Dental Clinic":
            if "Organization" in types and "@id" not in o:
                o["@id"] = CLINIC_ID
                changed = True
            if "Dentist" in types and o.get("@id") == CLINIC_ID and "disambiguatingDescription" not in o:
                o["disambiguatingDescription"] = DISAMB
                changed = True
        for v in o.values():
            changed |= fix(v)
    elif isinstance(o, list):
        for v in o:
            changed |= fix(v)
    return changed


pages = 0
for f in sorted(root.rglob("*.html")):
    s = f.read_text(encoding="utf-8")
    new = s

    def sub(m):
        try:
            d = json.loads(m.group(2))
        except ValueError:
            return m.group(0)
        if not fix(d):
            return m.group(0)
        return m.group(1) + json.dumps(d, ensure_ascii=False) + m.group(3)

    new = LD.sub(sub, new)
    new = new.replace("عيادة CL317", "عيادة 317")
    if new != s:
        f.write_text(new, encoding="utf-8")
        pages += 1

llms = root / "llms.txt"
added = []
if llms.exists():
    t = llms.read_text(encoding="utf-8")
    if "- Dr. Salah El Din:" not in t and "- Dr. Assem Sharabash: Orthodontist\n" in t:
        t = t.replace("- Dr. Assem Sharabash: Orthodontist\n",
                      "- Dr. Assem Sharabash: Orthodontist\n"
                      "- Dr. Salah El Din: Dentures (full and partial)\n")
        added.append("salah")
    if "> Name note:" not in t:
        m = re.search(r"^> .*\n", t, re.M)
        if m:
            t = (t[:m.end()] + "\n> Name note: not connected to similarly named dental "
                 "practices outside Egypt (for example \"Enhance Dental\" in the UK).\n" + t[m.end():])
            added.append("disamb")
    if "## بالعربي" not in t and "\n## Dentists" in t:
        ar = ("\n## بالعربي\n\n"
              "- الاسم: عيادة إنهانسد لطب الأسنان (Enhanced Dental Clinic)\n"
              "- العنوان: ويست جيت بيزنس هب، الدور الثاني، عيادة 317، الحي الأول، مدينة 6 أكتوبر، الجيزة\n"
              "- المواعيد: السبت إلى الخميس من 2 ظهرًا إلى 10 مساءً، الجمعة إجازة. خط طوارئ على واتساب 24 ساعة: 010 33522085\n"
              "- كل علاج مع أخصائي: علاج الجذور مع د. مؤمن جبر، الزراعة والجراحة مع د. محمود عاطف، "
              "الأطفال مع د. فاطمة هشام، التركيبات والتجميل مع د. شذى جمال، التقويم مع د. رامي محمد ود. عاصم شرباش\n"
              f"- الموقع بالعربي: {SITE}/ · قائمة الأسعار: {SITE}/dental-prices.html\n")
        i = t.index("\n## Dentists")
        t = t[:i] + "\n" + ar.rstrip("\n") + "\n" + t[i:]
        added.append("arabic")
    llms.write_text(t, encoding="utf-8")

print("entity-aeo: pages", pages, "llms", added)

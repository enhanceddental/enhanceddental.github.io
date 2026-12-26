"""Dr. Ahmed, 27 Dec 2026: "You boost us organically", from his brief's topic list.
Three implant pages compete for "implant clinic in 6th of October": dental-implants becomes the clear answer, and the doctor pages and related
guides point to it with the city in the link. Korean vs Swiss now also names the Egyptian implant and compares the four systems in one table.
Root canal vs extraction covers a tooth that was already treated, or that a dentist said to extract. The guides page, the doctors' pages and
the pages near Al-Hosary and Mall of Arabia link to the new implant and root canal pages. No price changes: every figure is already published.
Idempotent; stops the build on a missing anchor."""
import sys, re, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from guide_page_lib import Release, UI, CSS, GOLD, a, table

r = Release(sys.argv[1], "implant-target", "2026-12-27")
DATE = {"": "27 ديسمبر 2026", "en/": "27 December 2026"}
CITY = {"": "زراعة الأسنان في 6 أكتوبر", "en/": "Dental implants in 6th of October"}

IMPLANTS = {
 "": dict(title=("زراعة الأسنان في 6 أكتوبر، القاهرة الكبرى | إنهانسد", "زراعة الأسنان في 6 أكتوبر | عيادة إنهانسد"),
          h1=("زراعة الأسنان", "زراعة الأسنان في 6 أكتوبر"),
          desc=("زراعة الأسنان في 6 أكتوبر والشيخ زايد مع طبيب زراعة الأسنان: أشعة وتقييم للعظم، وخطة مكتوبة بالخطوات والمدة والتكلفة، ومتابعة بعد الزراعة.",
                "عيادة زراعة أسنان في 6 أكتوبر قريبة من الشيخ زايد: د. محمود عاطف، ماجستير زراعة الأسنان، والزرعة مع التاج من 12,500 جنيه بخطة مكتوبة بعد الأشعة.")),
 "en/": dict(title=None, h1=("Dental Implants", "Dental Implants in 6th of October"),
          desc=("Dental implants in 6th of October &amp; Sheikh Zayed with an implant dentist: X-ray bone check, a written plan with steps, timeline and cost, and aftercare.",
                "Dental implant clinic in 6th of October near Sheikh Zayed: Dr. Mahmoud Atef, implant and crown from EGP 12,500, and a written plan after your X-ray.")),
}
# the doctor pages answer "who"; the treatment page answers "what, how and how much"
DOCTOR = {"": "<p>المراحل والتحميل الفوري والبدائل والمخاطر: " + a("dental-implants", CITY[""]) + "</p>",
          "en/": "<p>The stages, immediate loading, alternatives and risks: " + a("dental-implants", CITY["en/"].lower().replace("october", "October")) + "</p>"}
RELATED = ("bone-grafting-for-implants", "dental-implant-care", "do-dental-implants-hurt", "how-long-do-implants-last", "implant-vs-bridge-vs-denture", "korean-vs-swiss-implants",
           "full-mouth-dental-implants", "dental-implant-problems", "dental-implants-sheikh-zayed", "implant-dentist-6th-of-october", "dental-implant-cost", "dental-bridges", "dentures", "root-canal-vs-extraction")

KOREAN = {
 "": dict(title=("زرعة كورية أم سويسرية؟ الفرق والأسعار | إنهانسد", "زرعة كورية أم سويسرية أم مصرية؟ الفرق والسعر | إنهانسد"),
          h1=("زرعة كورية أم سويسرية؟ ما الفرق", "زرعة كورية أم سويسرية أم مصرية؟ ما الفرق"),
          before="<h2>الفرق الحقيقي بينها</h2>",
          block="<h2 id=\"compare\">مقارنة سريعة بالأسعار</h2>" + table(("الزرعة", "بلد الشركة", "الزرعة وحدها", "مع تاج زيركون ألماني"), (
              ("DUAL", "مصر", "6,000", "12,500"), ("Neobiotech IS-III", "كوريا", "11,000", "17,500"), ("ROOTT", "سويسرا", "13,000", "19,500"), ("Straumann", "سويسرا", "25,000", "31,500")))
              + "<p>الأسعار بالجنيه لسن واحدة، وتشمل الدعامة. ترقيع العظم، إن احتجت إليه، يُسعَّر منفصلًا. " + a("dental-implant-cost", "تفاصيل سعر الزراعة") + "</p>"),
 "en/": dict(title=("Korean vs Swiss Dental Implants: The Difference | Enhanced", "Korean vs Swiss vs Egyptian Dental Implants | Enhanced"), h1=None,
          before="<h2>What actually differs between them</h2>",
          block="<h2 id=\"compare\">Prices side by side</h2>" + table(("Implant", "Company from", "Implant only", "With German zirconia crown"), (
              ("DUAL", "Egypt", "6,000", "12,500"), ("Neobiotech IS-III", "South Korea", "11,000", "17,500"), ("ROOTT", "Switzerland", "13,000", "19,500"), ("Straumann", "Switzerland", "25,000", "31,500")))
              + "<p>Prices in EGP for one tooth, with the abutment included. A bone graft, if you need one, is priced separately. " + a("dental-implant-cost", "Implant prices in detail") + "</p>"),
}
NARROW = "<style>#compare+.table-wrap :is(th,td){padding:12px 5px}</style>"  # four columns have to fit a phone

EXTRACT = {
 "": dict(before="<h2>التكلفة: تنقذ السن ولا تعوّضه؟</h2>",
          block="<h2 id=\"treated-before\">السن معمول له حشو عصب قبل كده، أو قالولك لازم يتخلع؟</h2>"
          "<p>رجوع الألم بعد حشو عصب قديم مش معناه إن الخلع هو الحل الوحيد. لو السبب قناة ما اتنضفتش أو تسريب من الحشو، " + a("root-canal-retreatment", "إعادة حشو العصب") + " ممكن تنقذ السن. ولو الجذر مشروخ بالطول، الخلع غالبًا هو الحل.</p>"
          "<p>قبل ما توافق على الخلع، اسأل الدكتور:</p><ul><li>الجذر مشروخ، ولا ده احتمال لسه محتاج يتأكد؟</li><li>فاضل من السن السليم كفاية يشيل تاج؟</li><li>العظم واللثة حواليه ثابتين؟</li><li>إعادة حشو العصب تنفع في حالتي؟ ولو لأ، ليه؟</li></ul>"
          "<p>لو عايز رأي تاني، هات آخر أشعة معاك لـ " + a("endodontist-6th-of-october", "أخصائي علاج الجذور") + ". ولو عندك ورم أو ألم شديد، متأجلش العلاج علشان الرأي التاني.</p>"),
 "en/": dict(before="<h2>What each path costs</h2>",
          block="<h2 id=\"treated-before\">Already had a root canal, or told the tooth must come out?</h2>"
          "<p>Pain that returns after an old root canal doesn't mean extraction is the only answer. If the cause is a canal that was not cleaned, or a leaking filling, " + a("root-canal-retreatment", "root canal retreatment") + " may save the tooth. If the root is split lengthwise, extraction is usually the answer.</p>"
          "<p>Before you agree to an extraction, ask the dentist:</p><ul><li>Is the root cracked, or is that still a suspicion to confirm?</li><li>Is enough sound tooth left to hold a crown?</li><li>Are the bone and gum around it firm?</li><li>Would retreatment work in my case, and if not, why?</li></ul>"
          "<p>For a second opinion, bring your latest X-ray to an " + a("endodontist-6th-of-october", "endodontist") + ". If you have swelling or severe pain, don't delay treatment while you wait for one.</p>"),
}
GUIDES = {"": (("full-mouth-dental-implants", "زراعة الأسنان بالكامل: ثابت ولا متحرك؟"), ("dental-implant-problems", "مشاكل زراعة الأسنان: علامات الفشل والوقاية")),
          "en/": (("full-mouth-dental-implants", "Full-mouth implants: fixed or removable?"), ("dental-implant-problems", "Dental implant problems: warning signs"))}
ZAYED = {"": ("حشو عصب لسكان الشيخ زايد: قبل ما تتحرك", "زراعة أسنان لسكان الشيخ زايد: كام زيارة؟"),
         "en/": ("Root canal for Sheikh Zayed patients: before you set off", "Implants for Sheikh Zayed patients: how many visits?")}
ROOT = {"": "حشو العصب في 6 أكتوبر", "en/": "Root canal treatment in 6th of October"}


def swap(s, pair, what):
    """Every copy of the old text (title, share tags, structured data) becomes the new one."""
    if not pair or pair[1] in s: return s
    r.must(pair[0] in s, f"{what} not found"); return s.replace(*pair)


def dated(s, pre, path):
    s = r.sub1(r'<time datetime="[^"]*">[^<]*?\d+ \S+ 20\d\d</time>', f'<time datetime="{r.day}">{UI[pre]["updated"]}{DATE[pre]}</time>', s, path + " date") if "<time datetime" in s else s
    return re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{r.day}"', s, count=1)


for pre in ("", "en/"):
    # one clear page for "implant clinic in 6th of October"
    path = f"{pre}dental-implants.html"; e = IMPLANTS[pre]; s = r.read(path)
    s = swap(s, e["title"], path + " title"); s = swap(s, e["desc"], path + " description")
    s = swap(s, tuple(f'<h1 class="display h1">{t}' for t in e["h1"]), path + " heading"); r.write(path, dated(s, pre, path))
    for page, anchor in (("implant-dentist-6th-of-october", '<div class="prose rv">'), ("dr-mahmoud-atef", '<div class="prose rv">')):
        path = f"{pre}{page}.html"; s = r.read(path)
        if DOCTOR[pre] not in s:
            i = s.index("</ul>" if page.startswith("dr-") else "</a></p>", s.index(anchor)); i = s.index(">", i + (0 if page.startswith("dr-") else 4)) + 1
            r.write(path, s[:i] + DOCTOR[pre] + s[i:])
    for page in RELATED:  # the "read next" link names the city
        path = f"{pre}{page}.html"; s = r.read(path); head = f"<h2>{UI[pre]['nxt']}</h2><ul>"; r.must(s.count(head) == 1, f"{path}: related list not found")
        i = s.index(head); j = s.index("</ul>", i); new = re.sub(r'(<a href="dental-implants\.html"[^>]*>)[^<]*</a>', lambda m: f"{m[1]}{CITY[pre]}</a>", s[i:j])
        r.write(path, s[:i] + new + s[j:])

    path = f"{pre}korean-vs-swiss-implants.html"; e = KOREAN[pre]; s = r.read(path)
    if 'id="compare"' not in s:
        s = swap(s, e["title"], path + " title"); s = swap(s, e["h1"], path + " heading")
        r.must(s.count(e["before"]) == 1, path + " section not found"); s = s.replace(e["before"], e["block"] + e["before"]).replace("</head>", NARROW + "</head>", 1)
        r.write(path, dated(s, pre, path))
    path = f"{pre}root-canal-vs-extraction.html"; e = EXTRACT[pre]; s = r.read(path)
    if 'id="treated-before"' not in s:
        r.must(s.count(e["before"]) == 1, path + " section not found"); r.write(path, dated(s.replace(e["before"], e["block"] + e["before"]), pre, path))
    for page in ("korean-vs-swiss-implants", "root-canal-vs-extraction"):
        path = f"{pre}{page}.html"; s = r.read(path)
        for cls, css in CSS.items():
            if f'class="{cls}"' in s and f".{cls}{{" not in s: s = s.replace("</head>", css + "</head>", 1)
        r.write(path, s)

    # links to the new pages
    path = f"{pre}treatments.html"; s = r.read(path)
    m = re.search(r'<li><a href="how-long-do-implants-last\.html" ' + re.escape(GOLD) + r'>[^<]*</a></li>', s); r.must(m, path + " guide list not found")
    add = "".join(f"<li>{a(p, t)}</li>" for p, t in GUIDES[pre] if f'href="{p}.html" {GOLD}' not in s); r.write(path, s.replace(m[0], m[0] + add, 1))
    for p, t in GUIDES[pre]: r.link(pre, p, t, ["dr-mahmoud-atef"])
    r.link(pre, *GUIDES[pre][0], ["dental-implants-egypt-international-patients"])
    r.link(pre, "root-canal-sheikh-zayed", ZAYED[pre][0], ["dr-momen-gabr", "root-canal-cost"])
    r.link(pre, "dental-implants-sheikh-zayed", ZAYED[pre][1], ["dr-mahmoud-atef", "dental-implant-cost"])
    for page in ("dentist-near-al-hosary-6th-of-october", "dentist-near-mall-of-arabia-6th-of-october"):
        path = f"{pre}{page}.html"; s = r.read(path); head = f"<h2>{UI[pre]['nxt']}</h2><ul>"; r.must(s.count(head) == 1, f"{path}: related list not found")
        i = s.index(head) + len(head); j = s.index("</ul>", i)  # the menu and footer already link these, so look in the list only
        r.write(path, s[:i] + "".join(f'<li><a href="{p}.html">{t}</a></li>' for p, t in (("dental-implants", CITY[pre]), ("root-canal-treatment", ROOT[pre])) if f'href="{p}.html"' not in s[i:j]) + s[i:])
print("implant-target: one implant page leads, 2 guides strengthened, links added")

"""Search upkeep on the existing Arabic and English pages (26 Dec 2026).
1. Google had not read 13 of the 32 pages checked, most of them guides that one or two pages link to. The treatments page, which Google
   reads often, now lists every guide by topic, and the least linked guides get a link from the closest related page.
2. The Sheikh Zayed page still promised "specialists in every field" in its description; the owner's wording is a named, suitable dentist.
3. On the price list, the footer link "Scaling" opened the price list itself; it opens the scaling page again.
No prices, titles or headings change. Idempotent; stops the build on a missing anchor."""
import sys, re, pathlib

root = pathlib.Path(sys.argv[1])
GOLD = 'style="color:var(--gold)"'
MARK = "<!--guides-by-topic-->"


def must(ok, msg):
    if not ok: raise SystemExit("guide-links: " + msg)


def read(p): return (root / p).read_text(encoding="utf-8")


def write(p, s):
    if read(p) != s: (root / p).write_text(s, encoding="utf-8")


# 1a. every guide on the treatments page, by topic
TOPICS = {
 "": [
  ("التبييض", [("teeth-whitening-what-to-expect", "ماذا تتوقع في جلسة التبييض؟"), ("sensitivity-after-teeth-whitening", "الحساسية بعد التبييض"),
               ("whitening-with-crowns-fillings", "التبييض مع الحشوات والتيجان والفينير"), ("whitening-before-wedding", "التبييض قبل الزفاف: متى تحجز؟"),
               ("compare-whitening-offers", "كيف تقارن عروض التبييض؟")]),
  ("العصب والألم", [("toothache-at-night", "ألم الأسنان ليلًا"), ("does-root-canal-hurt", "هل حشو العصب مؤلم؟"), ("root-canal-vs-extraction", "حشو العصب أم خلع السن؟"),
                    ("signs-you-need-a-filling", "علامات تدل على حاجتك إلى حشو"), ("tooth-sensitivity", "أسباب حساسية الأسنان"), ("after-wisdom-tooth-removal", "تعليمات بعد خلع ضرس العقل")]),
  ("الزراعة والتركيبات والتقويم", [("implant-vs-bridge-vs-denture", "زراعة أم كوبري أم طقم؟"), ("how-long-do-implants-last", "كم تدوم زراعة الأسنان؟"),
                                  ("replace-old-crown", "متى يُستبدل التاج القديم؟"), ("clear-aligners-vs-braces", "التقويم الشفاف أم الثابت؟")]),
  ("اللثة والوقاية", [("bleeding-gums", "لماذا تنزف اللثة؟"), ("how-often-scaling", "كل كم شهر تحتاج إلى تنظيف الجير؟"), ("dental-terms", "قاموس مصطلحات الأسنان"),
                      ("how-to-choose-a-dentist-6th-of-october", "كيف تختار طبيب أسنان في 6 أكتوبر؟")]),
  ("للقادمين من خارج مصر", [("dental-care-for-visitors-to-egypt", "علاج الأسنان لزوار مصر"), ("dental-treatment-egypt-gulf-faq", "المرضى من دول الخليج"),
                            ("dental-treatment-egypt-uk-patients", "المقيمون في بريطانيا"), ("dental-implants-egypt-international-patients", "زراعة الأسنان للمرضى من الخارج")]),
 ],
 "en/": [
  ("Whitening", [("whitening-with-crowns-fillings", "Whitening with crowns, veneers or fillings"), ("whitening-or-veneers", "Whitening or veneers?"),
                 ("teeth-whitening-egypt-visitors", "Whitening for visitors to Egypt"), ("when-to-whiten-teeth-on-a-trip", "When to whiten on a trip"),
                 ("safe-teeth-whitening-abroad", "Is whitening abroad safe? 9 checks")]),
  ("Pain and root canals", [("does-root-canal-hurt", "Does a root canal hurt?"), ("root-canal-vs-extraction", "Root canal or extraction?"),
                            ("signs-you-need-a-filling", "Signs you need a filling"), ("tooth-sensitivity", "Why are my teeth sensitive?"),
                            ("after-wisdom-tooth-removal", "After wisdom tooth removal")]),
  ("Implants, crowns and braces", [("do-dental-implants-hurt", "Do dental implants hurt?"), ("korean-vs-swiss-implants", "Korean or Swiss implants?"),
                                   ("how-long-do-implants-last", "How long do implants last?"), ("dental-implant-care", "Caring for an implant"),
                                   ("replace-old-crown", "When to replace an old crown"), ("clear-aligners-vs-braces", "Clear aligners or braces?")]),
  ("Prevention and choosing", [("how-often-scaling", "How often do you need scaling?"), ("does-scaling-damage-enamel", "Does scaling damage enamel?"),
                               ("dental-terms", "Dental terms explained"), ("how-to-choose-a-dentist-6th-of-october", "How to choose a dentist in 6th of October")]),
  ("Finding us and travelling", [("english-speaking-dentist-6th-of-october", "English-speaking dentist"), ("dentist-near-mall-of-arabia-6th-of-october", "From Mall of Arabia"),
                                 ("dentist-near-al-hosary-6th-of-october", "From Al Hosary"), ("dental-treatment-egypt-uk-patients", "Patients from the UK"),
                                 ("dental-treatment-egypt-gulf-faq", "Patients from the Gulf"), ("dental-implants-egypt-international-patients", "Implants for international patients")]),
 ],
}
for pre, groups in TOPICS.items():
    page = f"{pre}treatments.html"; s = read(page)
    if MARK not in s:
        blocks = ""
        for name, items in groups:
            for slug, _ in items: must((root / f"{pre}{slug}.html").exists(), f"{pre}{slug} does not exist")
            links = "".join(f'<li><a href="{slug}.html" {GOLD}>{t}</a></li>' for slug, t in items)
            blocks += f'<div><h3 style="font-size:1.05em;margin:0 0 6px">{name}</h3><ul style="line-height:2;margin:0">{links}</ul></div>'
        grid = f'{MARK}<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:28px 40px;margin-top:32px">{blocks}</div>'
        s, n = re.subn(r'(<!--guides-hub-->(?:(?!</section>).)*?</ul>)(</div></section>)', lambda m: m[1] + grid + m[2], s, count=1, flags=re.S)
        must(n == 1, f"{page}: guides list not found"); write(page, s)

# 1b. least linked guides, from the closest related page's reading list
RELATED = {
 "teeth-whitening": [("compare-whitening-offers", "عروض تبييض الأسنان: 7 أسئلة قبل ما تحجز")],
 "teeth-whitening-what-to-expect": [("compare-whitening-offers", "عروض تبييض الأسنان: 7 أسئلة قبل ما تحجز")],
 "hollywood-smile": [("whitening-before-wedding", "تبييض الأسنان قبل الزفاف: متى تحجز؟")],
 "cosmetic-dentistry": [("whitening-before-wedding", "تبييض الأسنان قبل الزفاف: متى تحجز؟")],
 "dental-care-for-visitors-to-egypt": [("dental-treatment-egypt-uk-patients", "علاج الأسنان في مصر للمقيمين في بريطانيا")],
 "en/teeth-whitening": [("safe-teeth-whitening-abroad", "Is It Safe to Have Your Teeth Whitened Abroad? 9 Checks")],
 "en/teeth-whitening-egypt-visitors": [("safe-teeth-whitening-abroad", "Is It Safe to Have Your Teeth Whitened Abroad? 9 Checks")],
 "en/dental-care-for-visitors-to-egypt": [("dental-treatment-egypt-uk-patients", "Dental Treatment in Egypt for UK Patients")],
}
for page, items in RELATED.items():
    s = read(page + ".html"); head = "Read next" if page.startswith("en/") else "اقرأ أيضًا"
    m = re.search(rf"<h2>{head}</h2><ul>.*?</ul>", s, re.S); must(m, f"{page}: reading list not found")
    new = m[0]
    for slug, t in items:
        if f'href="{slug}.html"' not in new: new = new[:-5] + f'<li><a href="{slug}.html">{t}</a></li></ul>'
    write(page + ".html", s.replace(m[0], new))

# 2. Sheikh Zayed page: no blanket specialist promise
for page, old, new in (("dentist-sheikh-zayed.html", "أخصائيون في كل تخصص", "طبيب مناسب لكل علاج"),
                       ("en/dentist-sheikh-zayed.html", "Specialists in every field", "A named dentist for every treatment")):
    s = read(page); must(old in s or new in s, f"{page}: description not found"); write(page, s.replace(old, new))

# 3. footer link on the price lists
for page in ("dental-prices.html", "en/dental-prices.html"):
    s = read(page); i = s.rfind('<footer class="site-footer"'); must(i > 0, f"{page}: footer not found")
    foot = re.sub(r'<a href="dental-prices\.html">(تنظيف الجير|Scaling &amp; Polishing)</a>', r'<a href="scaling-and-polishing.html">\1</a>', s[i:])
    must('href="scaling-and-polishing.html"' in foot, f"{page}: scaling link not found"); write(page, s[:i] + foot)
print("guide-links: ok")

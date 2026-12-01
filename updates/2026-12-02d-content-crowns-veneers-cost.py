# Cycle 3a (2 Dec 2026): deeper, patient-useful content on dental crowns and the veneer price page,
# Arabic + English. Adds sections, FAQs (HTML + FAQPage schema),
# internal links, and refreshes "last updated" / dateModified / sitemap lastmod. Idempotent.
import pathlib, re, sys, json, html

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
MARK = "<!--c3a-->"
DATE_ISO = "2026-12-02"
DATE_AR = "2 ديسمبر 2026"
DATE_EN = "2 December 2026"

def faqs_html(items):
    return "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in items)

PAGES = {
"dental-crowns.html": {
 "lang": "ar", "faq_h2": "<h2>أسئلة بتتسأل كتير</h2>",
 "sections": """<h2>طربوش ولا فينير ولا حشو؟</h2><ul><li><strong>الحشو:</strong> لما الجزء الضايع من السنة صغير أو متوسط، وباقي السنة قوي. <a href="cosmetic-fillings.html">الحشوات التجميلية</a>.</li><li><strong>الفينير:</strong> قشرة رفيعة على الوش الأمامي بس، للأسنان الأمامية السليمة اللي محتاجة تعديل في الشكل أو اللون. <a href="veneers.html">اعرف أكتر عن الفينير</a>.</li><li><strong>الطربوش:</strong> بيغطي السنة كلها، للسنة الضعيفة أو المكسورة أو بعد حشو العصب، لأنه بيحميها من الكسر وقت المضغ.</li></ul><h2>كوبري ولا زرعة لتعويض سنة ناقصة؟</h2><p>الكوبري بيتثبت على السنتين اللي جنب الفراغ بعد تجهيزهم بطرابيش، وده بيخلص أسرع ومن غير جراحة، لكن بيحتاج نبرد أسنان ممكن تكون سليمة. <a href="dental-implants.html">الزرعة</a> بتعوض السنة من الجذر من غير ما نلمس اللي جنبها، لكنها محتاجة عضم كفاية ووقت أطول. بنشرحلك الاختيارين بعد الأشعة وبتختار وإنت فاهم.</p><h2>إزاي تحافظ على الطربوش؟</h2><ul><li>نضّف عند حافة اللثة كويس بالفرشاة والخيط، لأن التسوس بيبدأ من هنا.</li><li>ماتقزقزش اللب والتلج وماتفتحش حاجات بسنانك.</li><li>لو بتجز على سنانك بالليل، الواقي الليلي بيحمي الطربوش.</li><li>لو حسيت إنه بيتحرك أو العضة اتغيرت، تعالى بدري قبل ما السنة تحته تتأثر.</li></ul>""",
 "faqs": [("الزيركون ولا الإيماكس أحسن؟", "الاتنين خامات سيراميك ممتازة. الزيركون أقوى وغالبًا بيتفضل للضروس الخلفية والكباري، والإيماكس شفافيته أقرب للسنة الطبيعية فبيتفضل في الأسنان الأمامية. الاختيار بيعتمد على مكان السنة وعضتك."),
          ("الطربوش بيتعمل في كام زيارة؟", "غالبًا زيارتين: واحدة للتجهيز والمقاسات وتركيب طربوش مؤقت، وتانية لتجربة وتثبيت الطربوش النهائي بعد ما المعمل يجهزه."),
          ("الطربوش بيبان إنه صناعي؟", "الطرابيش السيراميك بتتعمل بدرجة لون تناسب أسنانك، فبتبان طبيعية. الطرابيش المعدن سيراميك ممكن يبان لها خط غامق عند اللثة مع الوقت.")],
},
"en/dental-crowns.html": {
 "lang": "en", "faq_h2": "<h2>Questions patients ask</h2>",
 "sections": """<h2>Crown, veneer or filling?</h2><ul><li><strong>Filling:</strong> when the missing part of the tooth is small to medium and the rest is strong. See <a href="cosmetic-fillings.html">cosmetic fillings</a>.</li><li><strong>Veneer:</strong> a thin shell on the front surface only, for healthy front teeth that need a change in shape or colour. See <a href="veneers.html">veneers</a>.</li><li><strong>Crown:</strong> covers the whole tooth, for a weak or broken tooth or after a root canal, because it protects the tooth from fracturing when you chew.</li></ul><h2>Bridge or implant to replace a missing tooth?</h2><p>A bridge is fixed to the teeth on either side of the gap after they are prepared for crowns. It&#x27;s quicker and needs no surgery, but it means shaping teeth that may be healthy. An <a href="dental-implants.html">implant</a> replaces the tooth from the root without touching its neighbours, but it needs enough bone and takes longer. We explain both options after the X-ray so you can choose with the full picture.</p><h2>How to look after a crown</h2><ul><li>Clean carefully at the gum line with a brush and floss, because decay starts there.</li><li>Don&#x27;t crack seeds or ice, or open things with your teeth.</li><li>If you grind at night, a night guard protects the crown.</li><li>If it feels loose or your bite changes, come in early before the tooth underneath is affected.</li></ul>""",
 "faqs": [("Zirconia or E.max: which is better?", "Both are excellent ceramics. Zirconia is stronger and usually preferred for back teeth and bridges; E.max is more translucent, closer to a natural tooth, so it's often preferred for front teeth. The choice depends on the tooth's position and your bite."),
          ("How many visits does a crown take?", "Usually two: one to prepare the tooth, take an impression or scan and fit a temporary crown, and a second to try in and cement the final crown once the lab has made it."),
          ("Will a crown look fake?", "Ceramic crowns are made in a shade that matches your teeth, so they look natural. Metal-ceramic crowns can show a dark line at the gum over time.")],
},
"veneers-cost.html": {
 "lang": "ar", "faq_h2": "<h2>أسئلة بتتسأل كتير</h2>",
 "sections": """<h2>محتاج كام فينير؟</h2><p>ده بيعتمد على عرض ابتسامتك واللي عايز تغيّره. لو المشكلة في سنة أو اتنين (كسر أو لون مختلف)، ممكن نعمل فينير ليهم بس ونظبط الدرجة على باقي أسنانك. لو عايز تغيير كامل في الشكل واللون، بنحسب الأسنان اللي بتبان لما تضحك، وغالبًا بتكون الأسنان الأمامية في الفك العلوي. في الاستشارة بنوريك ده قدام المراية وبنقولك العدد والتكلفة الإجمالية قبل أي خطوة.</p><h2>الخطوات والزيارات</h2><ol><li>استشارة وكشف، وتصوير الابتسامة، ونتكلم في الشكل واللون اللي تحبه.</li><li>علاج أي تسوس أو التهاب لثة أو تنظيف جير الأول.</li><li>تجربة شكل الابتسامة (موك أب) لو محتاجين، علشان تشوف النتيجة قبل ما نبدأ.</li><li>تجهيز الأسنان ومقاسات، وفينير مؤقت لو محتاج.</li><li>تجربة الفينير النهائي وتثبيته وظبط العضة، وبعدها متابعة.</li></ol><h2>إمتى الفينير مش الحل؟</h2><ul><li>لو المشكلة لون بس والأسنان سليمة، <a href="teeth-whitening.html">التبييض</a> ممكن يكفي ويكون أوفر.</li><li>لو فيه زحام أو ميل كبير في الأسنان، <a href="orthodontics.html">التقويم</a> أو <a href="clear-aligners.html">التقويم الشفاف</a> ممكن يكون أنسب الأول.</li><li>لو فيه التهاب لثة أو تسوس، لازم يتعالجوا قبل الفينير.</li></ul>""",
 "faqs": [("الفينير الكومبوزيت ولا الإيماكس؟", "الكومبوزيت بيتعمل في العيادة ومش محتاج معمل، وتكلفته غالبًا أقل، لكنه ممكن يتلون أو يتشرخ أسرع. الإيماكس (البورسلين) بيحافظ على لونه ولمعته فترة أطول. أخصائية التركيبات بتشرحلك الفرق لحالتك."),
          ("هل الفينير بيبرد السنة؟", "غالبًا بنبرد طبقة رفيعة جدًا من الوش الأمامي علشان الفينير يبان طبيعي ومايبقاش تخين. في بعض الحالات ممكن تجهيز أقل أو من غير برد، وده بيتحدد في الكشف."),
          ("أعرف السعر النهائي إمتى؟", "بعد الكشف، لما نحدد عدد الأسنان ولو محتاج علاج قبلها. بتاخد الخطة والتكلفة الإجمالية قبل ما تبدأ.")],
},
"en/veneers-cost.html": {
 "lang": "en", "faq_h2": "<h2>Frequently asked questions</h2>",
 "sections": """<h2>How many veneers do I need?</h2><p>It depends on the width of your smile and what you want to change. If the problem is one or two teeth (a chip or a different colour), we can veneer just those and match the shade to your other teeth. For a full change in shape and colour, we count the teeth that show when you smile, usually the upper front teeth. At the consultation we show you this in the mirror and give you the number of teeth and the total cost before anything starts.</p><h2>Steps and visits</h2><ol><li>Consultation and examination, smile photos, and a talk about the shape and shade you want.</li><li>Treating any decay, gum inflammation or tartar first.</li><li>A trial smile (mock-up) when needed, so you can see the result before we start.</li><li>Preparing the teeth and taking impressions, with temporary veneers if needed.</li><li>Trying in and bonding the final veneers, adjusting the bite, then a follow-up.</li></ol><h2>When veneers aren&#x27;t the answer</h2><ul><li>If the only issue is colour and the teeth are healthy, <a href="teeth-whitening.html">whitening</a> may be enough and cost less.</li><li>If teeth are very crowded or tilted, <a href="orthodontics.html">braces</a> or <a href="clear-aligners.html">clear aligners</a> may be better first.</li><li>Gum disease or decay must be treated before veneers.</li></ul>""",
 "faqs": [("Composite or E.max veneers?", "Composite is built up in the clinic without a lab and usually costs less, but it can stain or chip sooner. E.max (porcelain) keeps its colour and shine for longer. The prosthodontist explains the difference for your case."),
          ("Do veneers mean shaving my teeth?", "Usually a very thin layer is removed from the front surface so the veneer looks natural rather than bulky. Some cases allow minimal or no preparation; that's decided at the examination."),
          ("When do I get the final price?", "After the examination, once we know how many teeth and whether any treatment is needed first. You get the plan and total cost before you start.")],
},
}

touched = []
for rel, cfg in PAGES.items():
    f = root / rel
    if not f.exists():
        print("missing", rel); continue
    s = f.read_text(encoding="utf-8")
    if MARK in s:
        continue
    t = s
    h2 = cfg["faq_h2"]
    assert t.count(h2) == 1, (rel, "faq h2")
    t = t.replace(h2, MARK + cfg["sections"] + h2, 1)
    # append FAQ items to the faq block that follows
    i = t.index(h2)
    j = t.index('<div class="faq">', i)
    k = t.index("</div>", j)
    t = t[:k] + faqs_html(cfg["faqs"]) + t[k:]
    # FAQPage schema
    def add_schema(m):
        data = json.loads(m.group(1))
        if data.get("@type") == "FAQPage":
            for q, a in cfg["faqs"]:
                data["mainEntity"].append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
            return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"
        return m.group(0)
    t = re.sub(r'<script type="application/ld\+json">(.*?)</script>', add_schema, t, flags=re.S)
    # dates
    t = re.sub(r'"dateModified": "[0-9-]+"', f'"dateModified": "{DATE_ISO}"', t)
    if cfg["lang"] == "ar":
        t = re.sub(r'<time datetime="[0-9-]+">آخر تحديث: [^<]+</time>', f'<time datetime="{DATE_ISO}">آخر تحديث: {DATE_AR}</time>', t)
    else:
        t = re.sub(r'<time datetime="[0-9-]+">Last updated: [^<]+</time>', f'<time datetime="{DATE_ISO}">Last updated: {DATE_EN}</time>', t)
    f.write_text(t, encoding="utf-8")
    touched.append(rel)

sm = root / "sitemap.xml"
if sm.exists() and touched:
    s = sm.read_text(encoding="utf-8")
    for rel in touched:
        url = "https://enhanceddentalclinic.com/" + rel
        s = re.sub(r"(<loc>" + re.escape(url) + r"</loc>\s*(?:<[^l][^>]*>[^<]*</[^>]+>\s*)*?<lastmod>)[^<]+(</lastmod>)", r"\g<1>" + DATE_ISO + r"\2", s)
    sm.write_text(s, encoding="utf-8")

print(f"content c3a: {len(touched)} pages updated")

# Cycle 2a (2 Dec 2026): deeper, patient-useful content on kids dentistry, cosmetic fillings and
# extractions & wisdom teeth, Arabic + English. Adds sections, FAQs (HTML + FAQPage schema),
# internal links, and refreshes "last updated" / dateModified / sitemap lastmod. Idempotent.
import pathlib, re, sys, json, html

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
MARK = "<!--c2a-->"
DATE_ISO = "2026-12-02"
DATE_AR = "2 ديسمبر 2026"
DATE_EN = "2 December 2026"

def faqs_html(items):
    return "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in items)

PAGES = {
"kids-dentistry.html": {
 "lang": "ar", "faq_h2": "<h2>أسئلة بتتسأل كتير</h2>",
 "sections": """<h2>أول زيارة بتمشي إزاي؟</h2><ol><li>بنتعرف على الطفل الأول ونسيبه يتفرج على الكرسي والأدوات من غير ضغط.</li><li>كشف هادي على الأسنان واللثة والعضة، وأشعة بس لو محتاجينها فعلًا.</li><li>بنشرح للأهل اللي شفناه: فيه تسوس ولا لأ، ومحتاج علاج دلوقتي ولا متابعة.</li><li>نصايح للتفريش والأكل تناسب سن طفلك.</li></ol><h2>إزاي نحمي سنان طفلك من التسوس؟</h2><ul><li>فرّش سنانه مرتين في اليوم بمعجون فيه فلورايد، بكمية قد حبة الرز تحت 3 سنين وقد حبة البسلة من 3 سنين وطالع، وساعده في التفريش لحد ما يتقنه.</li><li>قلل الحلويات والعصاير بين الوجبات، وماتسيبش الطفل ينام وببرونة لبن أو عصير في بقه.</li><li>الفلورايد الموضعي وسد الشقوق (الفيشر سيلانت) في الضروس الدائمة بيقللوا التسوس، والدكتورة بتقولك لو طفلك محتاجهم.</li><li>متابعة كل 6 شهور بتكشف التسوس وهو صغير وعلاجه بسيط.</li></ul><h2>سنان اللبن مهمة ولا هتقع كده كده؟</h2><p>سنان اللبن بتساعد الطفل ياكل ويتكلم كويس، وبتحجز مكان السنان الدائمة. التسوس فيها ممكن يعمل وجع وخراج، ولو السنة اتخلعت بدري من غير حافظ مسافة، السنان اللي جنبها ممكن تميل وتسبب زحام بعدين ويحتاج <a href="orthodontics.html">تقويم</a>.</p>""",
 "faqs": [("سنان اللبن المسوسة محتاجة علاج ولا هتقع لوحدها؟", "محتاجة علاج غالبًا. السنة اللبنية ممكن تفضل في البق سنين، والتسوس فيها بيعمل وجع وممكن خراج يأثر على السنة الدائمة اللي تحتها."),
          ("طفلي عنده وجع سنان بالليل، أعمل إيه؟", "اديله مسكن مناسب لسنه ووزنه حسب تعليمات الصيدلي أو الدكتور، وماتحطش أسبرين أو أي حاجة على اللثة، وكلمنا علشان نشوفه في أقرب وقت. لو فيه ورم في الوش أو حرارة، ده محتاج كشف سريع."),
          ("إمتى طفلي يحتاج تقويم؟", "مفيش سن واحد للكل، لكن متابعة العضة من بدري بتخلينا نلاحظ أي مشكلة. لو محتاج، بنحوله لأخصائي التقويم في العيادة.")],
},
"en/kids-dentistry.html": {
 "lang": "en", "faq_h2": "<h2>Questions patients ask</h2>",
 "sections": """<h2>What happens at the first visit?</h2><ol><li>We get to know your child first and let them look at the chair and instruments with no pressure.</li><li>A gentle check of teeth, gums and bite, with X-rays only if they are genuinely needed.</li><li>We explain what we found: whether there is decay, and whether it needs treatment now or monitoring.</li><li>Brushing and diet tips suited to your child&#x27;s age.</li></ol><h2>How to protect your child&#x27;s teeth from decay</h2><ul><li>Brush twice a day with fluoride toothpaste: a smear the size of a grain of rice under 3, a pea-sized amount from 3 upwards. Help them brush until they can do it well.</li><li>Limit sweets and juice between meals, and don&#x27;t let your child fall asleep with a bottle of milk or juice.</li><li>Fluoride varnish and fissure sealants on permanent molars reduce decay; the dentist will tell you if your child needs them.</li><li>Check-ups every six months catch decay while it&#x27;s small and simple to treat.</li></ul><h2>Do baby teeth matter if they fall out anyway?</h2><p>Baby teeth help children chew and speak properly and hold space for the permanent teeth. Decay in them can cause pain and abscesses, and if a tooth is lost early without a space maintainer, neighbouring teeth can drift and cause crowding that later needs <a href="orthodontics.html">orthodontics</a>.</p>""",
 "faqs": [("Do decayed baby teeth need treatment if they'll fall out?", "Usually, yes. A baby tooth can stay in the mouth for years, and decay can cause pain and an abscess that affects the permanent tooth underneath."),
          ("My child has toothache at night. What should I do?", "Give a painkiller suitable for their age and weight as directed by a pharmacist or doctor, don't put aspirin or anything on the gum, and contact us so we can see them soon. Facial swelling or fever needs prompt attention."),
          ("When does a child need braces?", "There's no single age for everyone, but checking the bite early lets us spot problems. If treatment is needed, we refer to the clinic's orthodontist.")],
},
"cosmetic-fillings.html": {
 "lang": "ar", "faq_h2": "<h2>أسئلة بتتسأل كتير</h2>",
 "sections": """<h2>الحشو التجميلي بيتعمل إزاي؟</h2><ol><li>كشف وأحيانًا أشعة علشان نعرف عمق التسوس.</li><li>بنج موضعي لو محتاج، وبعدين إزالة التسوس بس والحفاظ على أكبر قدر من السنة.</li><li>اختيار الدرجة اللي تطابق لون سنتك.</li><li>الكومبوزيت بيتحط طبقات وكل طبقة بتتصلب بضوء خاص.</li><li>تظبيط العضة وتلميع الحشو علشان يبان طبيعي.</li></ol><h2>حشو تجميلي ولا تلبيسة ولا حشو عصب؟</h2><ul><li><strong>الحشو التجميلي:</strong> للتسوس الصغير والمتوسط والكسور البسيطة.</li><li><strong><a href="dental-crowns.html">الطربوش (التلبيسة)</a>:</strong> لما جزء كبير من السنة يكون ضايع والحشو لوحده مايستحملش المضغ.</li><li><strong><a href="root-canal-treatment.html">حشو العصب</a>:</strong> لما التسوس يوصل للعصب، وعلامته غالبًا وجع نابض أو حساسية بتفضل بعد السخن أو الساقع.</li></ul><p>وفي الأسنان الأمامية، الكومبوزيت ممكن يقفل فراغات صغيرة أو يصلح سنة مكسورة من غير ما نبرد السنة، وده جزء من <a href="cosmetic-dentistry.html">تجميل الأسنان</a>.</p><h2>بعد الحشو</h2><ul><li>تقدر تاكل عادي بعد ما البنج يروح، علشان ماتعضش خدك أو لسانك.</li><li>حساسية خفيفة من الساقع كام يوم حاجة طبيعية.</li><li>لو حسيت إن الحشو عالي أو العضة مش مظبوطة، ارجعلنا نظبطها، لأن ده ممكن يعمل وجع.</li></ul>""",
 "faqs": [("ينفع أغير الحشو الرصاص القديم بحشو أبيض؟", "أيوه، لو الحشو القديم متآكل أو حوليه تسوس، أو لو عايز شكل أحسن. بنقيّم الأول، لأن تغيير حشو سليم مش دايمًا ضروري."),
          ("الحشو التجميلي بيوجع؟", "غالبًا لأ، لأنه بيتعمل تحت بنج موضعي لو التسوس عميق. ممكن تحس بحساسية خفيفة كام يوم بعده."),
          ("ينفع أقفل الفراغ بين سناني الأمامية بالحشو؟", "في حالات كتير أيوه، بالكومبوزيت من غير برد للسنة. لو الفراغ كبير، ممكن يكون الفينير أو التقويم أنسب، وده بنقرره بعد الكشف.")],
},
"en/cosmetic-fillings.html": {
 "lang": "en", "faq_h2": "<h2>Questions patients ask</h2>",
 "sections": """<h2>How a cosmetic filling is done</h2><ol><li>An examination, and sometimes an X-ray, to see how deep the decay goes.</li><li>Local anaesthetic if needed, then removing only the decay and keeping as much healthy tooth as possible.</li><li>Choosing the shade that matches your tooth.</li><li>Composite is placed in layers, each hardened with a curing light.</li><li>Adjusting your bite and polishing so the filling looks natural.</li></ol><h2>Filling, crown or root canal?</h2><ul><li><strong>Cosmetic filling:</strong> for small to medium cavities and minor chips.</li><li><strong><a href="dental-crowns.html">Crown</a>:</strong> when a large part of the tooth is lost and a filling alone can&#x27;t take chewing forces.</li><li><strong><a href="root-canal-treatment.html">Root canal</a>:</strong> when decay reaches the nerve, often signalled by throbbing pain or sensitivity that lingers after hot or cold.</li></ul><p>On front teeth, composite can close small gaps or repair a chipped tooth without drilling it down, as part of <a href="cosmetic-dentistry.html">cosmetic dentistry</a>.</p><h2>After your filling</h2><ul><li>Eat normally once the numbness wears off, so you don&#x27;t bite your cheek or tongue.</li><li>Mild sensitivity to cold for a few days is normal.</li><li>If the filling feels high or your bite feels off, come back so we can adjust it, as this can cause pain.</li></ul>""",
 "faqs": [("Can I replace old silver (amalgam) fillings with white ones?", "Yes, if the old filling is worn or has decay around it, or you want a better look. We assess first, because replacing a sound filling isn't always necessary."),
          ("Does a cosmetic filling hurt?", "Usually not, because it's done under local anaesthetic when the cavity is deep. You may feel mild sensitivity for a few days afterwards."),
          ("Can a filling close the gap between my front teeth?", "Often, yes, with composite bonding and no drilling. If the gap is large, veneers or orthodontics may suit you better; we decide after the examination.")],
},
"extractions-wisdom-teeth.html": {
 "lang": "ar", "faq_h2": "<h2>أسئلة بتتسأل كتير</h2>",
 "sections": """<h2>إمتى ضرس العقل محتاج يتخلع؟</h2><p>مش كل ضرس عقل لازم يتخلع. لو طالع سليم ومستقيم وبتعرف تنضفه، ممكن يفضل. لكن غالبًا بننصح بالخلع لو:</p><ul><li>اللثة اللي فوقه بتلتهب وتورم أكتر من مرة.</li><li>فيه تسوس فيه أو في الضرس اللي قدامه بسبب صعوبة التنضيف.</li><li>مدفون أو مايل وبيضغط على الضرس اللي جنبه، أو فيه كيس حواليه في الأشعة.</li></ul><h2>خلع عادي ولا جراحي؟</h2><p>الخلع العادي للسنة الطالعة بالكامل، وغالبًا بيكون سريع. الخلع الجراحي للضرس المدفون أو المكسور أو المايل، وفيه فتح بسيط في اللثة وأحيانًا تقسيم الضرس، وبعدها غرز. الأشعة هي اللي بتحدد النوع، وبنقولك قبل ما نبدأ.</p><h2>بعد الخلع</h2><ul><li>اضغط على القطنة نص ساعة، وماتتمضمضش ولا تتف بقوة أول يوم.</li><li>كمادات ساقعة على الخد أول يوم بتقلل الورم.</li><li>كُل أكل طري وفاتر، وابعد عن التدخين والشفاطة كام يوم علشان الجلطة ماتتشالش.</li><li>من تاني يوم اتمضمض بمية دافية وملح بالراحة.</li><li>لو الوجع زاد بعد 2 أو 3 أيام بدل ما يقل، أو فيه نزيف مش بيقف أو حرارة، كلمنا.</li></ul><p>التفاصيل خطوة بخطوة في <a href="after-wisdom-tooth-removal.html">تعمل إيه بعد خلع ضرس العقل</a>. ولو السنة اللي اتخلعت محتاجة تعويض، اعرف أكتر عن <a href="dental-implants.html">زراعة الأسنان</a>.</p>""",
 "faqs": [("خلع ضرس العقل بيوجع؟", "الخلع نفسه بيتم تحت بنج موضعي فمش بتحس بوجع، ممكن تحس بضغط بس. بعد ما البنج يروح، الألم والورم لكام يوم طبيعي والمسكن بيساعد."),
          ("الورم بعد خلع ضرس العقل بيفضل قد إيه؟", "غالبًا بيزيد أول يومين أو تلاتة وبعدين يبدأ يقل خلال أسبوع تقريبًا، خصوصًا بعد الخلع الجراحي."),
          ("ينفع أخلع ضرس العقل وهو ملتهب؟", "أحيانًا الدكتور بيفضّل يهدّي الالتهاب الأول قبل الخلع، وأحيانًا الخلع نفسه هو العلاج. ده بيتحدد بالكشف والأشعة.")],
},
"en/extractions-wisdom-teeth.html": {
 "lang": "en", "faq_h2": "<h2>Questions patients ask</h2>",
 "sections": """<h2>When does a wisdom tooth need removing?</h2><p>Not every wisdom tooth has to come out. If it has erupted straight and healthy and you can clean it, it can often stay. We usually recommend removal if:</p><ul><li>The gum over it becomes inflamed and swollen repeatedly.</li><li>It, or the molar in front, has decay because it&#x27;s hard to clean.</li><li>It&#x27;s impacted or angled and pressing on the neighbouring tooth, or the X-ray shows a cyst around it.</li></ul><h2>Simple or surgical extraction?</h2><p>A simple extraction is for a fully erupted tooth and is usually quick. A surgical extraction is for an impacted, broken or angled tooth: a small opening in the gum, sometimes sectioning the tooth, then stitches. The X-ray decides which, and we tell you before we start.</p><h2>After your extraction</h2><ul><li>Bite on the gauze for half an hour, and don&#x27;t rinse or spit forcefully on the first day.</li><li>A cold compress on the cheek during the first day reduces swelling.</li><li>Eat soft, lukewarm food, and avoid smoking and straws for a few days so the clot isn&#x27;t dislodged.</li><li>From the second day, rinse gently with warm salt water.</li><li>If pain gets worse after 2 or 3 days instead of better, or bleeding won&#x27;t stop, or you have a fever, contact us.</li></ul><p>Step-by-step advice is in <a href="after-wisdom-tooth-removal.html">what to do after wisdom tooth removal</a>. If the extracted tooth needs replacing, read about <a href="dental-implants.html">dental implants</a>.</p>""",
 "faqs": [("Does wisdom tooth removal hurt?", "The extraction is done under local anaesthetic, so you feel pressure but not pain. Once it wears off, a few days of soreness and swelling is normal and painkillers help."),
          ("How long does swelling last after wisdom tooth removal?", "It usually peaks over the first two or three days and then settles over about a week, especially after a surgical extraction."),
          ("Can a wisdom tooth be removed while it's inflamed?", "Sometimes the dentist prefers to calm the inflammation first; sometimes removal is itself the treatment. The examination and X-ray decide.")],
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

print(f"content c2a: {len(touched)} pages updated")

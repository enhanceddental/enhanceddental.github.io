# Cycle 1b (2 Dec 2026): deeper, patient-useful content on three core treatment pages, Arabic + English:
# teeth whitening, root canal treatment, scaling & polishing. Adds sections, FAQs (HTML + FAQPage schema),
# internal links, and refreshes "last updated" / dateModified / sitemap lastmod. Idempotent.
import pathlib, re, sys, json, html

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
MARK = "<!--c1b-->"
DATE_ISO = "2026-12-02"
DATE_AR = "2 ديسمبر 2026"
DATE_EN = "2 December 2026"

def faqs_html(items):
    return "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in items)

PAGES = {
"teeth-whitening.html": {
 "lang": "ar", "faq_h2": "<h2>أسئلة بتتسأل كتير</h2>",
 "sections": """<h2>تبييض في العيادة ولا في البيت؟</h2><p>فيه أكتر من طريقة للتبييض، والفرق الأساسي في تركيز المادة ومين بيتابعك:</p><ul><li><strong>تبييض في العيادة:</strong> مادة طبية بتركيز أعلى، والدكتور بيحمي اللثة وبيتابع كل مرحلة، والفرق بيبان من نفس الجلسة.</li><li><strong>تبييض منزلي بإشراف الدكتور:</strong> قوالب متفصلة على أسنانك ومادة بتركيز أقل، والنتيجة بتيجي بالتدريج على أيام أو أسابيع.</li><li><strong>منتجات الصيدلية والسوشيال ميديا:</strong> معجون التبييض بيشيل تصبغات سطحية بس ومابيغيرش لون السنة نفسها، والفحم والخلطات المنزلية ممكن تبري المينا وتزود الحساسية.</li></ul><p>في الكشف بنشوف لون أسنانك ونوع التصبغات، وبنقولك المتوقع بصراحة قبل ما نبدأ.</p><h2>إزاي تحافظ على النتيجة؟</h2><ul><li>استخدم شفاطة مع القهوة والشاي والمشروبات الغامقة، واشطف بالمية بعدها.</li><li>اغسل سنانك مرتين في اليوم واستخدم الخيط.</li><li>نضّف الجير كل 6 شهور، لأن الجير نفسه بيمسك التصبغات. <a href="scaling-and-polishing.html">اعرف أكتر عن تنظيف الجير</a>.</li><li>التدخين من أكتر الحاجات اللي بترجّع الاصفرار بسرعة.</li></ul><p>لو لون أسنانك مش بيتحسن بالتبييض (زي بعض التصبغات الداخلية أو سنة لونها اتغير بعد حشو عصب)، ممكن يكون <a href="veneers.html">الفينير</a> أو الحشو التجميلي حل أنسب، وده بنقرره معاك بعد الكشف.</p>""",
 "faqs": [("التبييض بيوجع؟", "الجلسة نفسها مش بتوجع. بعض الناس بيحسوا بحساسية أو وخز خفيف في الأسنان أثناء الجلسة أو بعدها بيوم أو اتنين، وبيروح لوحده غالبًا."),
          ("ينفع أكرر التبييض إمتى؟", "مفيش ميعاد ثابت للكل، لأنه بيعتمد على عاداتك ولون أسنانك. التكرار الكتير من غير متابعة بيزود الحساسية، فالأحسن الدكتور يحدد إمتى تحتاج جلسة تانية."),
          ("معجون التبييض والفحم بيبيضوا الأسنان؟", "معجون التبييض بيشيل التصبغات السطحية بس ومابيغيرش لون السنة نفسها. الفحم والخلطات المنزلية خشنة وممكن تبري المينا، فمش بننصح بيها.")],
},
"en/teeth-whitening.html": {
 "lang": "en", "faq_h2": "<h2>Questions patients ask</h2>",
 "sections": """<h2>In-clinic or at-home whitening?</h2><p>There is more than one way to whiten teeth. The main differences are the strength of the gel and who supervises you:</p><ul><li><strong>In-clinic whitening:</strong> a stronger professional gel, with your gums protected and every cycle monitored by the dentist. You see a difference in the same visit.</li><li><strong>Dentist-supervised home whitening:</strong> custom trays made for your teeth and a milder gel, with results building gradually over days or weeks.</li><li><strong>Pharmacy and social-media products:</strong> whitening toothpaste only lifts surface stains and doesn&#x27;t change the tooth&#x27;s own colour. Charcoal and home remedies can wear enamel and increase sensitivity.</li></ul><p>At your check-up we look at your shade and the type of staining, and tell you honestly what to expect before we start.</p><h2>How to keep your result</h2><ul><li>Drink coffee, tea and dark drinks through a straw and rinse with water afterwards.</li><li>Brush twice a day and floss.</li><li>Have scaling every six months, because tartar itself holds stains. <a href="scaling-and-polishing.html">More about scaling and polishing</a>.</li><li>Smoking is one of the fastest ways to bring yellowing back.</li></ul><p>If your teeth don&#x27;t respond well to whitening (some internal stains, or a tooth that darkened after a root canal), <a href="veneers.html">veneers</a> or cosmetic bonding may suit you better. We decide that with you after the examination.</p>""",
 "faqs": [("Does teeth whitening hurt?", "The session itself isn't painful. Some people feel mild sensitivity or tingling during the session or for a day or two afterwards, and it usually settles on its own."),
          ("How soon can I whiten again?", "There's no fixed interval for everyone, because it depends on your habits and shade. Whitening too often without supervision increases sensitivity, so your dentist should decide when you need another session."),
          ("Do whitening toothpaste and charcoal work?", "Whitening toothpaste only removes surface stains and doesn't change the tooth's own colour. Charcoal and home remedies are abrasive and can wear enamel, so we don't recommend them.")],
},
"root-canal-treatment.html": {
 "lang": "ar", "faq_h2": "<h2>أسئلة بتتسأل كتير</h2>",
 "sections": """<h2>إمتى بنحتاج حشو عصب؟</h2><p>جوه كل سنة فيه لب (العصب والأوعية الدموية). لما التسوس يوصل له، أو السنة تتكسر أو تاخد خبطة قوية، اللب بيلتهب أو يتلوث. لو الالتهاب بسيط ممكن يهدى بحشو عادي، لكن لو بقى دائم أو حصل خراج، حشو العصب هو اللي بينقذ السنة بدل الخلع. الأشعة والكشف هما اللي بيفرقوا بين الحالتين، وده اللي بنشرحه في <a href="tooth-nerve-inflammation.html">التهاب عصب الضرس</a>.</p><h2>جلسة واحدة ولا أكتر؟</h2><p>حالات كتير بتخلص في جلسة واحدة. لكن لو فيه التهاب شديد أو صديد، أو القنوات معقدة أو مسدودة، أو السنة متعالجة قبل كده ومحتاجة إعادة علاج، ممكن نحتاج جلستين أو أكتر علشان القنوات تتنضف وتتعقم كويس. بنقولك ده من الأول بعد الأشعة.</p><h2>بعد الجلسة</h2><ul><li>ممكن تحس بألم خفيف عند العض كام يوم، والمسكن العادي غالبًا بيكفي.</li><li>ماتمضغش على السنة لحد ما يتعمل الترميم النهائي أو الطربوش.</li><li>لو حصل ورم بيزيد أو وجع شديد بعد يومين أو تلاتة، كلمنا على طول.</li><li>الضروس الخلفية غالبًا محتاجة <a href="dental-crowns.html">طربوش (تلبيسة)</a> يحميها من الكسر.</li></ul><p>لو الوجع جامد بالليل ومش قادر تستنى، اقرأ <a href="toothache-at-night.html">تعمل إيه في وجع الضرس بالليل</a>، أو كلم خط <a href="emergency-dental-care.html">طوارئ الأسنان</a>.</p>""",
 "faqs": [("ينفع أخلع السنة بدل حشو العصب؟", "ممكن، لكن السنة المخلوعة بتسيب فراغ ممكن يخلي الأسنان اللي جنبه تميل، وتعويضها بعد كده بزرعة أو كوبري بيكون أطول وأغلى. لما السنة ينفع تتنقذ، حشو العصب غالبًا هو الاختيار الأحسن."),
          ("المضاد الحيوي بيغني عن حشو العصب؟", "لأ. المضاد الحيوي ممكن يهدّي الورم أو العدوى مؤقتًا لو الدكتور شاف إنك محتاجه، لكنه مابيعالجش العصب الملتهب جوه السنة، والوجع بيرجع غالبًا."),
          ("حشو العصب بياخد قد إيه؟", "بيختلف حسب السنة وعدد القنوات. الأمامية غالبًا أسرع من الضروس، والدكتور بيقولك المدة المتوقعة بعد الأشعة.")],
},
"en/root-canal-treatment.html": {
 "lang": "en", "faq_h2": "<h2>Questions patients ask</h2>",
 "sections": """<h2>When is a root canal needed?</h2><p>Inside every tooth is the pulp (nerve and blood vessels). When decay reaches it, or a tooth cracks or takes a hard knock, the pulp becomes inflamed or infected. Mild inflammation can sometimes settle with a normal filling, but if it&#x27;s irreversible or an abscess forms, root canal treatment saves the tooth instead of extracting it. The examination and X-ray tell the two apart, as we explain in <a href="tooth-nerve-inflammation.html">tooth nerve inflammation</a>.</p><h2>One visit or more?</h2><p>Many teeth are finished in one visit. If there is severe inflammation or pus, the canals are complex or blocked, or the tooth was treated before and needs retreatment, it may take two visits or more so the canals can be properly cleaned and disinfected. We tell you at the start, after the X-ray.</p><h2>After treatment</h2><ul><li>Mild tenderness when biting for a few days is normal; ordinary painkillers usually help.</li><li>Avoid chewing on the tooth until the final filling or crown is placed.</li><li>If swelling increases or pain is severe after two or three days, contact us straight away.</li><li>Back teeth usually need a <a href="dental-crowns.html">crown</a> to protect them from fracture.</li></ul><p>If the pain is bad at night and can&#x27;t wait, read <a href="toothache-at-night.html">what to do about toothache at night</a> or call our <a href="emergency-dental-care.html">dental emergency line</a>.</p>""",
 "faqs": [("Can I just extract the tooth instead?", "You can, but an extracted tooth leaves a gap that can let neighbouring teeth drift, and replacing it later with an implant or bridge takes longer and costs more. When a tooth can be saved, a root canal is usually the better choice."),
          ("Can antibiotics replace a root canal?", "No. Antibiotics can calm swelling or spreading infection for a while if your dentist decides you need them, but they don't treat the inflamed pulp inside the tooth, and the pain usually returns."),
          ("How long does a root canal take?", "It depends on the tooth and number of canals. Front teeth are usually quicker than molars, and your dentist tells you the expected time after the X-ray.")],
},
"scaling-and-polishing.html": {
 "lang": "ar", "faq_h2": "<h2>أسئلة بتتسأل كتير</h2>",
 "sections": """<h2>الجير بيتكون إزاي؟</h2><p>البلاك طبقة لزجة من البكتيريا بتتكون على الأسنان كل يوم. لو مااتشالتش بالفرشاة والخيط، بتتكلس خلال أيام وتتحول لجير ناشف مابيتشالش بالفرشاة. الجير بيهيّج اللثة وبيعمل نزيف ورائحة، ولو اتساب ممكن يوصل لالتهاب لثة متقدم يأثر على العضم اللي ماسك الأسنان.</p><h2>تنظيف عادي ولا علاج لثة؟</h2><p>التنظيف العادي بيشيل الجير اللي فوق اللثة وجنبها، وده كفاية لمعظم الناس. لكن لو فيه جيوب عميقة حوالين الأسنان أو حركة في الأسنان أو نزيف مستمر، بنقيس الجيوب وممكن تحتاج تنظيف أعمق تحت اللثة. التفاصيل في صفحة <a href="gum-treatment.html">علاج اللثة</a>.</p><h2>بعد الجلسة</h2><ul><li>الحساسية الخفيفة من الساقع طبيعية وبتهدى خلال أيام.</li><li>كمّل التفريش مرتين في اليوم بفرشاة ناعمة، حتى لو اللثة نزفت شوية في الأول.</li><li>لو ناوي تبيّض، التنظيف الأول بيخلي النتيجة أنضف وأكثر توازن. <a href="teeth-whitening.html">اعرف أكتر عن التبييض</a>.</li></ul>""",
 "faqs": [("تنظيف الجير بيوجع؟", "غالبًا لأ. ممكن تحس بحساسية أو اهتزاز من الجهاز، خصوصًا لو الجير كتير أو اللثة ملتهبة. لو حساس زيادة قولنا ونقدر نخفف الإحساس."),
          ("هل التنظيف بيعمل فراغات بين الأسنان؟", "لأ. أحيانًا بعد التنظيف تحس بفراغات كانت موجودة أصلًا بس الجير كان مالياها. ده معناه إن اللثة بقت تقدر تتعافى."),
          ("ينفع أنظف الجير وأنا حامل؟", "أيوه، تنظيف الجير آمن في الحمل وغالبًا بيكون مهم لأن اللثة بتبقى أكثر عرضة للالتهاب. قولي للدكتور إنك حامل علشان يراعي ده.")],
},
"en/scaling-and-polishing.html": {
 "lang": "en", "faq_h2": "<h2>Questions patients ask</h2>",
 "sections": """<h2>How tartar forms</h2><p>Plaque is a sticky film of bacteria that builds up on teeth every day. If brushing and flossing don&#x27;t remove it, it hardens within days into tartar (calculus) that a toothbrush can&#x27;t shift. Tartar irritates the gums and causes bleeding and bad breath, and if left it can progress to advanced gum disease that affects the bone holding your teeth.</p><h2>Routine cleaning or gum treatment?</h2><p>A routine clean removes tartar above and around the gum line, which is enough for most people. If there are deep pockets around the teeth, loose teeth or persistent bleeding, we measure the pockets and you may need deeper cleaning below the gums. See <a href="gum-treatment.html">gum treatment</a> for details.</p><h2>After your cleaning</h2><ul><li>Mild sensitivity to cold is normal and settles within days.</li><li>Keep brushing twice a day with a soft brush, even if the gums bleed a little at first.</li><li>Planning to whiten? Cleaning first gives a cleaner, more even result. <a href="teeth-whitening.html">More about teeth whitening</a>.</li></ul>""",
 "faqs": [("Does scaling hurt?", "Usually not. You may feel sensitivity or vibration from the instrument, especially with heavy tartar or inflamed gums. If you're very sensitive, tell us and we can make it more comfortable."),
          ("Does cleaning create gaps between teeth?", "No. Sometimes after scaling you notice gaps that were already there but filled with tartar. It means your gums can now heal."),
          ("Can I have scaling during pregnancy?", "Yes. Scaling is safe in pregnancy and often important, because gums are more prone to inflammation. Tell your dentist you're pregnant so they can plan around it.")],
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

print(f"content c1b: {len(touched)} pages updated")

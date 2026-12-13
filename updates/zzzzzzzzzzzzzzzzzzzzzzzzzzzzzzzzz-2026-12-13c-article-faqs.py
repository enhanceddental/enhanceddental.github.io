#!/usr/bin/env python3
"""Add a short visible FAQ + FAQPage schema to 5 articles that had none (AR + EN).
Every answer restates what the article itself already says."""
import sys, os, json, html
pub = sys.argv[1]
BOOK_EN = ('Where can I get this done in 6th of October?',
  'At Enhanced Dental Clinic, Westgate Business Hub, 1st District, 6th of October City. Open Saturday to Thursday, 2 PM to 10 PM. Book on WhatsApp or call 010 33522085.')
BOOK_AR = ('فين أعمل ده في 6 أكتوبر؟',
  'في عيادة إنهانسد لطب الأسنان، ويست جيت بيزنس هب، الحي الأول، مدينة 6 أكتوبر. مواعيدنا من السبت إلى الخميس من 2 ظهرًا إلى 10 مساءً. احجز على واتساب أو اتصل على 010 33522085.')
FAQ = {
 'after-wisdom-tooth-removal': (
  [('What should I do on the first day after wisdom tooth removal?', 'Bite on the gauze until the bleeding stops, don\'t rinse or spit forcefully for 24 hours, don\'t use a straw or smoke, and use a cold compress on the outside of the cheek.'),
   ('What can I eat after wisdom tooth removal?', 'Soft, lukewarm or cool food for the first day or two, such as yoghurt and lukewarm soup. Chew on the other side and avoid very hot drinks on the first day.'),
   ('When should I call the dentist?', 'If bleeding doesn\'t stop with pressure, pain gets worse after day three, there is a bad smell from the socket, or you have fever, increasing swelling, or difficulty swallowing or opening your mouth.'),
   BOOK_EN],
  [('أعمل إيه أول يوم بعد خلع ضرس العقل؟', 'اضغط على القطنة حتى يتوقف النزيف، ولا تتمضمض أو تبصق بقوة في أول 24 ساعة، ولا تشرب بالماصّة ولا تدخن، واستخدم الكمادات الباردة على الخد من الخارج.'),
   ('آكل إيه بعد خلع ضرس العقل؟', 'طعام لين وفاتر أو بارد في اليوم الأول أو الثاني، مثل الزبادي والحساء الفاتر. امضغ على الجانب الآخر وتجنب المشروبات الساخنة جدًا في اليوم الأول.'),
   ('إمتى أكلم الدكتور؟', 'إذا لم يتوقف النزيف مع الضغط، أو زاد الألم بعد اليوم الثالث، أو ظهرت رائحة كريهة من مكان الخلع، أو حرارة أو تورم يزداد أو صعوبة في البلع أو فتح الفم.'),
   BOOK_AR]),
 'do-dental-implants-hurt': (
  [('Does getting a dental implant hurt?', 'Implants are placed under local anaesthetic, so the area is numb and you shouldn\'t feel pain. You may feel pressure or slight vibration.'),
   ('How long does the soreness last after an implant?', 'Mild to moderate soreness and some swelling are normal, usually most noticeable for the first two or three days, then easing.'),
   ('When should I call the dentist after an implant?', 'If pain gets worse after day three instead of better, swelling increases, you have a fever, or bleeding doesn\'t stop with pressure.'),
   BOOK_EN],
  [('هل زراعة الأسنان بتوجع؟', 'تُجرى الزراعة بتخدير موضعي، فتكون المنطقة مخدرة ولا يُفترض أن تشعر بألم. قد تشعر بضغط أو اهتزاز بسيط.'),
   ('الألم بعد الزراعة بيفضل قد إيه؟', 'من الطبيعي ألم خفيف إلى متوسط وتورم بسيط، ويكون غالبًا أوضح في أول يومين أو ثلاثة ثم يقل.'),
   ('إمتى أكلم الدكتور بعد الزراعة؟', 'إذا زاد الألم بعد اليوم الثالث بدلًا من أن يقل، أو زاد التورم، أو ظهرت حرارة، أو لم يتوقف النزيف مع الضغط.'),
   BOOK_AR]),
 'does-scaling-damage-enamel': (
  [('Does scaling damage tooth enamel?', 'No. Scaling instruments loosen and remove tartar, and enamel is much harder than tartar.'),
   ('Why do my teeth feel gappy after scaling?', 'Tartar was filling the spaces between teeth and at the gum line. Once it\'s gone the real space shows, and swollen gums settle after cleaning. The area is clean; scaling did not create a gap.'),
   ('Is sensitivity after scaling normal?', 'Mild sensitivity for a few days is possible, especially with a lot of tartar or gum recession. A sensitive-teeth toothpaste helps; if it lasts more than a week, contact the dentist.'),
   BOOK_EN],
  [('هل تنظيف الجير بيضر المينا؟', 'لا. تفكك أجهزة التنظيف الجير وتزيله، والمينا أقوى بكثير من الجير.'),
   ('ليه بحس بفراغات بين سناني بعد التنظيف؟', 'كان الجير يملأ المسافات بين الأسنان وعند اللثة، وعند إزالته تظهر المسافة الحقيقية، وتهدأ اللثة المنتفخة بعد التنظيف. المكان أصبح نظيفًا، والتنظيف لم يُحدث فراغًا.'),
   ('هل الحساسية بعد التنظيف طبيعية؟', 'قد تشعر بحساسية خفيفة لبضعة أيام، خصوصًا مع جير كثير أو انحسار في اللثة. يساعد معجون الأسنان الحساسة، وإذا استمرت أكثر من أسبوع فاتصل بالطبيب.'),
   BOOK_AR]),
 'sensitivity-after-teeth-whitening': (
  [('Why are my teeth sensitive after whitening?', 'The whitening gel passes through the enamel to lighten the layer beneath, which can make the nerve more responsive to hot and cold for a short time.'),
   ('How long does sensitivity after whitening last?', 'For most people from a few hours to a day or two. If it lasts more than a few days or is severe, contact your dentist.'),
   ('What helps sensitivity after whitening?', 'A toothpaste for sensitive teeth, avoiding very cold or very hot food and drinks for the first two days, and a soft brush without pressing hard.'),
   BOOK_EN],
  [('ليه سناني بتحس بعد التبييض؟', 'تنفذ مادة التبييض عبر المينا إلى الطبقة التي تحتها لتفتيح اللون، وقد يجعل ذلك العصب أكثر إحساسًا بالساخن والبارد لفترة قصيرة.'),
   ('الحساسية بعد التبييض بتفضل قد إيه؟', 'لدى معظم الناس من ساعات إلى يوم أو يومين. إذا استمرت أكثر من بضعة أيام أو كانت شديدة، فاتصل بالطبيب.'),
   ('إيه اللي يخفف الحساسية بعد التبييض؟', 'معجون أسنان مخصص للأسنان الحساسة، وتجنب المشروبات والأطعمة الباردة جدًا أو الساخنة جدًا في أول يومين، وفرشاة ناعمة دون ضغط.'),
   BOOK_AR]),
 'veneers-vs-lumineers': (
  [('What is the difference between veneers and Lumineers?', 'Lumineers is a brand name for an ultra-thin veneer. Ultra-thin veneers are thinner and may need less or no preparation in certain cases, while a thicker shell covers dark stains and irregularities better.'),
   ('Which veneers does Enhanced Dental Clinic place?', 'E.max and composite veneers. Thickness and preparation are decided for each case after an examination and photos.'),
   ('How do I choose between veneer types?', 'Don\'t choose by name. Ask how much your tooth will be prepared, ask to see a design or preview of the smile, and ask about care, follow-up and lifespan.'),
   BOOK_EN],
  [('إيه الفرق بين الفينير واللومينير؟', 'لومينير اسم تجاري لنوع من القشور الرقيقة جدًا. القشور الرقيقة جدًا أرق وقد تحتاج تحضيرًا أقل أو لا تحتاجه في حالات معينة، أما القشرة الأسمك فتغطي التصبغات الداكنة والتشوهات بشكل أفضل.'),
   ('عيادة إنهانسد بتعمل أنهي نوع فينير؟', 'فينير إيماكس وفينير كومبوزيت، ويُحدَّد السُمك ومقدار التحضير لكل حالة بعد الكشف والصور.'),
   ('أختار نوع الفينير إزاي؟', 'متختارش بالاسم. اسأل سنتك محتاجة تحضير قد إيه، واطلب تصميم أو محاكاة للابتسامة قبل البدء، واسأل عن العناية والمتابعة والعمر المتوقع.'),
   BOOK_AR]),
}
def visible(qs, ar):
    h = '<h2>%s</h2><div class="faq">' % ('أسئلة شائعة' if ar else 'Common questions')
    for q, a in qs:
        h += '<details><summary>%s</summary><p>%s</p></details>' % (html.escape(q, quote=False), html.escape(a, quote=False))
    return h + '</div>'
def schema(qs):
    d = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]}
    return '<script type="application/ld+json">%s</script>' % json.dumps(d, ensure_ascii=False)
for slug, (en, ar) in FAQ.items():
    for rel, qs, isar in ((slug + '.html', ar, True), ('en/' + slug + '.html', en, False)):
        p = os.path.join(pub, rel)
        if not os.path.exists(p): print('skip missing', rel); continue
        s = open(p, encoding='utf-8').read()
        if '"FAQPage"' in s: continue
        a = s.find('class="prose rv"')
        n = s.find('<p class="note">', a)
        if a < 0 or n < 0 or s.count('</head>') != 1: print('skip anchor', rel); continue
        s = s[:n] + visible(qs, isar) + s[n:]
        s = s.replace('</head>', schema(qs) + '</head>', 1)
        open(p, 'w', encoding='utf-8').write(s)
        print('faq', rel)

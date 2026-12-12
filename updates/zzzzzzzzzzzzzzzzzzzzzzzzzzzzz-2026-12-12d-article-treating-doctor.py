#!/usr/bin/env python3
"""Add a 'who treats you' line to treatment articles that name no doctor (AR + EN).
Doctor for each topic follows the treatments listed on doctors.html."""
import sys, os, re
pub = sys.argv[1]
D = {
 'momen': ('الطبيب المعالج: د. مؤمن جبر، أخصائي علاج الجذور (ماجستير ودكتوراه من جامعة عين شمس، ومدرس علاج الجذور)',
           'Who treats you: Dr. Momen Gabr, endodontist (MSc and PhD, Ain Shams University; lecturer of endodontics)'),
 'atef': ('الطبيب المعالج: د. محمود عاطف، جراح فم وأخصائي زراعة الأسنان',
          'Who treats you: Dr. Mahmoud Atef, oral surgeon &amp; implantologist'),
 'shada': ('الطبيبة المعالجة: د. شذى جمال، أخصائية التركيبات وتجميل الأسنان',
           'Who treats you: Dr. Shada Gamal, prosthodontist &amp; aesthetic specialist'),
 'nasser': ('الطبيب المعالج: د. أحمد ناصر، طبيب أسنان ترميمي',
            'Who treats you: Dr. Ahmed Nasser, restorative dentist'),
 'ortho': ('الأطباء المعالجون: د. رامي محمد ود. عاصم شرباش، أخصائيا تقويم الأسنان',
           'Who treats you: Dr. Ramy Mohamed and Dr. Assem Sharabash, orthodontists'),
}
PAGES = {
 'momen': ['root-canal-cost', 'root-canal-retreatment', 'root-canal-vs-extraction', 'tooth-nerve-inflammation'],
 'atef': ['dental-implant-cost', 'do-dental-implants-hurt', 'after-wisdom-tooth-removal', 'wisdom-tooth-removal'],
 'shada': ['veneers-cost', 'veneers-vs-crowns', 'veneers-vs-lumineers', 'replace-old-crown', 'fixed-vs-removable-hollywood-smile'],
 'nasser': ['whitening-cost', 'sensitivity-after-teeth-whitening', 'how-often-scaling', 'does-scaling-damage-enamel', 'scaling-cost', 'bleeding-gums', 'tooth-sensitivity'],
 'ortho': ['clear-aligners-vs-braces'],
}
NAMES = ['مؤمن جبر', 'محمود عاطف', 'شذى جمال', 'أحمد ناصر', 'رامي محمد', 'عاصم شرباش', 'صلاح الدين',
         'Momen Gabr', 'Mahmoud Atef', 'Shada Gamal', 'Ahmed Nasser', 'Ramy Mohamed', 'Assem Sharabash', 'Salah El Din', 'Fatma Hesham', 'فاطمة هشام']
ANCHOR = '<div class="wrap detail"><div class="prose rv">'
LINE = '<p><a href="doctors.html" style="color:var(--gold)">%s</a></p>'
for doc, slugs in PAGES.items():
    for slug in slugs:
        for rel, text in ((slug + '.html', D[doc][0]), ('en/' + slug + '.html', D[doc][1])):
            p = os.path.join(pub, rel)
            if not os.path.exists(p):
                print('skip missing', rel); continue
            s = open(p, encoding='utf-8').read()
            line = LINE % text
            if line in s: continue
            body = s.split('</head>', 1)[-1]
            body = re.sub(r'<script.*?</script>', '', body, flags=re.S)
            if any(n in body for n in NAMES):
                print('skip has doctor', rel); continue
            if s.count(ANCHOR) < 1:
                print('skip no anchor', rel); continue
            s = s.replace(ANCHOR, ANCHOR + line, 1)
            open(p, 'w', encoding='utf-8').write(s)
            print('doctor', rel)

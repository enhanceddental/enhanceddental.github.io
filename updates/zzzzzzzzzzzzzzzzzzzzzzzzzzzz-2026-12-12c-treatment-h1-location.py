#!/usr/bin/env python3
"""Name 6th of October in the H1 of each core treatment page (AR + EN). No prices."""
import sys, os
pub = sys.argv[1]
A = ' في 6 أكتوبر'
E = ' in 6th of October'
ar = {
 'teeth-whitening.html': ('تبييض الأسنان', 'تبييض الأسنان'+A),
 'root-canal-treatment.html': ('حشو العصب', 'حشو العصب'+A),
 'cosmetic-fillings.html': ('الحشوات التجميلية', 'الحشوات التجميلية'+A),
 'dental-crowns.html': ('تلبيس الأسنان (التيجان)', 'تلبيس الأسنان (التيجان)'+A),
 'veneers.html': ('الفينير وتصميم الابتسامة', 'الفينير وتصميم الابتسامة'+A),
 'dental-implants.html': ('زراعة الأسنان', 'زراعة الأسنان'+A),
 'orthodontics.html': ('تقويم الأسنان', 'تقويم الأسنان'+A),
 'clear-aligners.html': ('التقويم الشفاف', 'التقويم الشفاف'+A),
 'scaling-and-polishing.html': ('تنظيف الجير', 'تنظيف الجير'+A),
 'gum-treatment.html': ('علاج اللثة والتهاب اللثة', 'علاج اللثة والتهاب اللثة'+A),
 'hollywood-smile.html': ('ابتسامة هوليود (تصميم الابتسامة)', 'ابتسامة هوليود'+A),
 'extractions-wisdom-teeth.html': ('خلع الأسنان وضروس العقل', 'خلع الأسنان وضروس العقل'+A),
 'wisdom-tooth-removal.html': ('خلع ضرس العقل', 'خلع ضرس العقل'+A),
 'dentures.html': ('طقم الأسنان: كامل وجزئي', 'طقم الأسنان الكامل والجزئي'+A),
 'general-dentistry.html': ('طب الأسنان العام', 'طب الأسنان العام'+A),
 'cosmetic-dentistry.html': ('تجميل الأسنان', 'تجميل الأسنان'+A),
 'endodontist-6th-of-october.html': ('أخصائي علاج جذور', 'أخصائي علاج جذور'+A),
}
en = {
 'teeth-whitening.html': ('Teeth Whitening', 'Teeth Whitening'+E),
 'root-canal-treatment.html': ('Root Canal Treatment', 'Root Canal Treatment'+E),
 'cosmetic-fillings.html': ('Cosmetic Fillings', 'Cosmetic Fillings'+E),
 'dental-crowns.html': ('Dental Crowns', 'Dental Crowns'+E),
 'veneers.html': ('Veneers &amp; Smile Design', 'Veneers &amp; Smile Design'+E),
 'dental-implants.html': ('Dental Implants', 'Dental Implants'+E),
 'orthodontics.html': ('Orthodontics (Braces)', 'Braces &amp; Orthodontics'+E),
 'clear-aligners.html': ('Clear Aligners', 'Clear Aligners'+E),
 'scaling-and-polishing.html': ('Scaling &amp; Polishing', 'Scaling &amp; Polishing'+E),
 'gum-treatment.html': ('Gum Treatment &amp; Gum Disease', 'Gum Disease Treatment'+E),
 'hollywood-smile.html': ('Hollywood Smile (Smile Design)', 'Hollywood Smile'+E),
 'extractions-wisdom-teeth.html': ('Extractions &amp; Wisdom Teeth', 'Tooth Extraction &amp; Wisdom Teeth'+E),
 'wisdom-tooth-removal.html': ('Wisdom Tooth Removal', 'Wisdom Tooth Removal'+E),
 'dentures.html': ('Dentures: Full and Partial', 'Full and Partial Dentures'+E),
 'general-dentistry.html': ('General Dentistry', 'General Dentistry'+E),
 'cosmetic-dentistry.html': ('Cosmetic Dentistry', 'Cosmetic Dentistry'+E),
 'endodontist-6th-of-october.html': ('Endodontist: Specialist Root Canal Care', 'Endodontist'+E+': Specialist Root Canal Care'),
 'emergency-dental-care.html': ('Emergency Dental Care', 'Emergency Dentist'+E+' &amp; Sheikh Zayed'),
}
H = '<h1 class="display h1">%s</h1>'
def run(rel, old, new):
    p = os.path.join(pub, rel)
    if not os.path.exists(p):
        print('skip missing', rel); return
    s = open(p, encoding='utf-8').read()
    o, n = H % old, H % new
    if n in s: return
    if s.count(o) != 1:
        print('skip count', rel, s.count(o)); return
    open(p, 'w', encoding='utf-8').write(s.replace(o, n))
    print('h1', rel)
for k,(o,n) in ar.items(): run(k,o,n)
for k,(o,n) in en.items(): run('en/'+k,o,n)

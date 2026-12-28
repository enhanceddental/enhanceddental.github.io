"""Service pages: name 6th of October in the main heading (AR/EN), as the implant
and root canal pages already do. Headings only; titles, prices and text unchanged.
No price in any heading. Pages other work is redrafting (emergency, children's,
retreatment, bridges, Gulf) are left alone."""
import os, re, sys
root = sys.argv[1]
AR = {
 "teeth-whitening": ("تبييض الأسنان", "تبييض الأسنان في 6 أكتوبر"),
 "veneers": ("فينير الأسنان وتصميم الابتسامة", "فينير الأسنان وتصميم الابتسامة في 6 أكتوبر"),
 "hollywood-smile": ("ابتسامة هوليود", "ابتسامة هوليود في 6 أكتوبر"),
 "cosmetic-fillings": ("حشو الأسنان", "حشو الأسنان التجميلي في 6 أكتوبر"),
 "orthodontics": ("تقويم الأسنان", "تقويم الأسنان في 6 أكتوبر"),
 "clear-aligners": ("التقويم الشفاف", "التقويم الشفاف في 6 أكتوبر"),
 "scaling-and-polishing": ("تنظيف الجير", "تنظيف الأسنان والجير في 6 أكتوبر"),
 "gum-treatment": ("علاج اللثة والتهاب اللثة", "علاج اللثة والتهاب اللثة في 6 أكتوبر"),
 "wisdom-tooth-removal": ("خلع ضرس العقل", "خلع ضرس العقل في 6 أكتوبر"),
 "extractions-wisdom-teeth": ("خلع الأسنان وضروس العقل", "خلع الأسنان وضروس العقل في 6 أكتوبر"),
 "dentures": ("طقم الأسنان الكامل والجزئي", "طقم الأسنان الكامل والجزئي في 6 أكتوبر"),
 "dental-crowns": ("تلبيس الأسنان (التيجان)", "طربوش زيركون وتلبيس الأسنان في 6 أكتوبر"),
 "cosmetic-dentistry": ("تجميل الأسنان", "تجميل الأسنان في 6 أكتوبر"),
 "general-dentistry": ("طب الأسنان العام", "طب الأسنان العام في 6 أكتوبر"),
}
EN = {
 "teeth-whitening": ("Teeth Whitening", "Teeth Whitening in 6th of October"),
 "veneers": ("Veneers &amp; Smile Design", "Veneers &amp; Smile Design in 6th of October"),
 "hollywood-smile": ("Hollywood Smile", "Hollywood Smile in 6th of October"),
 "cosmetic-fillings": ("Tooth Fillings", "Tooth Fillings in 6th of October"),
 "orthodontics": ("Braces &amp; Orthodontics", "Braces &amp; Orthodontics in 6th of October"),
 "clear-aligners": ("Clear Aligners", "Clear Aligners in 6th of October"),
 "scaling-and-polishing": ("Scaling &amp; Polishing", "Scaling &amp; Polishing in 6th of October"),
 "gum-treatment": ("Gum Disease Treatment", "Gum Disease Treatment in 6th of October"),
 "wisdom-tooth-removal": ("Wisdom Tooth Removal", "Wisdom Tooth Removal in 6th of October"),
 "extractions-wisdom-teeth": ("Tooth Extraction &amp; Wisdom Teeth", "Tooth Extraction &amp; Wisdom Teeth in 6th of October"),
 "dentures": ("Full and Partial Dentures", "Full and Partial Dentures in 6th of October"),
 "dental-crowns": ("Dental Crowns", "Zirconia Dental Crowns in 6th of October"),
 "cosmetic-dentistry": ("Cosmetic Dentistry", "Cosmetic Dentistry in 6th of October"),
 "general-dentistry": ("General Dentistry", "General Dentistry in 6th of October"),
}
n = 0
for pre, table in (("", AR), ("en/", EN)):
    for slug, (old, new) in table.items():
        p = os.path.join(root, pre + slug + ".html")
        if not os.path.exists(p):
            print("skip missing", pre + slug); continue
        s = open(p, encoding="utf-8").read()
        rx = re.compile(r'(<h1 class="display h1">)' + re.escape(old) + r'(</h1>)')
        if len(rx.findall(s)) != 1:
            print("skip (heading changed)", pre + slug); continue
        s = rx.sub(lambda m: m.group(1) + new + m.group(2), s)
        open(p, "w", encoding="utf-8").write(s); n += 1
print(f"service headings with 6th of October: {n} pages")

import sys, os
root = sys.argv[1]
p = os.path.join(root, "llms.txt")
ANCH = "- الموقع بالعربي: https://enhanceddentalclinic.com/ · قائمة الأسعار: https://enhanceddentalclinic.com/dental-prices.html"
B = "https://enhanceddentalclinic.com/"
ADD = "\n".join([
 "", "",
 "### صفحات العلاج بالعربي",
 f"- زراعة الأسنان في 6 أكتوبر (د. محمود عاطف): {B}dental-implants.html · سعر الزراعة: {B}dental-implant-cost.html · زرعة كورية ولا سويسرية: {B}korean-vs-swiss-implants.html",
 f"- حشو العصب في 6 أكتوبر (د. مؤمن جبر، أخصائي علاج جذور): {B}root-canal-treatment.html · سعر حشو العصب: {B}root-canal-cost.html · إعادة حشو العصب: {B}root-canal-retreatment.html · أخصائي علاج الجذور: {B}endodontist-6th-of-october.html",
 f"- طوارئ الأسنان: {B}emergency-dental-care.html",
 f"- عيادة أسنان في 6 أكتوبر: {B}dentist-6th-of-october.html · من الشيخ زايد: {B}dentist-sheikh-zayed.html · الأطباء: {B}doctors.html",
])
MARK = "### صفحات العلاج بالعربي"
s = open(p, encoding="utf-8").read()
if MARK in s: print("llms arabic pages: already")
elif ANCH in s:
    s = s.replace(ANCH, ANCH + ADD, 1); open(p, "w", encoding="utf-8").write(s); print("llms arabic pages: added")
else: print("llms arabic pages: anchor not found")

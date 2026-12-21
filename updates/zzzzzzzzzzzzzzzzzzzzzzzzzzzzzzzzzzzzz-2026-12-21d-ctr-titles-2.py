import sys, os
root = sys.argv[1]
R = {
 "emergency-dental-care.html": [
  ("طوارئ أسنان في 6 أكتوبر | إنهانسد", "طوارئ أسنان في 6 أكتوبر: ألم ضرس أو سن مكسورة؟ | إنهانسد"),
 ],
 "kids-dentistry.html": [
  ("دكتور أسنان أطفال في 6 أكتوبر | زيارات هادئة – إنهانسد", "دكتور أسنان أطفال في 6 أكتوبر: د. فاطمة هشام | إنهانسد"),
  ("طبيبة أسنان أطفال في 6 أكتوبر: كشف دوري، وحشو الأسنان اللبنية وعلاجها، ووقاية، مع د. فاطمة هشام في عيادة إنهانسد. زيارة أولى هادئة دون استعجال.",
   "دكتورة أسنان أطفال في 6 أكتوبر: د. فاطمة هشام في عيادة إنهانسد. كشف دوري، حشو وعلاج الأسنان اللبنية، ووقاية، وأول زيارة هادية من غير استعجال."),
 ],
}
done = already = 0
for f, pairs in R.items():
    p = os.path.join(root, f)
    if not os.path.exists(p): continue
    s = open(p, encoding="utf-8").read(); o = s
    for old, new in pairs:
        if new in s: already += 1
        elif old in s: s = s.replace(old, new); done += 1
    if s != o: open(p, "w", encoding="utf-8").write(s)
print(f"ctr titles 2: {done} replaced, {already} already")

"""Search Console (28 days to 21 Dec): pages near page one with impressions and no clicks.
Search titles and descriptions rewritten to match what people type and say what they get;
H1s untouched (no prices in headings), no new claims, facts as already on each page.
- en/root-canal-cost.html: 'root canal pricing' pos 7.9 (132 impr), 'root canal cost' 15.7
- en/tooth-sensitivity.html: 'sensitive teeth' pos 9.1
- dental-bridges.html: 'كوبري اسنان' pos 9.4
- dental-prices.html: 'اسعار علاج الاسنان' pos 14.3
Each old string is replaced everywhere it appears in that file (title, og/twitter tags,
schema name). Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
JOBS = {
"en/root-canal-cost.html": [
 ("Root Canal Cost in Egypt (2026): From EGP 3,000 | Enhanced",
  "Root Canal Pricing in Egypt 2026: From EGP 3,000 | Enhanced"),
 ("Root canal in Egypt at Enhanced, 6th of October, from EGP 3,000. What changes the price: the tooth, number of canals, retreatment and a crown afterwards.",
  "Root canal pricing at Enhanced, 6th of October, Egypt: from EGP 3,000 with an endodontist. What changes the cost, visits, and a written price after X-ray."),
],
"en/tooth-sensitivity.html": [
 ("Sensitive Teeth: Causes, Home Care and Treatment | Enhanced",
  "Sensitive Teeth: Causes, Relief and When to Worry | Enhanced"),
 ("Sharp pain with cold or sweet? The common causes of sensitive teeth, what helps at home, when it signals a problem, and how we treat it in 6th of October.",
  "Teeth hurt with cold or sweet? Why teeth get sensitive, what eases it at home, the signs it needs a dentist, and how we treat it in 6th of October, Egypt."),
],
"dental-bridges.html": [
 ("كوبري الأسنان في 6 أكتوبر: مين يناسبه وخطوات تركيبه | إنهانسد",
  "كوبري الأسنان في 6 أكتوبر: مين يناسبه وكوبري ولا زرعة؟ | إنهانسد"),
 ("كوبري الأسنان بيعوض السنة المفقودة بسنة صناعية مثبتة على طرابيش على السنتين اللي جنبها. في 6 أكتوبر: الكشف مع الأشعة بـ 500 جنيه، وبعده خطة وسعر مكتوبين.",
  "كوبري الأسنان بيعوّض السنة المفقودة بسنة ثابتة على طرابيش على السنتين اللي جنبها. مين يناسبه، خطواته، وكوبري ولا زرعة. الكشف بالأشعة 500 جنيه في 6 أكتوبر."),
],
"dental-prices.html": [
 ("أسعار علاج الأسنان في 6 أكتوبر (2026) | عيادة إنهانسد",
  "أسعار علاج الأسنان 2026 في 6 أكتوبر: القائمة كاملة | إنهانسد"),
 ("أسعار عيادة إنهانسد لطب الأسنان في 6 أكتوبر: كشف بالأشعة 500، وتنظيف جير 700–1,000، وحشو عصب من 3,000، وفينير 5,000 للسن، وزراعة من 6,000 جنيه.",
  "قائمة أسعار علاج الأسنان في 6 أكتوبر بعيادة إنهانسد: كشف بالأشعة 500، تنظيف جير 700–1,000، حشو عصب من 3,000، فينير 5,000 للسن، وزراعة من 6,000 جنيه."),
],
}
done = already = 0
for f, R in JOBS.items():
    p = root / f; s = p.read_text(encoding="utf-8")
    for old, new in R:
        if new in s and old not in s: already += 1
        elif old in s: s = s.replace(old, new); done += 1
        else: raise SystemExit(f"ctr titles: not found in {f}: " + old[:60])
    p.write_text(s, encoding="utf-8")
print(f"ctr titles: {done} replaced, {already} already")

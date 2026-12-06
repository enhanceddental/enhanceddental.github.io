# Idempotent patch (6 Dec 2026, owner-approved: "subtle and elegant, match the paragraph").
# 1) Homepage hero paragraph (AR + EN): one short clause so the homepage clearly answers
#    "دكتور اسنان 6 اكتوبر" / "dentist 6th of October". Same tone, same <p class="lead">,
#    no new elements, no design change.
# 2) Price pages: search-result descriptions only (meta/og), so they also match national
#    searches like "سعر حشو العصب في مصر" (seen in Search Console, positions 50-90).
#    No market prices are claimed: only that prices vary in Egypt, plus the clinic's own prices.
# Rollback: delete this file and redeploy.
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
EDITS = {
    "index.html": [
        ("عيادة أسنان هادية في 6 أكتوبر، في ويست جيت بيزنس هب. استشارة من غير استعجال،",
         "عيادة أسنان هادية في 6 أكتوبر، في ويست جيت بيزنس هب. دكتور أسنان متخصص لكل حالة، استشارة من غير استعجال،"),
    ],
    "en/index.html": [
        ("A calm, private dental clinic in 6th of October, at Westgate Business Hub. Unhurried consultations,",
         "A calm, private dental clinic in 6th of October, at Westgate Business Hub. Specialist dentists for every case, unhurried consultations,"),
    ],
    "root-canal-cost.html": [
        ("يبدأ حشو العصب في إنهانسد، 6 أكتوبر، من 3,000 جنيه. اعرف ما الذي يغيّر السعر: نوع السن، وعدد القنوات، وإعادة العلاج، والتلبيسة بعده.",
         "سعر حشو العصب في مصر بيختلف حسب السن وعدد القنوات. في إنهانسد، 6 أكتوبر، يبدأ من 3,000 جنيه. اعرف إيه اللي بيغيّر السعر قبل ما تبدأ."),
    ],
    "dental-implant-cost.html": [
        ("أسعار زراعة الأسنان في إنهانسد، 6 أكتوبر: الزرعة المصرية 6,000، والكورية 11,000، والسويسرية 13,000 جنيه، وتاج الزيركون 6,500. السعر النهائي بعد الكشف.",
         "سعر زراعة الأسنان في مصر بيختلف حسب نوع الزرعة. في إنهانسد، 6 أكتوبر: المصرية 6,000، الكورية 11,000، السويسرية 13,000 جنيه، وتاج الزيركون 6,500."),
    ],
    "veneers-cost.html": [
        ("سعر الفينير في عيادة إنهانسد، 6 أكتوبر: 5,000 جنيه للسن الواحدة، وما الذي يؤثر على السعر. أسعار واضحة ومحدّثة في نوفمبر 2026.",
         "سعر الفينير في مصر بيختلف حسب الخامة. في عيادة إنهانسد، 6 أكتوبر: 5,000 جنيه للسن الواحدة، وإيه اللي بيأثر على السعر. محدّث نوفمبر 2026."),
    ],
    "whitening-cost.html": [
        ("تبييض الأسنان في العيادة في إنهانسد، 6 أكتوبر، يبدأ من 3,000 جنيه. السعر بيشمل إيه، وإمتى تحتاج تنظيف جير الأول، والنتيجة بتدوم قد إيه.",
         "سعر تبييض الأسنان في مصر بيختلف حسب الطريقة. في إنهانسد، 6 أكتوبر، يبدأ من 3,000 جنيه: السعر بيشمل إيه، والنتيجة بتدوم قد إيه."),
    ],
    "scaling-cost.html": [
        ("تنظيف الجير والتلميع في إنهانسد، 6 أكتوبر، من 700 لـ 1,000 جنيه حسب كمية الجير. الجلسة بتاخد قد إيه، وإمتى تحتاج علاج لثة بدل التنظيف العادي.",
         "سعر تنظيف الأسنان والجير في مصر بيختلف حسب كمية الجير. في إنهانسد، 6 أكتوبر، من 700 لـ 1,000 جنيه، وإمتى تحتاج علاج لثة بدل التنظيف."),
    ],
}

for rel, pairs in EDITS.items():
    p = root / rel
    if not p.exists():
        print("homepage/prices: missing", rel); continue
    s = p.read_text(encoding="utf-8")
    t = s
    for old, new in pairs:
        if new in t:
            continue
        t = t.replace(old, new)
    if t != s:
        p.write_text(t, encoding="utf-8")
        print("homepage/prices:", rel, "updated")
    else:
        print("homepage/prices:", rel, "unchanged")

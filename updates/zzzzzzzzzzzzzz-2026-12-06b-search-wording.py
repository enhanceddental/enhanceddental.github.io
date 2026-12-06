# Idempotent patch (6 Dec 2026): match the words patients actually type on google.com.eg.
# Evidence: live google.com.eg SERPs captured 6 Dec 2026 (keyword-research.md):
#   - "طربوش زيركون 6 اكتوبر": crowns page not visible; page title said only "تلبيس/تيجان".
#   - "تنظيف الاسنان 6 اكتوبر": scaling page title said only "تنظيف الجير".
#   - "هوليود سمايل" is also spelled "هوليوود"; description had one spelling only.
#   - English "Sheikh Zayed" collides with Dubai's Sheikh Zayed Road; say "Sheikh Zayed City, Giza".
# Changes only <title>/og/twitter titles and meta/og descriptions (every occurrence in the
# page's own file). Visible H1s are untouched (owner's clean-headings rule, 5 Dec).
# Rollback: delete this file and redeploy.
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
EDITS = {
    "dental-crowns.html": [
        ("تلبيس الأسنان في 6 أكتوبر | تيجان زيركون وإيماكس – إنهانسد",
         "طربوش زيركون وتلبيس الأسنان في 6 أكتوبر | إيماكس – إنهانسد"),
        ("تلبيس الأسنان (التيجان) في 6 أكتوبر مع أخصائية تركيبات في عيادة إنهانسد، ويست جيت بيزنس هب. متى تحتاج إلى تاج، والخطوات، والخامات، والعناية بعده.",
         "طربوش زيركون وتلبيس الأسنان (التيجان) في 6 أكتوبر مع أخصائية تركيبات في عيادة إنهانسد، ويست جيت. إمتى تحتاج طربوش، والخطوات، والخامات، والعناية بعده."),
    ],
    "scaling-and-polishing.html": [
        ("تنظيف الجير وتلميع الأسنان في 6 أكتوبر | إنهانسد لطب الأسنان",
         "تنظيف الأسنان والجير وتلميعها في 6 أكتوبر | إنهانسد"),
        ("تنظيف الجير وتلميع الأسنان في 6 أكتوبر: جلسة بالموجات فوق الصوتية لعلاج نزيف اللثة ورائحة الفم والترسبات، تستغرق غالبًا من نصف ساعة إلى ساعة. عيادة إنهانسد.",
         "تنظيف الأسنان وإزالة الجير والتلميع في 6 أكتوبر: جلسة بالموجات فوق الصوتية لنزيف اللثة ورائحة الفم والترسبات، غالبًا من نص ساعة لساعة. عيادة إنهانسد."),
    ],
    "hollywood-smile.html": [
        ("ابتسامة هوليود في 6 أكتوبر والشيخ زايد: تصميم ابتسامة بفينير إيماكس أو كومبوزيت، بموك أب يناسب ملامح وجهك. لمن تناسب، والخطوات، والمخاطر، وعلامَ يعتمد السعر.",
         "ابتسامة هوليود (هوليوود سمايل) في 6 أكتوبر والشيخ زايد: تصميم ابتسامة بفينير إيماكس أو كومبوزيت بموك أب يناسب وشك. لمين تناسب، والخطوات، والمخاطر، والسعر."),
    ],
    "en/dentist-sheikh-zayed.html": [
        ("Dentist near Sheikh Zayed | Enhanced Dental Clinic",
         "Dentist near Sheikh Zayed City, Giza | Enhanced Dental Clinic"),
    ],
}

for rel, pairs in EDITS.items():
    p = root / rel
    if not p.exists():
        print("search wording: missing", rel); continue
    s = p.read_text(encoding="utf-8")
    t = s
    for old, new in pairs:
        if new in t:
            continue                      # already applied
        t = t.replace(old, new)           # every occurrence: title, og:, twitter:, schema name
    if t != s:
        p.write_text(t, encoding="utf-8")
        print("search wording:", rel, "updated")
    else:
        print("search wording:", rel, "unchanged")

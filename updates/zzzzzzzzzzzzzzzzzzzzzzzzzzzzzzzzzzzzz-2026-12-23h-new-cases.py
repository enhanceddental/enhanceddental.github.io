"""Five new before and after cases for the smile gallery (AR + EN). Dr. Ahmed confirmed on 23 Dec
2026 that every patient gave written consent. case-20 is a front view of the case-4 patient;
case-21 starts from the teeth as the patient presented, as Dr. Ahmed confirmed.
Captions describe only what the photo shows. Idempotent."""
import sys, html, pathlib

root = pathlib.Path(sys.argv[1])
CASES = [
    ("case-17", "Stained front teeth, before and after", "أسنان أمامية فيها تصبغات، قبل وبعد", "ahmed"),
    ("case-18", "Worn and discoloured front teeth, before and after", "أسنان أمامية متآكلة ومتغيرة اللون، قبل وبعد", "ahmed"),
    ("case-19", "A brighter tooth shade, before and after", "درجة لون أفتح للأسنان، قبل وبعد", "ahmed"),
    ("case-20", "Veneers smile design, front view", "تصميم ابتسامة بالفينير، منظر أمامي", "shada"),
    ("case-21", "Rebuilding damaged front teeth: starting point and final result", "إعادة بناء أسنان أمامية متضررة: نقطة البداية والنتيجة النهائية", "shada"),
]
DR = {"ahmed": ("Dr. Ahmed Nasser", "د. أحمد ناصر"), "shada": ("Dr. Shada Gamal", "د. شذى جمال")}
done = 0
for sub, up, k in (("", "", 1), ("en/", "../", 0)):
    p = root / f"{sub}gallery.html"; s = p.read_text(encoding="utf-8")
    if "case-17.jpg" in s: continue
    end = '</figure></div><p class="consent">'
    if s.count(end) != 1: raise SystemExit(f"{p}: end of gallery not found")
    figs = ""
    for n, en, ar, d in CASES:
        cap = html.escape((en, ar)[k]); a = f"{up}assets/img/{n}"
        figs += (f'<figure class="rv"><div class="frame"><picture><source type="image/webp" srcset="{a}-480.webp 480w, {a}.webp 1080w" sizes="(max-width: 700px) 50vw, 33vw">'
                 f'<img src="{a}.jpg" alt="{cap}" loading="lazy" decoding="async" width="1080" height="1350"></picture></div><figcaption class="cap">{cap} · {DR[d][k]}</figcaption></figure>')
    p.write_text(s.replace(end, "</figure>" + figs + end[9:]), encoding="utf-8"); done += 1
print(f"new cases: {done} files changed")

#!/usr/bin/env python3
"""Real before/after cases from the clinic (owner, 5 Dec 2026): case-8 ... case-15.
The images live in updates/ and are copied to assets/img by 2026-11-27c-treatment-images.py;
zzz-responsive-images.py makes the -480.webp versions and the deploy makes the .webp ones.
This script adds them to the smile gallery and to the matching treatment pages (AR + EN).
Idempotent."""
import html, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"
MARK = "<!--case-photos-->"

# name: (width, height, before_after, EN caption, AR caption)
CASES = {
    "case-8":  (1080, 1350, True,  "Restoring worn and decayed front teeth", "ترميم الأسنان الأمامية المتآكلة والمسوسة"),
    "case-9":  (1080, 1350, True,  "Repairing a child's broken baby front tooth", "ترميم سنة لبنية أمامية مكسورة لطفل"),
    "case-10": (1080, 1350, True,  "Professional teeth whitening", "تبييض الأسنان في العيادة"),
    "case-11": (1080, 1350, True,  "Rebuilding a child's broken front tooth", "إعادة بناء سنة أمامية مكسورة لطفل"),
    "case-12": (1080, 1350, True,  "Scaling: removing heavy tartar", "تنظيف جير متراكم"),
    "case-13": (1080, 1350, True,  "Tooth-coloured fillings for decay in the grooves", "حشوات بلون السن لتسوس في شقوق الضروس"),
    "case-14": (1080, 1350, True,  "Restoring decayed back teeth", "ترميم ضروس خلفية مسوسة"),
    "case-15": (1080, 720,  False, "Smile design: the final result", "تصميم الابتسامة: النتيجة النهائية"),
}
BY_AHMED = {"case-8", "case-9", "case-10", "case-11", "case-12", "case-13", "case-14"}  # signed on the photo

PAGES = {
    "teeth-whitening": ["case-10"], "teeth-whitening-what-to-expect": ["case-10"], "whitening-cost": ["case-10"],
    "scaling-and-polishing": ["case-12"], "scaling-cost": ["case-12"], "how-often-scaling": ["case-12"],
    "gum-treatment": ["case-12"], "bleeding-gums": ["case-12"],
    "cosmetic-fillings": ["case-13", "case-14"], "signs-you-need-a-filling": ["case-13"],
    "general-dentistry": ["case-14", "case-13"],
    "broken-tooth": ["case-11"], "kids-dentistry": ["case-9", "case-11"],
    "cosmetic-dentistry": ["case-8", "case-15"], "hollywood-smile": ["case-15", "case-8"], "veneers": ["case-15"],
}

T = {
    "en": {"ba": "Before and after: ", "after": "After: ", "dr": " · Dr. Ahmed Nasser",
           "h2": "Real results from our clinic",
           "note": "Shared with the patient's permission. Every case is different, and results vary.",
           "more": "See more cases in our smile gallery"},
    "ar": {"ba": "قبل وبعد: ", "after": "بعد العلاج: ", "dr": " · د. أحمد ناصر",
           "h2": "نتائج حقيقية من عيادتنا",
           "note": "معروضة بموافقة المريض. كل حالة مختلفة، والنتيجة بتختلف من شخص لآخر.",
           "more": "شوف حالات أكتر في معرض الابتسامات"},
}


def figure(name, lang, prefix, sizes):
    w, h, ba, en, ar = CASES[name]
    t = T[lang]
    cap = en if lang == "en" else ar
    alt = (t["ba"] if ba else t["after"]) + cap
    shown = cap + (t["dr"] if name in BY_AHMED else "")
    style = ' style="margin:0"' if sizes.startswith("(max-width: 700px) 100vw") else ""
    return ('<figure class="rv"' + style + '><div class="frame"><picture><source type="image/webp" '
            'srcset="{p}assets/img/{n}-480.webp 480w, {p}assets/img/{n}.webp 1080w" sizes="{s}">'
            '<img src="{p}assets/img/{n}.jpg" alt="{a}" loading="lazy" decoding="async" width="{w}" height="{h}">'
            '</picture></div><figcaption class="cap">{c}</figcaption></figure>').format(
        p=prefix, n=name, s=sizes, a=html.escape(alt), w=w, h=h, c=html.escape(shown))


def read(p):
    return open(p, encoding="utf-8").read()


def write(p, s):
    open(p, "w", encoding="utf-8").write(s)


n = 0
for lang, sub, prefix in (("ar", "", ""), ("en", "en", "../")):
    # 1. Gallery: append the new cases after the existing ones.
    g = os.path.join(root, sub, "gallery.html")
    if os.path.exists(g):
        s = read(g)
        if MARK not in s:
            figs = "".join(figure(c, lang, prefix, "(max-width: 700px) 50vw, 33vw") for c in CASES)
            new, k = re.subn(r'(</figure>)(</div><p class="consent">)', lambda m: m.group(1) + MARK + figs + m.group(2), s, count=1)
            if k:
                write(g, new); n += 1
    # 2. Treatment pages: a short "real results" block.
    for page, cases in PAGES.items():
        p = os.path.join(root, sub, page + ".html")
        if not os.path.exists(p):
            continue
        s = read(p)
        if MARK in s:
            continue
        t = T[lang]
        block = (MARK + '<h2>%s</h2><div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,300px));gap:16px;margin:8px 0 12px">' % t["h2"]
                 + "".join(figure(c, lang, prefix, "(max-width: 700px) 100vw, 340px") for c in cases)
                 + '</div><p class="muted" style="margin:0 0 28px">%s <a href="gallery.html" style="color:var(--gold)">%s</a></p>' % (t["note"], t["more"]))
        prose = s.find('<div class="prose rv">')
        if prose < 0:
            continue
        anchors = ["<h2>Risks and limitations</h2>", "<h2>المخاطر والقيود</h2>", "<h2>المخاطر وحدود العلاج</h2>",
                   "<h2>Questions patients ask</h2>", "<h2>Common questions</h2>", "<h2>أسئلة شائعة</h2>",
                   '<p class="muted" style="margin-top:28px"><time']
        at = -1
        for a in anchors:
            at = s.find(a, prose)
            if at > 0:
                break
        if at < 0:
            print("case-photos: no anchor in", p); continue
        write(p, s[:at] + block + s[at:]); n += 1
# 3. Implant pages: the stock implant-model photo in the side panel becomes the clinic's own
#    implant setup (owner photo, 5 Dec 2026).
IMPLANT = ["dental-implants", "dental-implant-cost", "bone-grafting-for-implants", "do-dental-implants-hurt",
           "korean-vs-swiss-implants", "how-long-do-implants-last", "dental-implant-care", "implant-vs-bridge-vs-denture"]
ALT = {"en": "Our treatment room prepared for a dental implant procedure, Enhanced Dental Clinic, 6th of October",
       "ar": "غرفة العلاج في عيادة إنهانسد مجهزة لعملية زراعة أسنان، 6 أكتوبر"}
CAP = {"en": "Our treatment room, prepared for an implant procedure", "ar": "غرفة العلاج عندنا وهي مجهزة لعملية زراعة"}
for lang, sub, prefix in (("ar", "", ""), ("en", "en", "../")):
    for page in IMPLANT:
        p = os.path.join(root, sub, page + ".html")
        if not os.path.exists(p):
            continue
        s = read(p)
        i = s.find('<aside class="aside rv">')
        if i < 0 or "implant-setup" in s[i:i + 1500]:
            continue
        pic = ('<picture><source type="image/webp" srcset="{p}assets/img/implant-setup-480.webp 480w, {p}assets/img/implant-setup.webp 1080w" '
               'sizes="(max-width: 700px) 50vw, 33vw"><img src="{p}assets/img/implant-setup.jpg" alt="{a}" width="1080" height="1350" '
               'loading="lazy" decoding="async"></picture>').format(p=prefix, a=html.escape(ALT[lang]))
        # the first image in the side panel: a <picture> element or a bare <img>
        m = re.compile(r"<picture>.*?</picture>|<img [^>]*>", re.S).search(s, i)
        if not m or m.start() > i + 1500:
            continue
        s = s[:m.start()] + pic + s[m.end():]
        s = re.sub(r'(<aside class="aside rv">.*?</div>)<p class="muted" style="font-size:.8rem;margin:8px 2px 0">[^<]*</p>',
                   lambda m: m.group(1) + '<p class="muted" style="font-size:.8rem;margin:8px 2px 0">%s</p>' % CAP[lang], s, count=1, flags=re.S)
        write(p, s); n += 1
print("case photos added to", n, "pages")

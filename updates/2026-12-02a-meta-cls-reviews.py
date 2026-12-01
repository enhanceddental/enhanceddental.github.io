# Cycle 1 (2 Dec 2026). Idempotent: safe to run on every deploy.
# 1. Preload the Arabic body font (IBM Plex Sans Arabic 300) so text doesn't reflow when it swaps in
#    (mobile layout shift on the homepage hero measured ~0.19 CLS in Lighthouse).
# 2. Review count 297 -> 300 (Google Maps showed 5.0 from 300 reviews on 1 Dec 2026).
# 3. Rewrite meta descriptions that were too short (thin) or too long (cut off in results).
import pathlib, re, sys, html

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")

FONT_AR = '<link rel="preload" href="{p}assets/fonts/ibm-plex-sans-arabic-arabic-300-normal.woff2" as="font" type="font/woff2" crossorigin>'
ALEX_RE = re.compile(r'(<link rel="preload" href="((?:\.\./)*)assets/fonts/alexandria-arabic-600-normal\.woff2" as="font" type="font/woff2" crossorigin>)')

REVIEWS = [
    (re.compile(r'\b297(</strong>)'), r'300\1'),
    (re.compile(r'\b297( تقييم| Google reviews| reviews)'), r'300\1'),
]

D = {
 # Arabic
 "book.html": "احجز ميعادك في عيادة إنهانسد لطب الأسنان، ويست جيت بيزنس هب، 6 أكتوبر. ابعت طلبك على واتساب والعيادة بتأكدلك الميعاد. مفتوحين يوميًا من 2 لـ 10 م.",
 "cosmetic-fillings.html": "حشوات تجميلية بلون السنة في 6 أكتوبر: علاج التسوس والكسور الصغيرة وتغيير الحشوات الغامقة القديمة، مع د. أحمد ناصر في عيادة إنهانسد، ويست جيت.",
 "kids-dentistry.html": "دكتورة أسنان أطفال في 6 أكتوبر: كشف دوري، حشو وعلاج الأسنان اللبني ووقاية، مع د. فاطمة هشام في عيادة إنهانسد. زيارة أولى هادية من غير استعجال.",
 "extractions-wisdom-teeth.html": "خلع الأسنان وضروس العقل في 6 أكتوبر مع جراح فم: أشعة قبل الخلع، بنج موضعي، وتعليمات مكتوبة ومتابعة بعده. عيادة إنهانسد، ويست جيت بيزنس هب.",
 "scaling-and-polishing.html": "تنظيف الجير وتلميع الأسنان في 6 أكتوبر: جلسة بالألتراسونيك لعلاج نزيف اللثة ورائحة الفم والترسبات، غالبًا من نص ساعة لساعة. عيادة إنهانسد.",
 "gallery.html": "صور قبل وبعد حقيقية من عيادة إنهانسد لطب الأسنان في 6 أكتوبر: فينير، تبييض، ترميم وتصميم ابتسامة. كل حالة معروضة بموافقة صاحبها.",
 "dental-implant-cost.html": "أسعار زراعة الأسنان في إنهانسد، 6 أكتوبر: الزرعة المصري 6,000، الكوري 11,000، السويسري 13,000 جنيه، وتاج زيركون 6,500. السعر النهائي بعد الكشف.",
 "dentist-sheikh-zayed.html": "دكتور أسنان قريب من الشيخ زايد: عيادة إنهانسد في ويست جيت بيزنس هب، 6 أكتوبر. أخصائيين في كل تخصص، مفتوحين يوميًا 2–10 م وخط طوارئ 24 ساعة.",
 "index.html": "دكتور أسنان في 6 أكتوبر بعيادة إنهانسد، ويست جيت بيزنس هب: تبييض، فينير، زراعة، حشو عصب وتنظيف جير. تقييم 5.0 على جوجل. احجز على واتساب.",
 "root-canal-cost.html": "سعر حشو العصب بيختلف من سنة للتانية: نوع السنة، عدد القنوات، إعادة العلاج والتاج بعده. اعرف التفاصيل من أخصائي علاج الجذور في إنهانسد، 6 أكتوبر.",
 # English
 "en/book.html": "Book at Enhanced Dental Clinic, Westgate Business Hub, 6th of October. Send your request on WhatsApp and the clinic confirms your time. Open daily 2–10 PM.",
 "en/cosmetic-fillings.html": "Tooth-coloured fillings in 6th of October: treating decay and small chips, and replacing old dark fillings, with Dr. Ahmed Nasser at Enhanced Dental Clinic.",
 "en/kids-dentistry.html": "Children's dentist in 6th of October: check-ups, baby-tooth fillings and prevention with Dr. Fatma Hesham at Enhanced Dental Clinic. Calm first visits.",
 "en/gallery.html": "Real before-and-after cases from Enhanced Dental Clinic, 6th of October: veneers, whitening, restorations and smile design, shown with patient consent.",
 "en/clear-aligners-vs-braces.html": "Clear aligners (like Invisalign) or fixed braces? How they compare for looks, eating, cleaning and commitment, from the orthodontists at Enhanced Dental Clinic.",
 "en/clear-aligners.html": "Invisalign and clear aligners in 6th of October with two orthodontists: who they suit, treatment time, attachments, care and retainers. Enhanced Dental Clinic.",
 "en/cosmetic-dentistry.html": "Cosmetic dentist in 6th of October: teeth whitening, E.max veneers, Hollywood smile, cosmetic fillings and orthodontics at Enhanced Dental Clinic, Westgate.",
 "en/dental-crowns.html": "Dental crowns in 6th of October with a prosthodontist at Enhanced Dental Clinic: when you need a crown, the steps, materials and aftercare.",
 "en/dental-implant-cost.html": "Dental implant prices in 6th of October: Egyptian EGP 6,000, Korean EGP 11,000, Swiss EGP 13,000, zirconia crown EGP 6,500. Final price after your exam.",
 "en/dentist-6th-of-october.html": "Looking for a dentist in 6th of October? Enhanced Dental Clinic, Westgate Business Hub: specialists in every field, open daily 2–10 PM, rated 5.0 on Google.",
 "en/dentist-sheikh-zayed.html": "Dentist near Sheikh Zayed: Enhanced Dental Clinic, Westgate Business Hub, 6th of October. Specialists in every field, open daily 2–10 PM, 24/7 emergency line.",
 "en/do-dental-implants-hurt.html": "Do dental implants hurt? What you feel during placement under local anaesthetic, the first days after, what helps and when to call your dentist.",
 "en/doctors.html": "The dentists at Enhanced Dental Clinic, 6th of October: specialists in root canal, oral surgery and implants, kids' dentistry, prosthodontics and orthodontics.",
 "en/does-scaling-damage-enamel.html": "Does scaling damage enamel or open gaps between teeth? The facts about professional cleaning, sensitivity afterwards and how often you need it.",
 "en/emergency-dental-care.html": "24/7 emergency dentist in 6th of October: severe toothache, broken or knocked-out tooth, swelling, lost crown. Call or WhatsApp 010 33522085.",
 "en/fixed-vs-removable-hollywood-smile.html": "Fixed Hollywood smile (veneers or crowns) or a removable snap-on shell? How they differ in looks, eating, lifespan and downsides, explained by our dentists.",
 "en/gum-treatment.html": "Bleeding or swollen gums, or bad breath? Gum disease treatment in 6th of October: pocket measurement, deep cleaning and a clear follow-up plan.",
 "en/hollywood-smile.html": "Hollywood smile in 6th of October: smile design with E.max or composite veneers, planned with a mock-up. Who it suits, the steps, risks and cost factors.",
 "en/index.html": "Dentist in 6th of October at Westgate Business Hub: whitening, veneers, implants, root canal, cleaning and children's dentistry. Rated 5.0 on Google.",
 "en/is-it-a-dental-emergency.html": "Knocked-out or broken tooth, swelling, bleeding or a lost filling? What needs a dentist now, what can wait, and first aid. 24/7 line in 6th of October.",
 "en/root-canal-cost.html": "What decides root canal cost: front tooth or molar, number of canals, retreatment and a crown afterwards. From the endodontist at Enhanced, 6th of October.",
 "en/sensitivity-after-teeth-whitening.html": "Sensitivity after teeth whitening is common and usually temporary. Why it happens, how long it lasts, what helps and when to call your dentist.",
 "en/tooth-nerve-inflammation.html": "Inflamed tooth nerve (pulpitis): symptoms, causes, when it settles and when you need a root canal, and what to do until you see a dentist.",
 "en/toothache-at-night.html": "Severe toothache at night? Safe ways to ease the pain until you're seen, warning signs that need a hospital, and our 24/7 dental line in 6th of October.",
 "en/treatments.html": "Dental treatments in 6th of October: whitening, E.max veneers, implants, root canal, cleaning, fillings, extractions, kids' dentistry and orthodontics.",
 "en/veneers-vs-lumineers.html": "Veneers vs Lumineers vs ultra-thin veneers: thickness, tooth preparation, look and lifespan, and who each one suits. From Enhanced Dental Clinic.",
}

def esc(s):
    return html.escape(s, quote=True)

n = 0
for f in root.rglob("*.html"):
    rel = f.relative_to(root).as_posix()
    s = f.read_text(encoding="utf-8")
    t = s
    if '<html lang="en"' not in t and "ibm-plex-sans-arabic-arabic-300-normal.woff2\" as=\"font\"" not in t:
        t = ALEX_RE.sub(lambda m: m.group(1) + "\n" + FONT_AR.format(p=m.group(2)), t, count=1)
    for rx, rep in REVIEWS:
        t = rx.sub(rep, t)
    if rel in D:
        new = esc(D[rel])
        for attr in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
            t = re.sub(r'(<meta %s content=")[^"]*(")' % re.escape(attr), lambda m: m.group(1) + new + m.group(2), t, count=1)
    if t != s:
        f.write_text(t, encoding="utf-8")
        n += 1

llms = root / "llms.txt"
if llms.exists():
    s = llms.read_text(encoding="utf-8")
    t = s.replace("from 297 reviews", "from 300 reviews")
    if t != s:
        llms.write_text(t, encoding="utf-8")

print(f"cycle1 meta/cls/reviews: {n} pages updated")

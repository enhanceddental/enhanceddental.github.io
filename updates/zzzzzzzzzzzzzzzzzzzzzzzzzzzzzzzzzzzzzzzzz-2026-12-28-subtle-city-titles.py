"""DRAFT, not approved for publishing. City names back in the titles of the treatment pages, in a restrained form:
the treatment, "in 6th of October" once, then the clinic or the doctor. No Sheikh Zayed, no "near", no prices, no repeated words.
Guides, price pages, visitor pages, the homepage and every on-page heading stay as they are. The whitening title also drops "laser":
the owner says the clinic uses UV light. Idempotent; stops the build if a title changed since this was written."""
import sys, re, pathlib, html

root = pathlib.Path(sys.argv[1])
AR, EN = " في 6 أكتوبر | ", " in 6th of October | "
BRAND = {"": "إنهانسد", "en/": "Enhanced Dental"}
# page: (Arabic now, Arabic treatment name, English now, English treatment name[, Arabic ending, English ending])
T = {
 "teeth-whitening": ("تبييض الأسنان بالليزر | د. أحمد ناصر – إنهانسد", "تبييض الأسنان", "Teeth Whitening | Dr. Ahmed Nasser", "Teeth Whitening"),
 "veneers": ("فينير الأسنان من 2,500 جنيه | إيماكس وكومبوزيت", "فينير الأسنان", "Veneers | Enhanced Dental Clinic", "Veneers"),
 "hollywood-smile": ("ابتسامة هوليود | إنهانسد", "ابتسامة هوليود", "Hollywood Smile | Enhanced Dental Clinic", "Hollywood Smile"),
 "cosmetic-dentistry": ("تجميل الأسنان | إنهانسد", "تجميل الأسنان", "Cosmetic Dentistry | Enhanced Dental Clinic", "Cosmetic Dentistry"),
 "dental-implants": ("زراعة الأسنان | إنهانسد", "زراعة الأسنان", "Dental Implants | Enhanced Dental Clinic", "Dental Implants"),
 "dental-crowns": ("طربوش زيركون من 3,400 جنيه | تلبيس الأسنان – إنهانسد", "طربوش زيركون وتلبيس الأسنان", "Zirconia Dental Crowns from EGP 3,400 | Enhanced", "Zirconia Dental Crowns"),
 "dental-bridges": ("كوبري الأسنان: مين يناسبه وكوبري ولا زرعة؟ | إنهانسد", "كوبري الأسنان", "Dental Bridges | Enhanced Dental Clinic", "Dental Bridges"),
 "dentures": ("طقم أسنان | كامل وجزئي – إنهانسد", "طقم أسنان كامل وجزئي", "Dentures | Full & Partial – Enhanced", "Full & Partial Dentures"),
 "cosmetic-fillings": ("حشو الأسنان | حشو تجميلي من 1,500 جنيه – إنهانسد", "حشو الأسنان التجميلي", "Tooth Fillings from EGP 1,500 | Enhanced Dental Clinic", "Tooth Fillings"),
 "root-canal-treatment": ("حشو العصب | أخصائي جذور – إنهانسد", "حشو العصب", "Root Canal Treatment | Enhanced Dental Clinic", "Root Canal Treatment"),
 "root-canal-retreatment": ("إعادة حشو العصب | إنهانسد", "إعادة حشو العصب", "Root Canal Retreatment | Enhanced Dental Clinic", "Root Canal Retreatment"),
 "scaling-and-polishing": ("تنظيف الأسنان والجير | إنهانسد", "تنظيف الأسنان والجير", "Teeth Cleaning | Enhanced Dental Clinic", "Teeth Cleaning"),
 "gum-treatment": ("علاج اللثة | نزيف والتهاب – إنهانسد", "علاج اللثة", "Gum Treatment | Enhanced Dental Clinic", "Gum Treatment"),
 "extractions-wisdom-teeth": ("خلع ضرس العقل وخلع الأسنان | أشعة أولًا – إنهانسد", "خلع الأسنان", "Tooth Extraction & Wisdom Teeth | Enhanced", "Tooth Extraction"),
 "wisdom-tooth-removal": ("خلع ضرس العقل | إنهانسد", "خلع ضرس العقل", "Wisdom Tooth Removal | Enhanced Dental Clinic", "Wisdom Tooth Removal"),
 "kids-dentistry": ("دكتور أسنان أطفال | إنهانسد", "دكتور أسنان أطفال", "Children's Dentist | Enhanced Dental Clinic", "Children's Dentist"),
 "orthodontics": ("دكتور تقويم أسنان | إنهانسد", "دكتور تقويم أسنان", "Braces & Orthodontist | Enhanced Dental Clinic", "Braces & Orthodontist"),
 "clear-aligners": ("التقويم الشفاف | إنهانسد", "التقويم الشفاف", "Clear Aligners | Enhanced Dental Clinic", "Clear Aligners"),
 "emergency-dental-care": ("طوارئ أسنان | إنهانسد", "طوارئ أسنان", "Emergency Dentist | Enhanced Dental Clinic", "Emergency Dentist"),
 "general-dentistry": ("طب الأسنان العام | إنهانسد", "طب الأسنان العام", "General Dentistry | Enhanced Dental Clinic", "General Dentistry"),
 "implant-dentist-6th-of-october": ("دكتور زراعة أسنان | د. محمود عاطف", "دكتور زراعة أسنان", "Implant Dentist | Dr. Mahmoud Atef", "Implant Dentist", "د. محمود عاطف", "Dr. Mahmoud Atef"),
 "endodontist-6th-of-october": ("أخصائي علاج عصب وجذور | د. مؤمن جبر", "أخصائي علاج عصب وجذور", "Specialist Endodontist | Dr. Momen Gabr", "Endodontist", "د. مؤمن جبر", "Dr. Momen Gabr"),
}


def must(ok, msg):
    if not ok: raise SystemExit("city-titles: " + msg)


def title_of(s): return html.unescape(re.search(r"<title>(.*?)</title>", s, re.S)[1])


for page, t in T.items():
    for pre, now, name, join, end in (("", t[0], t[1], AR, 4), ("en/", t[2], t[3], EN, 5)):
        p = root / f"{pre}{page}.html"; s = p.read_text(encoding="utf-8")
        new = name + join + (t[end] if len(t) > 4 else BRAND[pre])
        must(len(new) <= 60, f"{p.name}: title over 60 characters: {new}")
        if title_of(s) == new: continue
        must(title_of(s) in (now, now.replace("بالليزر", "بالضوء")), f"{pre}{page}: title is now {title_of(s)!r}, expected {now!r}")
        s = re.sub(r"<title>.*?</title>", lambda m: f"<title>{html.escape(new, quote=False)}</title>", s, count=1, flags=re.S)
        s, n = re.subn(r'<meta property="og:title" content="[^"]*">', lambda m: f'<meta property="og:title" content="{html.escape(new)}">', s, count=1)
        must(n == 1, f"{pre}{page}: share title not found")
        p.write_text(s, encoding="utf-8")
print(f"city-titles: {len(T)} treatment pages, both languages")

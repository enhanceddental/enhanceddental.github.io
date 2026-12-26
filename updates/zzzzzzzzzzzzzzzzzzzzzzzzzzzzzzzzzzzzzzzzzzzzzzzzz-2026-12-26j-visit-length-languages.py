"""26 Dec 2026, owner's answers: visitors should ideally allow 10 days to 2 weeks for E.max veneers and crowns,
and the clinic replies to messages in all languages. Applied to the visitor, UK, Gulf and whitening-or-veneers pages.
Idempotent; stops the build on a missing anchor."""
import sys, pathlib
root = pathlib.Path(sys.argv[1]); changed = 0
AR = "يُفضّل تخصيص 10 أيام إلى أسبوعين"
GULF = [("اسألنا عن عدد الأيام قبل الحجز، واترك يومًا إضافيًا قبل العودة.", AR + "، واترك يومًا إضافيًا قبل العودة."),
        ("زيارتان عادةً. اسألنا عن عدد الأيام قبل الحجز.", "زيارتان عادةً. " + AR + ".")]
EDITS = {
 "en/dental-care-for-visitors-to-egypt.html": [
  ("We see patients and reply on WhatsApp in English and Arabic.", "We see patients in English and Arabic, and reply on WhatsApp in your own language."),
  ("</a> in English or Arabic, with your travel dates", "</a> in your own language, with your travel dates"),
  ("</a></td><td>Usually more than one visit</td>", "</a></td><td>Usually more than one visit. For E.max veneers and crowns, ideally allow 10 days to 2 weeks</td>"),
  ("E.max veneers, crowns and bridges usually need more than one visit, and implants", "E.max veneers, crowns and bridges usually need more than one visit: for veneers and crowns, ideally allow 10 days to 2 weeks. Implants")],
 "dental-care-for-visitors-to-egypt.html": [
  ("بنستقبلك ونرد على واتساب بالعربي والإنجليزي.", "بنستقبلك بالعربي والإنجليزي، وبنرد على واتساب بلغتك."),
  ("</a></td><td>غالبًا أكتر من زيارة", "</a></td><td>غالبًا أكتر من زيارة. للإي ماكس والطرابيش يُفضّل تخصص 10 أيام لأسبوعين")],
 "en/dental-treatment-egypt-uk-patients.html": [
  ("More than one visit: ask us how many days to allow before you book flights", "More than one visit: for veneers and crowns, ideally allow 10 days to 2 weeks"),
  ("take more than one visit, so message us before you book flights and we tell you how many days to allow.", "take more than one visit. Ideally, allow 10 days to 2 weeks, and message us before you book flights.")],
 "dental-treatment-egypt-uk-patients.html": [
  ("أكثر من زيارة: اسألنا عن عدد الأيام قبل حجز الطيران", "أكثر من زيارة: للفينير والتيجان " + AR),
  ("فينير إي ماكس أكثر من زيارة، فراسلنا قبل حجز الطيران لنخبرك بعدد الأيام.", "فينير إي ماكس أكثر من زيارة، و" + AR + ". راسلنا قبل حجز الطيران.")],
 "en/dental-treatment-egypt-gulf-faq.html": [
  ("The number of days between them depends on your case, so ask us before you book your flight.", "Ideally, allow 10 days to 2 weeks, and message us before you book your flight.")],
 "dental-treatment-egypt-gulf-faq.html": [
  ("ويعتمد عدد الأيام بينها على حالتك، لذلك اسألنا قبل حجز رحلتك.", "و" + AR + "، وراسلنا قبل حجز رحلتك.")],
 "en/whitening-or-veneers.html": [
  ("For E.max veneers, message us before you book flights, because we need to tell you how many days to allow.", "For E.max veneers, ideally allow 10 days to 2 weeks, and message us before you book flights.")],
 "dental-treatment-egypt-oman.html": GULF + [("إذا سمحت حالتك بذلك. اسألنا عن عدد الأيام قبل الحجز، واترك يومًا إضافيًا في النهاية.", "إذا سمحت حالتك بذلك. " + AR + "، واترك يومًا إضافيًا في النهاية.")],
}
for c in ("bahrain", "kuwait", "qatar", "saudi-arabia", "uae"): EDITS[f"dental-treatment-egypt-{c}.html"] = GULF
for f, pairs in EDITS.items():
    p = root / f; s = o = p.read_text(encoding="utf-8")
    for a, b in pairs:
        if a not in s and b not in s: raise SystemExit(f"visit-length: {f}: not found: {a[:70]}")
        if b not in s: s = s.replace(a, b)
    if s != o: p.write_text(s, encoding="utf-8"); changed += 1
print(f"visit-length: {changed} files changed")

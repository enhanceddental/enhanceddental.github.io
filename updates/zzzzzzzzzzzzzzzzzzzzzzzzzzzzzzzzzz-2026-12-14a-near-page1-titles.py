"""Match three page titles (and og:title) to the exact words people search with, for pages
already near page 1 in Search Console (28 days to 13 Dec 2026). Headings, body and schema
stay as they are. No prices. Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
CHANGES = {
    "en/after-wisdom-tooth-removal.html": (
        "After Wisdom Tooth Removal: What to Do in the First Days",
        "What to Do After Wisdom Tooth Extraction: The First Days"),
    "en/tooth-sensitivity.html": (
        "What Causes Tooth Sensitivity? Causes and Treatment | Enhanced",
        "Sensitive Teeth: Causes, Home Care and Treatment | Enhanced"),
    "dental-bridges.html": (
        "كوبري الأسنان في 6 أكتوبر | تعويض السنة المفقودة – إنهانسد",
        "كوبري الأسنان في 6 أكتوبر: مين يناسبه وخطوات تركيبه | إنهانسد"),
}
for rel, (old, new) in CHANGES.items():
    p = root / rel
    if not p.exists():
        print(rel, "missing"); continue
    s = p.read_text(encoding="utf-8")
    for a, b in ((f"<title>{old}</title>", f"<title>{new}</title>"),
                 (f'property="og:title" content="{old}"', f'property="og:title" content="{new}"'),
                 (f'name="twitter:title" content="{old}"', f'name="twitter:title" content="{new}"')):
        if a in s:
            s = s.replace(a, b)
    p.write_text(s, encoding="utf-8")
    print(rel, "ok" if f"<title>{new}</title>" in s else "TITLE NOT FOUND")

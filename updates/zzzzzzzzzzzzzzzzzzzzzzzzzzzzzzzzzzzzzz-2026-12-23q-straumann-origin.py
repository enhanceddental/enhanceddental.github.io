"""23 Dec 2026: Dr. Ahmed asked about Straumann's origin. Its own site: headquartered in Basel, Switzerland, with implant
components produced in Switzerland, Germany and other countries. State both. AR + EN. Idempotent; stops on a missing anchor."""
import sys, pathlib

root = pathlib.Path(sys.argv[1])
PAIRS = {
    "ar": [("الشركة سويسرية مقرها بازل، ومنتجاتها", "الشركة سويسرية مقرها بازل، وعندها مصانع في سويسرا وألمانيا ودول تانية، ومنتجاتها")],
    "en": [("The company is Swiss, based in Basel, and its products", "The company is Swiss, based in Basel, with production in Switzerland, Germany and other countries, and its products")],
}
done = 0
for lang, pairs in PAIRS.items():
    for f in ("dental-implant-cost.html", "dental-implants.html"):
        p = root / ("" if lang == "ar" else "en") / f; s = o = p.read_text(encoding="utf-8")
        for old, new in pairs:
            if new in s: continue
            if old not in s: raise SystemExit(f"{p}: not found: {old!r}")
            s = s.replace(old, new)
        if s != o: p.write_text(s, encoding="utf-8"); done += 1
print(f"Straumann origin: {done} files changed")

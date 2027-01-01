#!/usr/bin/env python3
"""2027 price lane: crown and Hollywood smile titles name the cost, because people search
"dental crown cost in egypt" (position 6, Search Console, 28 days to Jan 1 2027) and
"ابتسامة هوليود" / "hollywood smile" (position 16). Titles and og:title only; H1 unchanged, no price in H1."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
T = {
    "dental-crowns.html": ("طربوش زيركون وتلبيس الأسنان في 6 أكتوبر | Enhanced",
                           "سعر طربوش الزيركون وتلبيس الأسنان في 6 أكتوبر | Enhanced"),
    "en/dental-crowns.html": ("Zirconia Dental Crowns in 6th of October | Enhanced Dental",
                              "Zirconia Crown Cost in Egypt: From EGP 3,400 | Enhanced"),
    "hollywood-smile.html": ("ابتسامة هوليود في 6 أكتوبر | Enhanced",
                             "ابتسامة هوليود في 6 أكتوبر: السعر والخطوات | Enhanced"),
    "en/hollywood-smile.html": ("Hollywood Smile in 6th of October | Enhanced Dental",
                                "Hollywood Smile in 6th of October: Cost and Steps | Enhanced"),
}
n = 0
for rel, (old, new) in T.items():
    p = root / rel
    t = p.read_text(encoding="utf-8")
    if old in t:
        t = t.replace(f"<title>{old}</title>", f"<title>{new}</title>").replace(f'content="{old}"', f'content="{new}"')
        p.write_text(t, encoding="utf-8"); n += 1
print(f"crown and Hollywood smile price titles: {n} pages")

"""Home page H1 (AR + EN): keep the brand line as it looks today, and add a small
gold label inside the H1 with the clinic name and area, so the main heading
says what and where. Uses the site's existing .eyebrow style. Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
LBL = '<span class="eyebrow" style="display:flex;margin:0 0 18px">{}</span> '
edits = {
    "index.html": ('<h1 class="display h1 enter d1">ابتسامتك…',
                   '<h1 class="display h1 enter d1">' + LBL.format("عيادة إنهانسد لطب الأسنان · 6 أكتوبر") + 'ابتسامتك…'),
    "en/index.html": ('<h1 class="display h1 enter d1 gold-text">Smiles, ',
                      '<h1 class="display h1 enter d1 gold-text">' + LBL.format("Enhanced Dental Clinic · 6th of October") + 'Smiles, '),
}
for rel, (old, new) in edits.items():
    p = root / rel
    s = p.read_text(encoding="utf-8")
    if new in s:
        print(rel, "unchanged"); continue
    if s.count(old) != 1:
        print(rel, "SKIP: found", s.count(old)); continue
    p.write_text(s.replace(old, new), encoding="utf-8")
    print(rel, "updated")

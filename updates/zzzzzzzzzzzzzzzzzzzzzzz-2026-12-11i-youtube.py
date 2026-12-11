"""Link the clinic's YouTube channel, kept very quiet (AR + EN). Idempotent.
- Adds the channel to every schema sameAs list (invisible to visitors).
- Adds 'YouTube' after TikTok in the footer social line, same style.
- Adds the channel to llms.txt links.
- On the whitening pages, adds a small muted link to the Short inside the
  existing 'safe for enamel?' FAQ answer."""
import sys, re, pathlib
root = pathlib.Path(sys.argv[1])
YT = "https://www.youtube.com/@EnhancedClinic"
SHORT = "https://www.youtube.com/shorts/f5LTH5c06jA"
TT = '<a href="https://www.tiktok.com/@enhanced_clinic" target="_blank" rel="noopener">TikTok</a>'
YTA = ' · <a href="' + YT + '" target="_blank" rel="noopener">YouTube</a>'
same = re.compile(r'("sameAs"\s*:\s*\[)([^\]]*)(\])')
n_same = n_foot = 0
for p in root.rglob("*.html"):
    s = p.read_text(encoding="utf-8"); o = s
    def add(m):
        if YT in m.group(2): return m.group(0)
        return m.group(1) + m.group(2) + ', "' + YT + '"' + m.group(3)
    s, k = same.subn(add, s)
    if s != o: n_same += 1
    if TT in s and TT + YTA not in s:
        s = s.replace(TT, TT + YTA); n_foot += 1
    if s != o: p.write_text(s, encoding="utf-8")
print("sameAs files", n_same, "footer files", n_foot)
L = root / "llms.txt"
if L.exists():
    s = L.read_text(encoding="utf-8")
    line = "- Facebook: https://www.facebook.com/enhancedclinic\n"
    if YT not in s and line in s:
        L.write_text(s.replace(line, line + "- YouTube: " + YT + "\n"), encoding="utf-8"); print("llms.txt updated")
SMALL = ' <a href="' + SHORT + '" target="_blank" rel="noopener" style="color:var(--muted);font-size:.8em;opacity:.7">{}</a>'
faq = {
    "teeth-whitening.html": ("طالما الأسنان واللثة سليمة.</p></details>", "طالما الأسنان واللثة سليمة." + SMALL.format("(فيديو قصير)") + "</p></details>"),
    "en/teeth-whitening.html": ("when your teeth and gums are healthy.</p></details>", "when your teeth and gums are healthy." + SMALL.format("(short video)") + "</p></details>"),
}
for rel, (old, new) in faq.items():
    p = root / rel; s = p.read_text(encoding="utf-8")
    if new in s: print(rel, "unchanged"); continue
    if s.count(old) != 1: print(rel, "SKIP", s.count(old)); continue
    p.write_text(s.replace(old, new), encoding="utf-8"); print(rel, "updated")

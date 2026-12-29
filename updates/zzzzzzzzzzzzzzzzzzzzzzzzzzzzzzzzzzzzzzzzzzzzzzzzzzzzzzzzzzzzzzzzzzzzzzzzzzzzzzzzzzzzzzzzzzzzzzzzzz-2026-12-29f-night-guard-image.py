"""Night guard page (ar, en): add the crescent-moon night guard picture under the summary.
Asked for by Dr. Ahmed on 29 Dec 2026 (it replaced the beige bedside picture the same day). The picture is an AI-generated still life, so the
caption calls it illustrative. Images live in updates/: night-guard-moon-ar.jpg, night-guard-moon-en.jpg (page) and
gbp-night-guard-post.jpg (Google profile post). Safe to run twice."""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
PAGE = "night-guard-bruxism-6-october.html"
TEXT = {
    "": ("حارس سنانك بالليل: واقي ليلي شفاف على شكل هلال مضيء", "صورة توضيحية لواقي ليلي شفاف"),
    "en/": ("Your teeth’s night guardian: a clear night guard glowing like a crescent moon", "Illustrative image of a clear night guard"),
}
for pre, (alt, cap) in TEXT.items():
    f = root / pre / PAGE
    s = f.read_text(encoding="utf-8")
    if "night-guard-moon" in s:
        continue
    a = ("../" if pre else "") + "assets/img/night-guard-moon-" + ("en" if pre else "ar")
    fig = (f'<figure style="margin:36px 0 0"><div class="frame outlined" style="aspect-ratio:4/3;height:auto"><picture>'
           f'<source type="image/webp" srcset="{a}-480.webp 480w, {a}.webp 1200w" sizes="(max-width: 700px) 100vw, 760px">'
           f'<img src="{a}.jpg" alt="{alt}" loading="lazy" decoding="async" width="1200" height="900"></picture></div>'
           f'<figcaption class="cap">{cap}</figcaption></figure>')
    mark = '</dl><h2 id="what">'
    if s.count(mark) != 1:
        sys.exit(f"{pre}{PAGE}: place for the picture not found")
    f.write_text(s.replace(mark, "</dl>" + fig + '<h2 id="what">'), encoding="utf-8")
print("night-guard-image: done")

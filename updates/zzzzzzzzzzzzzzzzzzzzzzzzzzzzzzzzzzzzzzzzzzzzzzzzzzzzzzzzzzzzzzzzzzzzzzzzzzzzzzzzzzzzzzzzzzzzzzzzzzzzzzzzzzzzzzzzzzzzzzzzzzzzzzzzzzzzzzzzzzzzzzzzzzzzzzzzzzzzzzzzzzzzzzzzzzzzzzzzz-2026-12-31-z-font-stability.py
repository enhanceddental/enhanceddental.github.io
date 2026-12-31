"""31 Dec 2026: text no longer jumps while the web fonts load (27 of 234 pages were over Google's 0.1 layout-shift limit on a
slow phone connection).
1. Stand-in system fonts are scaled to the width of the web fonts, so lines break in the same place before and after loading.
   Ratios: Latin measured from the font files against Arial/Times metrics, Arabic measured in Chrome on Windows against Tahoma.
2. The fonts of the first screen are preloaded in each language.
3. The large faint decorative word behind the page title moves from text to CSS, so screen readers and text extractors skip it.
Idempotent; stops the build on a missing anchor."""
import sys, re, pathlib

root = pathlib.Path(sys.argv[1])
css_path = root / "assets/css/site.css"
css = css_path.read_text(encoding="utf-8")
MARK = "/* size-matched stand-in fonts */"
AR = "unicode-range:U+0600-06FF,U+0750-077F"
if MARK not in css:
    def face(name, local, size, extra=""):
        src = ",".join(f'local("{x}")' for x in local)
        return f'@font-face{{font-family:"{name}";src:{src};size-adjust:{size}%{extra}}}\n'
    sans, serif = ["Arial", "ArialMT", "Roboto", "Liberation Sans"], ["Times New Roman", "TimesNewRomanPSMT", "Liberation Serif"]
    faces = MARK + "\n" + "".join([
        face("Jost Standin", sans, 93.4, ";font-weight:300"), face("Jost Standin", sans, 90, ";font-weight:400"),
        face("Jost Standin", sans, 94, ";font-weight:500"),
        face("Bodoni Standin", serif, 113.7, ";font-weight:400"), face("Bodoni Standin", serif, 115.4, ";font-weight:500"),
        face("Bodoni Standin", ["Times New Roman Italic", "TimesNewRomanPS-ItalicMT", "Liberation Serif Italic"], 107, ";font-weight:400;font-style:italic"),
        face("Plex Arabic Standin", ["Tahoma"], 88.7, ";font-weight:300;" + AR), face("Plex Arabic Standin", ["Tahoma"], 89.2, ";font-weight:400;" + AR),
        face("Plex Arabic Standin", ["Tahoma"], 91.8, ";font-weight:500;" + AR),
        face("Alexandria Standin", ["Tahoma Bold", "Tahoma-Bold"], 100.3, ";font-weight:600;" + AR),
    ])
    for old, new in [
        ('--f-body-ar:"IBM Plex Sans Arabic","Jost",Tahoma', '--f-body-ar:"IBM Plex Sans Arabic","Jost","Plex Arabic Standin","Jost Standin",Tahoma'),
        ('--f-display-ar:"Alexandria","Jost",', '--f-display-ar:"Alexandria","Jost","Alexandria Standin","Jost Standin",'),
        ('--f-body-lat:"Jost","Helvetica Neue"', '--f-body-lat:"Jost","Jost Standin","Helvetica Neue"'),
        ('--f-body-lat:"Jost","Jost Cyrillic",', '--f-body-lat:"Jost","Jost Cyrillic","Jost Standin",'),
        ('--f-display-lat:"Bodoni Moda","Bodoni 72"', '--f-display-lat:"Bodoni Moda","Bodoni Standin","Bodoni 72"'),
    ]:
        if css.count(old) != 1: raise SystemExit(f"font stability: {css.count(old)} matches for {old}")
        css = css.replace(old, new)
    css = faces + css + "\n.ghost:before{content:attr(data-word)}\n"
    css_path.write_text(css, encoding="utf-8")

PRELOAD = {"ar": ["ibm-plex-sans-arabic-arabic-400-normal", "jost-latin-300-normal"],
           "ru": ["jost-cyrillic-300-normal", "jost-latin-300-normal"], "hi": ["mukta-devanagari-400-normal"]}
LINK = re.compile(r'<link rel="preload" href="([^"]*assets/fonts/)[^"]+" as="font" type="font/woff2" crossorigin>')
pages = words = 0
for p in root.rglob("*.html"):
    s = old = p.read_text(encoding="utf-8")
    links = list(LINK.finditer(s))
    if links:
        lang = p.relative_to(root).parts[0] if p.parent != root else "ar"
        add = "".join(f'<link rel="preload" href="{links[0][1]}{f}.woff2" as="font" type="font/woff2" crossorigin>'
                      for f in PRELOAD.get(lang, ["jost-latin-300-normal", "jost-latin-500-normal"]) if f"{f}.woff2" not in s)
        s = s[:links[-1].end()] + add + s[links[-1].end():]
    s, n = re.subn(r'<div class="ghost" aria-hidden="true">([^<]+)</div>', r'<div class="ghost" aria-hidden="true" data-word="\1"></div>', s)
    words += n
    if s != old: p.write_text(s, encoding="utf-8"); pages += 1
print(f"font stability: {pages} pages, {words} decorative words moved to CSS")

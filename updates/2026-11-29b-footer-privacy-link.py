# Idempotent patch (29 Nov 2026): add a small privacy-policy link at the end of the footer contact column on every page
import pathlib, sys
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
ANCHOR = '</ul></div>\n</div>\n<div class="legal">'
n = 0
for f in root.rglob("*.html"):
    if f.name == "privacy.html" and f.parent == root:
        continue
    s = f.read_text(encoding="utf-8")
    i = s.rfind(ANCHOR)
    if i < 0 or 'class="foot-privacy"' in s:
        continue
    rel = f.relative_to(root)
    up = "../" * (len(rel.parts) - 1)
    label = "Privacy Policy" if rel.parts[0] == "en" else "سياسة الخصوصية"
    li = '<li><a class="foot-privacy" href="' + up + 'privacy.html" style="font-size:.82em;opacity:.7">' + label + '</a></li>'
    s = s[:i] + li + s[i:]
    f.write_text(s, encoding="utf-8")
    n += 1
print("footer privacy link added to", n, "pages")

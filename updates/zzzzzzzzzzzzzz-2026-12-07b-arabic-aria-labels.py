# Idempotent patch (7 Dec 2026, owner-approved site audit).
# Accessibility: on Arabic pages (<html lang="ar">) the screen-reader labels were English
# ("Menu", "Main", "Quick contact", "Breadcrumb", "5/5"). Translate them. Invisible to sighted users,
# no layout or design change. English pages (/en/) are untouched.
# Rollback: delete this file and redeploy.
import os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"
MAP = {
    'aria-label="Menu"': 'aria-label="القائمة"',
    'aria-label="Main"': 'aria-label="التنقل الرئيسي"',
    'aria-label="Quick contact"': 'aria-label="تواصل سريع"',
    'aria-label="Breadcrumb"': 'aria-label="مسار التصفح"',
    'aria-label="5/5"': 'aria-label="5 من 5"',
}
n = 0
for d, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith(".html"):
            continue
        p = os.path.join(d, f)
        s = open(p, encoding="utf-8").read()
        if not re.search(r'<html[^>]*\blang="ar"', s):
            continue
        t = s
        for old, new in MAP.items():
            t = t.replace(old, new)
        if t != s:
            open(p, "w", encoding="utf-8").write(t); n += 1
print("arabic aria-labels updated in", n, "files")

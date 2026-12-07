# Idempotent patch (7 Dec 2026, owner-approved "do fix 3").
# Emergency page: visible H1 now matches the title and the searches seen in Search Console
# ("طوارئ اسنان 24 ساعة اكتوبر", positions 7-19) and names both areas served.
# Text only: same <h1 class="display h1">, no design change.
# Rollback: delete this file and redeploy.
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
p = root / "emergency-dental-care.html"
OLD = '<h1 class="display h1">طوارئ الأسنان</h1>'
NEW = '<h1 class="display h1">طوارئ أسنان 24 ساعة في 6 أكتوبر والشيخ زايد</h1>'
if not p.exists():
    print("emergency-h1: missing", p)
else:
    s = p.read_text(encoding="utf-8")
    if NEW in s:
        print("emergency-h1: unchanged")
    elif OLD in s:
        p.write_text(s.replace(OLD, NEW, 1), encoding="utf-8")
        print("emergency-h1: updated")
    else:
        print("emergency-h1: pattern not found")

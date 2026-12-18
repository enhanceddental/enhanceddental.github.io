"""Add the clinic's own Yellow Pages Egypt profile to schema sameAs and llms.txt.

The profile (711093) shows the clinic's correct name, Westgate address and
WhatsApp number, so it helps search and AI tools tie the listings to one clinic.
Idempotent.
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
YP = "https://yellowpages.com.eg/en/profile/enhanced-dental-clinic/711093"
OLD = '"https://www.youtube.com/@EnhancedClinic"]'
NEW = '"https://www.youtube.com/@EnhancedClinic", "' + YP + '"]'
n = 0
for f in root.rglob("*.html"):
    s = f.read_text(encoding="utf-8")
    if YP in s or OLD not in s:
        continue
    f.write_text(s.replace(OLD, NEW), encoding="utf-8")
    n += 1
llms = root / "llms.txt"
if llms.exists():
    s = llms.read_text(encoding="utf-8")
    line = "- YouTube: https://www.youtube.com/@EnhancedClinic\n"
    if YP not in s and line in s:
        llms.write_text(s.replace(line, line + "- Yellow Pages Egypt: " + YP + "\n"), encoding="utf-8")
        n += 1
print("yellowpages sameAs:", n, "files")

"""The general dentistry page named the address but linked no area page; link the 6th of October page from its visit section (AR/EN)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from guide_page_lib import Release
r = Release(sys.argv[1], "general-dentistry-area", "2026-12-31")
for path, head, line in (
        ("general-dentistry.html", "<h2>زيارة العيادة</h2><ul>", '<li><a href="dentist-6th-of-october.html">دكتور أسنان في 6 أكتوبر: المواعيد والطريق للعيادة</a></li>'),
        ("en/general-dentistry.html", "<h2>Visiting the clinic</h2><ul>", '<li><a href="dentist-6th-of-october.html">Dentist in 6th of October: hours and how to reach us</a></li>')):
    s = r.read(path)
    if line in s: continue
    if s.count(head) != 1: sys.exit(f"general-dentistry-area: anchor missing in {path}")
    r.write(path, s.replace(head, head + line))
print("general-dentistry-area: linked")

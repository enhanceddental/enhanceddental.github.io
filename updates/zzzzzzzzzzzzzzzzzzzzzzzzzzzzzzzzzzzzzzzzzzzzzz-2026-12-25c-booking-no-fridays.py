"""24 Dec 2026: the booking form accepted Fridays, when the clinic is closed. A Friday now shows a short message
instead of opening WhatsApp. Idempotent; stops the build if the form code has changed."""
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "assets/js/site.js"
s = p.read_text(encoding="utf-8")
ANCHOR = "      err.textContent = '';\n      var msg = ar\n"
NEW = ("      if (date && new Date(date + 'T12:00:00').getDay() === 5) { err.textContent = ar ? 'العيادة إجازة يوم الجمعة. من فضلك اختار يوم من السبت للخميس.' : "
       "'The clinic is closed on Fridays. Please choose a day from Saturday to Thursday.'; dateEl.focus(); return; }\n")
if NEW not in s:
    if s.count(ANCHOR) != 1:
        raise SystemExit("booking-no-fridays: form code changed, anchor not found once")
    p.write_text(s.replace(ANCHOR, NEW + ANCHOR), encoding="utf-8")
print("booking-no-fridays: done")

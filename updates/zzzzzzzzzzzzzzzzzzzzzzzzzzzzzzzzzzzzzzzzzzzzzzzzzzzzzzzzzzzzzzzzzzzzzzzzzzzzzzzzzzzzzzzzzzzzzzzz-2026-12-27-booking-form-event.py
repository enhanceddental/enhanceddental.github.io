#!/usr/bin/env python3
"""Count booking-form sends on their own in Google Analytics (event booking_form_send),
so form bookings can be told apart from plain WhatsApp taps. No patient details are sent:
the event carries only the page language. Idempotent."""
import sys, os
root = sys.argv[1]
p = os.path.join(root, "assets/js/site.js")
s = open(p, encoding="utf-8").read()
old = "      send.onclick = function (ev) {\n        ev.preventDefault();\n"
new = old + "        if (window.gtag) { gtag('event', 'booking_form_send', { language: ar ? 'ar' : 'en' }); }\n"
if "booking_form_send" not in s and old in s:
    s = s.replace(old, new, 1)
    open(p, "w", encoding="utf-8").write(s)
    print("booking-form-event: added")
else:
    print("booking-form-event: nothing to do")

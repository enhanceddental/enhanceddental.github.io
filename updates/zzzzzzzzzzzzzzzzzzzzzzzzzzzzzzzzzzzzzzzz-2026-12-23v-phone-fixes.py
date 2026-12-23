"""23 Dec 2026, website audit, phone fixes approved by the owner:
1. Eight pages scrolled sideways on phones, the English homepage and booking page among them; their columns and long buttons now fit.
2. The booking form opens WhatsApp in one tap. The old second button stays as a fallback.
Idempotent; stops the build on a missing anchor."""
import sys, pathlib

root = pathlib.Path(sys.argv[1])
changed = []


def once(s, old, new, what):
    if new in s: return s
    if s.count(old) != 1: raise SystemExit(f"phone-fixes: {what}: expected 1 match, got {s.count(old)}: {old[:60]!r}")
    return s.replace(old, new)


def edit(rel, fn):
    p = root / rel
    old = p.read_text(encoding="utf-8")
    new = fn(old)
    if new != old:
        p.write_text(new, encoding="utf-8")
        changed.append(rel)


MOBILE = ("/* Phones: columns may shrink and long buttons wrap, so no page scrolls sideways */\n"
          "@media (max-width:700px){.split>*,.detail>*,.reviews-top>*{min-width:0}main .btn{white-space:normal;text-align:center;line-height:1.5}}")
SUBMIT = '<button class="btn btn-gold" type="submit">'


def form(button, new_button, heading, new_heading):
    def fn(s):
        s = once(s, f"{SUBMIT}{button}</button>", f"{SUBMIT}{new_button}</button>", "submit button")
        return once(s, f"<h2>{heading}</h2>", f"<h2>{new_heading}</h2>", "result heading")
    return fn


edit("assets/css/site.css", lambda s: s if MOBILE in s else s.rstrip() + "\n" + MOBILE + "\n")
edit("assets/js/site.js", lambda s: once(s, "out.querySelector('a.send').focus({ preventScroll: true });",
     "send.focus({ preventScroll: true });\n      send.click(); /* opens WhatsApp in the same tap and is counted like a normal WhatsApp click */", "booking script"))
edit("book.html", form("جهّز رسالة الواتساب", "ابعت الحجز على واتساب", "رسالتك جاهزة", "لو واتساب مفتحش، اضغط الزر تحت"))
edit("en/book.html", form("Prepare my WhatsApp message", "Send on WhatsApp", "Your message is ready", "If WhatsApp didn&#x27;t open, tap the button below"))
print(f"phone-fixes: {len(changed)} files changed: {', '.join(changed)}")

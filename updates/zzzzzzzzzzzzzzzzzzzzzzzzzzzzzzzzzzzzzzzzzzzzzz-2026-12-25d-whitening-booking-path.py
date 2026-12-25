"""25 Dec 2026, approved by the owner. Makes the eight whitening pages lead to a whitening conversation:
1. every WhatsApp button on them opens a message about whitening (no source tag, per the 4 Dec rule);
2. the first screen gets the published price and a WhatsApp button;
3. the real before/after photos move up, right after "At a glance" on the main pages;
4. one consistent answer to "how long does it last" and "how long does sensitivity last".
Page titles, H1s and prices are untouched. Idempotent; stops the build on a missing anchor."""
import re, sys, pathlib
from urllib.parse import quote

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
MARK = "<!--whitening-cta-->"

AR_GENERIC, EN_GENERIC = "أهلاً، عايز أحجز ميعاد", "Hello, I'd like to book an appointment"
MSG = {
 "teeth-whitening": ("أهلاً، أود حجز موعد لتبييض الأسنان", "Hello, I'd like to book a teeth whitening appointment"),
 "whitening-cost": ("أهلاً، أود معرفة سعر تبييض الأسنان وحجز موعد", "Hello, I'd like to ask about teeth whitening prices and book a visit"),
 "teeth-whitening-what-to-expect": ("أهلاً، أود معرفة هل تبييض الأسنان مناسب لي", "Hello, I'd like to know if teeth whitening is suitable for me"),
 "sensitivity-after-teeth-whitening": ("أهلاً، لدي سؤال عن الحساسية بعد تبييض الأسنان", "Hello, I have a question about sensitivity after teeth whitening"),
}
LINE = ("من 3,000 جنيه في العيادة، وغالبًا جلسة واحدة. السعر النهائي بعد الكشف.",
        "From EGP 3,000 in the clinic, usually one session. Final price after an examination.")
BTN = ("احجز التبييض على واتساب", "Book your whitening")
ASK = ("اسألنا على واتساب", "Ask us on WhatsApp")

AR_LAST = "التبييض مش دايم. النتيجة غالبًا بتفضل من كام شهر لكام سنة، حسب عاداتك. القهوة والشاي والتدخين بيقللوا مدتها، والعناية وتنظيف الجير بانتظام بيحافظوا عليها."
EN_LAST = "Whitening is not permanent. Results usually last from a few months to a few years, depending on your habits. Coffee, tea and smoking shorten it, and good care with regular cleaning helps it last."
TEXT = {  # (old, new): replaced everywhere in the file, so the page and its FAQ data stay identical
 "teeth-whitening.html": [("مع العادات الصحيحة وتنظيف الجير بانتظام، النتيجة بتفضل فترة طويلة، والقهوة والشاي والتدخين بيقللوا مدتها.", AR_LAST)],
 "en/teeth-whitening.html": [
  (r"RE:With good habits and regular cleaning, results typically last a long time\.[^<\"]*", EN_LAST),
  ("Temporary tooth sensitivity or gum irritation for a few days, which", "Temporary tooth sensitivity or gum irritation, often for a day or two, which")],
 "en/whitening-cost.html": [
  ("It varies. Avoiding heavy staining from coffee, tea and smoking and following the aftercare helps the result last longer.", EN_LAST),
  ("Temporary sensitivity for a few days is common", "Temporary sensitivity, often for a day or two, is common")],
}

def must(ok, what):
    if not ok: raise SystemExit("whitening booking path: " + what)

n = 0
for slug, msgs in MSG.items():
    for en in (0, 1):
        rel = ("en/" if en else "") + slug + ".html"
        p = root / rel; s = old = p.read_text(encoding="utf-8")
        href = "https://wa.me/201033522085?text=" + quote(msgs[en], safe="")
        generic = quote(EN_GENERIC if en else AR_GENERIC, safe="")
        s = re.sub(r'https://wa\.me/201033522085\?text=' + re.escape(generic) + r'[^"]*', lambda m: href, s)
        must(s.count(href) >= 4, f"expected 4 WhatsApp links in {rel}")
        if MARK not in s:
            icon = re.search(r'<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12\.04.*?</svg>', s, re.S)
            m = re.search(r'(<section class="page-hero">.*?<p class="lead">.*?</p>)(</div><div class="ghost")', s, re.S)
            must(icon and m, f"hero not found in {rel}")
            is_q = slug.startswith("sensitivity")
            price = "" if is_q or slug == "whitening-cost" else f'<p class="muted" style="margin:18px 0 0">{LINE[en]}</p>'
            cta = (f'{MARK}{price}<div class="ctas" style="margin-top:26px"><a class="btn btn-gold" href="{href}" target="_blank" rel="noopener">'
                   f'{icon.group(0)} {(ASK if is_q else BTN)[en]}</a></div>')
            s = s[:m.end(1)] + cta + s[m.start(2):]
        if slug == "teeth-whitening":
            b = re.search(r'<!--case-photos-->.*?</figure></div><p class="muted"[^>]*>.*?</p>', s, re.S)
            g = re.search(r'<!--aeo-glance-->.*?</dl>', s, re.S)
            must(b and g, f"case photos or summary not found in {rel}")
            if b.start() != g.end():
                must(b.start() > g.end(), f"unexpected order in {rel}")
                s = s[:g.end()] + b.group(0) + s[g.end():b.start()] + s[b.end():]
        for a, z in TEXT.get(rel, []):
            if z in s and not a.startswith("RE:"):
                s = s.replace(a, z)
            elif a.startswith("RE:"):
                s, k = re.subn(a[3:], lambda m: z, s); must(k or z in s, f"text not found in {rel}")
            else:
                must(a in s, f"text not found in {rel}: {a[:40]}"); s = s.replace(a, z)
        if s != old: p.write_text(s, encoding="utf-8"); n += 1
print("whitening booking path: updated", n, "pages")

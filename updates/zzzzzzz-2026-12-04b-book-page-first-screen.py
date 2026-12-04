#!/usr/bin/env python3
"""Booking page first screen (AR + EN). Every Meta ad click lands on book.html on a
phone; GA4 (27 Nov - 4 Dec 2026) showed 66 paid sessions, 6 engaged, 0 leads,
because the first screen had only a heading and the form started two screens down.
Adds a WhatsApp button (5.0 from 301 Google reviews per the Business Profile, 4 Dec 2026), a call link and three trust points under the lead, and an
anchor to the form. Links use wa.me / tel: so the existing GA4 and Meta Pixel
click tracking (click_whatsapp, click_call, generate_lead, Contact) fires as is.
Idempotent."""
import os, sys

root = sys.argv[1] if len(sys.argv) > 1 else "public"
MARK = "<!--book-first-screen-->"
WA_AR = ("https://wa.me/201033522085?text=%D8%A3%D9%87%D9%84%D8%A7%D9%8B%D8%8C%20%D8%B9%D8%A7%D9%8A%D8%B2%20"
         "%D8%A3%D8%AD%D8%AC%D8%B2%20%D9%85%D9%8A%D8%B9%D8%A7%D8%AF%20%28%D9%85%D9%86%20%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9%29")
WA_EN = "https://wa.me/201033522085?text=Hello%2C%20I%27d%20like%20to%20book%20an%20appointment%20(via%20website)"
WA_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2'
          'a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9'
          'c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6'
          '.5-.1 1.5-.6 1.7-1.2s.2-1.1.1-1.2-.2-.2-.5-.3z"/></svg>')

BLOCK = {
 "ar": ('<div class="book-quick" style="margin-top:26px">'
        '<a class="btn btn-gold" href="%s" target="_blank" rel="noopener">%s ابعتلنا على واتساب دلوقتي</a>'
        '<p style="margin:14px 0 0"><a href="tel:+201033522085" style="color:var(--gold-hi)">أو كلّمنا: <span class="ltr">010 33522085</span></a></p>'
        '<ul style="list-style:none;padding:0;margin:20px 0 0;display:grid;gap:8px;color:var(--cream)">'
        '<li>★ تقييم 5.0 على جوجل من أكتر من 300 مريض</li><li>✓ أخصائي لكل علاج</li><li>✓ السعر بتعرفه مكتوب قبل أي علاج</li></ul>'
        '<p class="muted" style="margin:18px 0 0"><a href="#name" style="color:var(--gold)">أو املأ بياناتك هنا ↓</a></p></div>') % (WA_AR, WA_SVG),
 "en": ('<div class="book-quick" style="margin-top:26px">'
        '<a class="btn btn-gold" href="%s" target="_blank" rel="noopener">%s Message us on WhatsApp now</a>'
        '<p style="margin:14px 0 0"><a href="tel:+201033522085" style="color:var(--gold-hi)">Or call: <span class="ltr">010 33522085</span></a></p>'
        '<ul style="list-style:none;padding:0;margin:20px 0 0;display:grid;gap:8px;color:var(--cream)">'
        '<li>★ Rated 5.0 on Google by 300+ patients</li><li>✓ A specialist for every treatment</li><li>✓ Your price in writing before any treatment</li></ul>'
        '<p class="muted" style="margin:18px 0 0"><a href="#name" style="color:var(--gold)">Or fill in your details below ↓</a></p></div>') % (WA_EN, WA_SVG),
}

for page, lang in (("book.html", "ar"), ("en/book.html", "en")):
    p = os.path.join(root, page)
    if not os.path.exists(p):
        continue
    s = open(p, encoding="utf-8").read()
    if MARK in s:
        continue
    i = s.find('<section class="page-hero">')
    j = s.find("</p>", s.find('<p class="lead">', i)) if i >= 0 else -1
    if j < 0:
        continue
    j += len("</p>")
    s = s[:j] + MARK + BLOCK[lang] + s[j:]
    open(p, "w", encoding="utf-8").write(s)
print("book page first screen added")

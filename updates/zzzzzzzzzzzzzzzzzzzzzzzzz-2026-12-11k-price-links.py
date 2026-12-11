"""Arabic price searches and wisdom-tooth aftercare (AR + EN). Idempotent.
Search Console (30 days to 11 Dec): Arabic price searches for root canal, whitening and scaling
sit on pages 5 to 10, and the Arabic aftercare page ranks 70 to 97 while the English one ranks 2 to 6.
- Prices page: the notes cell for scaling, whitening and root canal links to that treatment's
  price page, so the site's most-linked page passes weight to the price pages.
- Emergency page, "bleeding after an extraction" list: one line linking to the aftercare guide.
- Veneers price page H1 states the price shown in its own table (5,000 per tooth)."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
S = ' · <a href="%s">%s</a>'
edits = {
  "dental-prices.html": [
    ("حسب كمية الجير</td>", "حسب كمية الجير" + S % ("scaling-cost.html", "تفاصيل سعر تنظيف الجير") + "</td>"),
    ("السعر النهائي بعد كشف سريع</td>", "السعر النهائي بعد كشف سريع" + S % ("whitening-cost.html", "تفاصيل سعر تبييض الأسنان") + "</td>"),
    ("حسب السن وعدد القنوات</td>", "حسب السن وعدد القنوات" + S % ("root-canal-cost.html", "تفاصيل سعر حشو العصب") + "</td>"),
  ],
  "en/dental-prices.html": [
    ("Depends on the amount of tartar</td>", "Depends on the amount of tartar" + S % ("scaling-cost.html", "Scaling price details") + "</td>"),
    ("Final price after a quick check</td>", "Final price after a quick check" + S % ("whitening-cost.html", "Whitening price details") + "</td>"),
    ("Depends on the tooth and number of canals</td>", "Depends on the tooth and number of canals" + S % ("root-canal-cost.html", "Root canal price details") + "</td>"),
  ],
  "emergency-dental-care.html": [
    ("<li>إذا استمر النزيف بعد ساعة من الضغط القوي، فاتصل بخط الطوارئ.</li>",
     "<li>إذا استمر النزيف بعد ساعة من الضغط القوي، فاتصل بخط الطوارئ.</li>"
     '<li>التعليمات الكاملة للأيام الأولى: <a href="after-wisdom-tooth-removal.html">ماذا أفعل بعد خلع ضرس العقل؟</a></li>'),
  ],
  "en/emergency-dental-care.html": [
    ("<li>If it is still bleeding after an hour of firm pressure, call our emergency line.</li>",
     "<li>If it is still bleeding after an hour of firm pressure, call our emergency line.</li>"
     '<li>Full instructions for the first days: <a href="after-wisdom-tooth-removal.html">what to do after wisdom tooth removal</a>.</li>'),
  ],
  "veneers-cost.html": [('<h1 class="display h1">سعر الفينير</h1>', '<h1 class="display h1">سعر الفينير: 5,000 جنيه للسن</h1>')],
  "en/veneers-cost.html": [('<h1 class="display h1">Veneer Cost</h1>', '<h1 class="display h1">Veneer Cost: EGP 5,000 per Tooth</h1>')],
}
for rel, pairs in edits.items():
    p = root / rel
    if not p.exists(): print(rel, "missing"); continue
    s = p.read_text(encoding="utf-8"); o = s
    for old, new in pairs:
        if new in s: continue
        if s.count(old) != 1: print(rel, "SKIP", s.count(old), old[:40]); continue
        s = s.replace(old, new)
    if s != o: p.write_text(s, encoding="utf-8"); print(rel, "updated")
    else: print(rel, "unchanged")

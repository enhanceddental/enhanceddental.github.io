"""English 'after wisdom tooth removal' page: open with a short answer (from the page's
own steps) so the search result and AI answers get the advice up front. Idempotent."""
import sys, pathlib
p = pathlib.Path(sys.argv[1]) / "en" / "after-wisdom-tooth-removal.html"
old = '<p class="lead">The first two days after a wisdom tooth extraction matter most for healing. Here is the general guidance that helps, always alongside your own dentist&#x27;s instructions.</p>'
new = ('<p class="lead">In short: on the first day, bite on the gauze until the bleeding stops, '
       'don&#x27;t rinse, spit, smoke or use a straw for 24 hours, eat soft cool food on the other side, '
       'and use a cold compress on the cheek. Swelling often peaks on day two or three. Call your dentist '
       'if bleeding won&#x27;t stop with pressure or pain gets worse after day three. Always follow your own '
       'dentist&#x27;s instructions.</p>')
s = p.read_text(encoding="utf-8")
if old in s:
    s = s.replace(old, new, 1); p.write_text(s, encoding="utf-8"); print("wisdom EN lead: replaced")
elif new in s:
    print("wisdom EN lead: already")
else:
    raise SystemExit("wisdom EN lead: text not found")

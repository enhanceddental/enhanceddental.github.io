"""Keep patient details out of analytics.

The booking form used to put the patient's name, mobile, treatment and notes in
the href of the "Send on WhatsApp" link. The site's click tracking and Google
Analytics' own outbound-click tracking both read that href, so the details were
sent to Google. Now the link keeps a clean address, the full message is opened
only at the moment of the click, and click tracking never sends query strings.

Safe to run more than once. Stops the deploy if the code it patches has changed.
"""
import pathlib
import sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")


def swap(text, old, new, where):
    if new in text:
        return text
    if text.count(old) != 1:
        sys.exit("booking-privacy: expected code not found once in %s" % where)
    return text.replace(old, new)


js = root / "assets/js/site.js"
s = js.read_text(encoding="utf-8")
s = swap(
    s,
    "out.querySelector('a.send').href = 'https://wa.me/' + wa + '?text=' + encodeURIComponent(msg);",
    """/* Patient details stay out of the link address: analytics reads link addresses. */
      var send = out.querySelector('a.send');
      send.href = 'https://wa.me/' + wa;
      send.onclick = function (ev) {
        ev.preventDefault();
        var url = 'https://wa.me/' + wa + '?text=' + encodeURIComponent(msg);
        var w = window.open(url, '_blank');
        if (w) { w.opener = null; } else { window.location.href = url; }
      };""",
    js,
)
js.write_text(s, encoding="utf-8")

pages = 0
for p in sorted(root.rglob("*.html")):
    s = t = p.read_text(encoding="utf-8")
    if "gtag('event',ev," in t:
        t = swap(t, "{link_url:h}", "{link_url:h.split('?')[0]}", p)
    if '<form class="book' in t:
        # Without JavaScript a plain form would put the details in the page address.
        t = swap(t, '<form class="book on-ivory" data-wa', '<form class="book on-ivory" method="dialog" data-wa', p)
    if t != s:
        p.write_text(t, encoding="utf-8")
        pages += 1

# Build diagnostics do not belong on the public site.
(root / "build-info.txt").unlink(missing_ok=True)
print("booking-privacy: %d pages updated" % pages)

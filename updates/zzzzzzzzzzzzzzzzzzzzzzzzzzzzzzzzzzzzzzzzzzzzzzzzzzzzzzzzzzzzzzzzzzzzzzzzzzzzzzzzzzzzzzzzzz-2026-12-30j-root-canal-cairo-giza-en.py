"""English root canal page gets the Cairo and Giza answer the Arabic page already has
(owner-approved wording, Dec 28): where the clinic is, who treats, rubber dam, crown price,
retreatment. Same facts as the Arabic section and the price page. Idempotent; stops if the anchor is missing."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
p = root / "en" / "root-canal-treatment.html"
s = p.read_text(encoding="utf-8")
MARK = "<!--rc-cairo-giza-en-->"
if MARK not in s:
    A = "<h2>Visiting the clinic</h2>"
    if s.count(A) != 1: sys.exit("rc giza en: anchor found %d times" % s.count(A))
    G = 'style="color:var(--gold)"'
    sec = (MARK + "<h2>Looking for a root canal dentist in Cairo or Giza?</h2>"
        "<p>We are in 6th of October City, Giza, on the west side of Greater Cairo and next to Sheikh Zayed. "
        "Before you book with any dentist, ask these four questions. Here are our answers:</p><ul>"
        f'<li><strong>Who will do the treatment, and what is their specialty?</strong> Dr. Momen Gabr, endodontist, MSc and PhD from Ain Shams University. <a href="dr-momen-gabr.html" {G}>Dr. Momen&#x27;s page</a>.</li>'
        "<li><strong>Do you use a rubber dam?</strong> Yes, so saliva and bacteria stay out of the canals during treatment.</li>"
        f'<li><strong>Does the price include the crown?</strong> No, the crown is priced separately. A root canal starts from EGP 3,000, and with a crown for a back tooth from EGP 6,400. <a href="root-canal-cost.html" {G}>Price details</a>.</li>'
        f'<li><strong>Can you redo an old root canal?</strong> We examine and take an X-ray first, then tell you whether retreatment will help. <a href="root-canal-retreatment.html" {G}>Root canal retreatment</a>.</li>'
        "</ul>")
    s = s.replace(A, sec + A, 1)
    p.write_text(s, encoding="utf-8")
    print("root canal Cairo/Giza answer: added to EN page")
else:
    print("root canal Cairo/Giza answer: already there")

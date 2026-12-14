"""Home pages (AR + EN): one FAQ question for visitors to Egypt, linking the visitors page.
Facts are copied from the visitors page. Idempotent: skips a page that already links the visitors page in its FAQ."""
import sys, os, re, json

root = sys.argv[1] if len(sys.argv) > 1 else "public"
LINK = "dental-care-for-visitors-to-egypt.html"

PAGES = {
    "en/index.html": {
        "after_q": "Is there a good dental clinic near Sheikh Zayed?",
        "q": "I'm visiting Egypt. Can I see a dentist at Enhanced?",
        "a": "Yes. Enhanced sees patients in Arabic and English, and visitors pay the same prices as Egyptian patients, by card or in cash in Egyptian pounds, US dollars or euros. Send your travel dates on WhatsApp when you book, so the dentist can tell you what fits your stay.",
        "link_text": "Dental care for visitors to Egypt",
    },
    "index.html": {
        "after_q": "فيه عيادة أسنان كويسة قريبة من الشيخ زايد؟",
        "q": "جاي مصر زيارة، ينفع أكشف عندكم؟",
        "a": "أيوه. عيادة إنهانسد بتستقبل المرضى بالعربي والإنجليزي، والزوار بيدفعوا نفس أسعار المرضى المصريين، بالكارت أو كاش بالجنيه أو الدولار أو اليورو. ابعتلنا مواعيد إجازتك على واتساب وانت بتحجز، علشان الدكتور يقولك إيه اللي يلحق في المدة دي.",
        "link_text": "علاج الأسنان في إجازتك في مصر",
    },
}

for rel, p in PAGES.items():
    path = os.path.join(root, rel)
    if not os.path.exists(path):
        print("missing", rel); continue
    s = open(path, encoding="utf-8").read()
    if "<summary>" + p["q"] + "</summary>" in s:
        print("already", rel); continue
    anchor = "<summary>" + p["after_q"] + "</summary>"
    i = s.find(anchor)
    if i < 0:
        print("anchor not found", rel); continue
    j = s.find("</details>", i)
    if j < 0:
        print("no details end", rel); continue
    j += len("</details>")
    item = '<details><summary>%s</summary><p>%s <a href="%s">%s</a>.</p></details>' % (p["q"], p["a"], LINK, p["link_text"])
    s = s[:j] + item + s[j:]

    # FAQPage structured data: add the same question after the same one
    def fix_ld(m):
        txt = m.group(1)
        if '"FAQPage"' not in txt:
            return m.group(0)
        data = json.loads(txt)
        ents = data.get("mainEntity", [])
        if any(e.get("name") == p["q"] for e in ents):
            return m.group(0)
        idx = next((k for k, e in enumerate(ents) if e.get("name") == p["after_q"]), len(ents) - 1)
        ents.insert(idx + 1, {"@type": "Question", "name": p["q"],
                              "acceptedAnswer": {"@type": "Answer", "text": p["a"] + " " + p["link_text"] + "."}})
        return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"
    s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix_ld, s, flags=re.S)
    open(path, "w", encoding="utf-8").write(s)
    print("updated", rel)

"""Quiet links to the visitors page from relevant pages (AR + EN). Idempotent."""
import sys, os
root = sys.argv[1]
SLUG = "dental-care-for-visitors-to-egypt.html"
EN = "Visiting Egypt? Dental care for visitors"
AR = "زيارة لمصر؟ علاج الأسنان في إجازتك"

def edit(rel, fn):
    p = os.path.join(root, rel)
    if not os.path.exists(p):
        print("skip missing", rel); return
    s = open(p, encoding="utf-8").read()
    if 'href="%s"' % SLUG in s:
        return
    n = fn(s)
    if n == s:
        print("WARN no anchor", rel); return
    open(p, "w", encoding="utf-8").write(n)

def li_after_readnext(label, heads):
    def f(s):
        for h in heads:
            key = "<h2>%s</h2><ul>" % h
            i = s.find(key)
            if i != -1:
                j = s.find("</ul>", i)
                return s[:j] + '<li><a href="%s">%s</a></li>' % (SLUG, label) + s[j:]
        return s
    return f

def gold_before_updated(label):
    def f(s):
        key = '<p class="muted" style="margin-top:28px"><time'
        i = s.find(key)
        if i == -1:
            return s
        return s[:i] + '<p><a href="%s" style="color:var(--gold)">%s</a></p>' % (SLUG, label) + s[i:]
    return f

for rel in ["en/emergency-dental-care.html", "en/veneers-cost.html", "en/how-to-choose-a-dentist-6th-of-october.html"]:
    edit(rel, li_after_readnext(EN, ["Read next"]))
for rel in ["emergency-dental-care.html", "veneers-cost.html", "how-to-choose-a-dentist-6th-of-october.html"]:
    edit(rel, li_after_readnext(AR, ["اقرأ أيضًا", "اقرأ كمان"]))
edit("en/dental-implant-cost.html", gold_before_updated(EN))
edit("dental-implant-cost.html", gold_before_updated(AR))

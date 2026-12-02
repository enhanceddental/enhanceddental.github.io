import sys,os,re
root=sys.argv[1] if len(sys.argv)>1 else "public"
R=[
("يوميًا · من 2 الظهر لـ 10 بالليل","السبت – الخميس · من 2 الظهر لـ 10 بالليل"),
("مفتوحين يوميًا من 2 الظهر لـ 10 بالليل","مفتوحين من السبت للخميس من 2 الظهر لـ 10 بالليل"),
("مفتوحين يوميًا من 2 الظهر لحد 10 بالليل","مفتوحين من السبت للخميس من 2 الظهر لحد 10 بالليل"),
("مفتوحين كل يوم من 2 الظهر لـ 10 بالليل","مفتوحين من السبت للخميس من 2 الظهر لـ 10 بالليل"),
("مفتوحين كل يوم من 2 الضهر لـ 10 بالليل","مفتوحين من السبت للخميس من 2 الضهر لـ 10 بالليل"),
("مفتوحين يوميًا من 2 لـ 10 م","مفتوحين من السبت للخميس من 2 لـ 10 م"),
("مفتوحين يوميًا 2–10 م","مفتوحين السبت–الخميس 2–10 م"),
("مفتوحين يوميًا لحد 10 بالليل","مفتوحين من السبت للخميس لحد 10 بالليل"),
("(يوميًا من 2 لـ 10 م)","(السبت–الخميس من 2 لـ 10 م)"),
("يوميًا من 2 الظهر لـ 10 بالليل","من السبت للخميس من 2 الظهر لـ 10 بالليل"),
("يوميًا 2–10م","السبت–الخميس 2–10م"),
("مفتوحين كل يوم","مفتوحين من السبت للخميس"),
("مفتوحين يوميًا","مفتوحين من السبت للخميس"),
("</strong>Open daily</div>","</strong>Open Sat – Thu</div>"),
("Daily · 2:00 PM – 10:00 PM","Sat–Thu · 2:00 PM – 10:00 PM"),
("Open daily 2:00 PM – 10:00 PM","Open Saturday–Thursday 2:00 PM – 10:00 PM (closed Friday)"),
("Open daily from 2 PM to 10 PM","Open Saturday to Thursday, 2 PM to 10 PM"),
("Daily from 2 PM to 10 PM","Saturday to Thursday, 2 PM to 10 PM"),
("Open every day from 2 PM to 10 PM","Open Saturday to Thursday from 2 PM to 10 PM"),
("open every day from 2 PM to 10 PM","open Saturday to Thursday from 2 PM to 10 PM"),
("Open every day","Open Saturday to Thursday"),
("(daily 2–10 PM)","(Saturday–Thursday 2–10 PM)"),
("Open daily 2–10 PM","Open Saturday–Thursday 2–10 PM"),
("open daily 2–10 PM","open Sat–Thu 2–10 PM"),
("we're open daily until 10 PM","we're open Saturday to Thursday until 10 PM"),
("we&#x27;re open daily until 10 PM","we&#x27;re open Saturday to Thursday until 10 PM"),
]
def fix_dow(s):
    def f(m):
        inner=re.sub(r'\s*"(?:https?://schema\.org/)?Friday"\s*,?','',m.group(2))
        inner=re.sub(r',\s*$','',inner.strip())
        return m.group(1)+inner+"]"
    return re.sub(r'("dayOfWeek"\s*:\s*\[)([^\]]*)\]',f,s)
n=0
for d,_,fs in os.walk(root):
    for fn in fs:
        if not fn.endswith((".html",".txt",".json",".xml",".webmanifest")): continue
        fp=os.path.join(d,fn)
        try: s0=open(fp,encoding="utf-8").read()
        except Exception: continue
        s=s0
        for a,b in R: s=s.replace(a,b)
        s=fix_dow(s)
        s=re.sub(r'"openingHours"\s*:\s*"Mo-Su ([0-9:\-]+)"',r'"openingHours": "Sa-Th \1"',s)
        if s!=s0: open(fp,"w",encoding="utf-8").write(s); n+=1
print("hours updated",n)

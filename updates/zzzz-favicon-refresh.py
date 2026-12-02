import os,sys,re
# New icon URLs so Google re-fetches the clinic logo instead of the old cached "e".
root=sys.argv[1] if len(sys.argv)>1 else "public"
R=[('href="/favicon.ico"','href="/favicon.ico?v=logo2"'),
('href="/assets/img/favicon-192.png"','href="/assets/img/favicon-192.png?v=logo2"'),
('href="/assets/img/favicon.svg"','href="/assets/img/favicon.svg?v=logo2"'),
('href="/assets/img/apple-touch-icon.png"','href="/assets/img/apple-touch-icon.png?v=logo2"')]
n=0
for d,_,fs in os.walk(root):
    for fn in fs:
        if not fn.endswith(".html"): continue
        fp=os.path.join(d,fn); s0=open(fp,encoding="utf-8").read(); s=s0
        for a,b in R: s=s.replace(a,b)
        if s!=s0: open(fp,"w",encoding="utf-8").write(s); n+=1
print("favicon refresh pages",n)

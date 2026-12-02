import sys,os,re
root=sys.argv[1] if len(sys.argv)>1 else "public"
NEW='<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/assets/img/favicon-192.png" type="image/png" sizes="192x192"><link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">'
n=0
for d,_,fs in os.walk(root):
    for f in fs:
        if not f.endswith(".html"): continue
        fp=os.path.join(d,f); h0=open(fp,encoding="utf-8").read()
        if "favicon-192.png" in h0: continue
        h=re.sub(r'<link rel="icon" href="[^"]*favicon\.svg" type="image/svg\+xml">',NEW,h0,count=1)
        h=h.replace('/assets/img/favicon.svg"','/assets/img/favicon-192.png"').replace(NEW.replace('/assets/img/favicon.svg"','/assets/img/favicon-192.png"'),NEW)
        if h!=h0: open(fp,"w",encoding="utf-8").write(h); n+=1
for f in ("site.webmanifest","manifest.webmanifest"):
    p=os.path.join(root,f)
    if os.path.exists(p):
        s=open(p,encoding="utf-8").read().replace("favicon.svg","favicon-192.png")
        open(p,"w",encoding="utf-8").write(s)
import base64
png=os.path.join(root,"assets","img","favicon-192.png")
if os.path.exists(png):
    b=base64.b64encode(open(png,"rb").read()).decode()
    open(os.path.join(root,"assets","img","favicon.svg"),"w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 192 192"><image width="192" height="192" href="data:image/png;base64,'+b+'"/></svg>')
print("favicon patched",n)

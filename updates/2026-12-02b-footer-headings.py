import sys,os,re
root=sys.argv[1] if len(sys.argv)>1 else "public"
p=os.path.join(root,"assets","css","site.css")
s=open(p,encoding="utf-8").read()
if ".foot-grid h2.fh" not in s:
    s+="\n.foot-grid h2.fh{font:400 11px/1 var(--f-body-lat);letter-spacing:.24em;text-transform:uppercase;color:var(--gold);margin:0 0 22px}\nhtml[lang=ar] .foot-grid h2.fh{font:500 14px/1 var(--f-body-ar);letter-spacing:0}\n"
    open(p,"w",encoding="utf-8").write(s)
n=0
for d,_,fs in os.walk(root):
    for f in fs:
        if not f.endswith(".html"): continue
        fp=os.path.join(d,f); h=h0=open(fp,encoding="utf-8").read()
        h=re.sub(r'(<h1 class="display h1[^"]*">)<span class="eyebrow" style="display:flex;margin-bottom:26px;-webkit-text-fill-color:currentColor">.*?</span>',r'\1',h)
        h2=re.sub(r'<div><h4>([^<]*)</h4><ul>',r'<div><h2 class="fh">\1</h2><ul>',h)
        if h2!=h0: open(fp,"w",encoding="utf-8").write(h2); n+=1
print("footer headings patched",n)

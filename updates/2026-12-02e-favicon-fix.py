import sys,os,re,shutil
root=sys.argv[1] if len(sys.argv)>1 else "public"
img=os.path.join(root,"assets","img")
src=os.path.join(img,"favicon-192.png")
if os.path.exists(src): shutil.copyfile(src,os.path.join(img,"icon-192.png"))
n=0
for d,_,fs in os.walk(root):
    for f in fs:
        if not f.endswith(".html"): continue
        fp=os.path.join(d,f); h0=open(fp,encoding="utf-8").read()
        seen=set()
        def k(m):
            t=m.group(0)
            if 'icon-192.png"' in t and 'favicon-192' not in t: return ""
            if t in seen: return ""
            seen.add(t); return t
        h=re.sub(r'<link rel="(?:icon|apple-touch-icon)"[^>]*>',k,h0)
        if h!=h0: open(fp,"w",encoding="utf-8").write(h); n+=1
print("favicon dedupe",n)

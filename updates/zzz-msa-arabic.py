import sys,os,re,json,glob,html
root=sys.argv[1] if len(sys.argv)>1 else "public"
here=os.path.dirname(os.path.abspath(__file__))
M={}
for f in sorted(glob.glob(os.path.join(here,"zzz-msa-*.json"))):
    try: M.update(json.load(open(f,encoding="utf-8")))
    except Exception as e: print("bad",f,e)
M={k:v for k,v in M.items() if k and v and k!=v}
keys=sorted(M,key=len,reverse=True)
def esc_attr(s): return s.replace("&","&amp;").replace('"',"&quot;")
def esc_text(s): return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
n=0
if keys:
    for d,_,fs in os.walk(root):
        for fn in fs:
            if not fn.endswith(".html"): continue
            if os.sep+"en"+os.sep in os.path.join(d,fn)+os.sep and "/en/" in os.path.join(d,fn).replace(os.sep,"/"): continue
            fp=os.path.join(d,fn); s0=open(fp,encoding="utf-8").read(); s=s0
            for k in keys:
                v=M[k]
                for a,b in ((k,v),(esc_text(k),esc_text(v)),(esc_attr(k),esc_attr(v)),(json.dumps(k,ensure_ascii=False)[1:-1],json.dumps(v,ensure_ascii=False)[1:-1])):
                    if a not in s: continue
                    s=re.sub(r'(>\s*)'+re.escape(a)+r'(\s*<)',lambda m:m.group(1)+b+m.group(2),s)
                    s=re.sub(r'(=")'+re.escape(a)+r'(")',lambda m:m.group(1)+b+m.group(2),s)
                    s=re.sub(r'(:\s*")'+re.escape(a)+r'(")',lambda m:m.group(1)+b+m.group(2),s)
            if s!=s0: open(fp,"w",encoding="utf-8").write(s); n+=1
t=0
for fn in os.listdir(root):
    if fn.startswith("llms") and fn.endswith(".txt"):
        fp=os.path.join(root,fn); s0=open(fp,encoding="utf-8").read(); s=s0
        for k in keys:
            if len(k)>=15 and k in s: s=s.replace(k,M[k])
        if s!=s0: open(fp,"w",encoding="utf-8").write(s); t+=1
print("msa arabic: entries",len(M),"pages",n,"txt",t)

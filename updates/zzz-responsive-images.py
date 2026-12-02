import sys,os,re,shutil,subprocess
root=sys.argv[1] if len(sys.argv)>1 else "public"
img=os.path.join(root,"assets","img")
made={}
try:
    from PIL import Image
    have_pil=True
except Exception:
    try:
        subprocess.run([sys.executable,"-m","pip","install","-q","--user","pillow"],check=True,capture_output=True,timeout=180)
        import site,importlib;importlib.invalidate_caches();sys.path.append(site.getusersitepackages())
        from PIL import Image
        have_pil=True
    except Exception as e:
        print("pillow install failed",e); have_pil=False
cwebp=shutil.which("cwebp")
for f in sorted(os.listdir(img)):
    base,ext=os.path.splitext(f)
    if ext.lower() not in (".jpg",".jpeg",".png",".webp") or base.endswith("-480") or base.startswith(("hero","logo","favicon","icon","apple","og")): continue
    if base in made: continue
    src=os.path.join(img,f)
    out=os.path.join(img,base+"-480.webp")
    try:
        if have_pil:
            im=Image.open(src)
            w,h=im.size
            if w<=640: continue
            im=im.convert("RGB").resize((480,round(h*480/w)),Image.LANCZOS)
            im.save(out,"WEBP",quality=78,method=6)
            made[base]=w
        elif cwebp:
            from struct import unpack
            subprocess.run([cwebp,"-q","78","-resize","480","0",src,"-o",out],check=True,capture_output=True)
            made[base]=0
    except Exception as e:
        print("skip",f,e)
# full-size width per base (from existing html width attr fallback)
n=0
pat=re.compile(r'<source type="image/webp" srcset="([^"]*?assets/img/)([^"/]+?)\.webp">(<img [^>]*?width="(\d+)")')
for d,_,fs in os.walk(root):
    for f in fs:
        if not f.endswith(".html"): continue
        fp=os.path.join(d,f); s=open(fp,encoding="utf-8").read()
        def rep(m):
            pre,base,imgtag,w=m.group(1),m.group(2),m.group(3),m.group(4)
            if base not in made: return m.group(0)
            return '<source type="image/webp" srcset="%s%s-480.webp 480w, %s%s.webp %sw" sizes="(max-width: 700px) 50vw, 33vw">%s'%(pre,base,pre,base,w,imgtag)
        s2=pat.sub(rep,s)
        if s2!=s: open(fp,"w",encoding="utf-8").write(s2); n+=1
open(os.path.join(root,"build-info.txt"),"w").write("pil=%s cwebp=%s made=%d html=%d\n"%(have_pil,bool(cwebp),len(made),n))
print("responsive images",len(made),"pages",n,"pil",have_pil,"cwebp",bool(cwebp))

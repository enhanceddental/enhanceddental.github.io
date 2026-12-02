import os,sys
root=sys.argv[1] if len(sys.argv)>1 else "public"
R=[("من فضلك اكتب رقم موبايل صحيح.","من فضلك اكتب رقم هاتف محمول صحيحًا."),
("أهلاً، عايز أحجز ميعاد (من الموقع)","مرحبًا، أرغب في حجز موعد (من الموقع)"),
("أهلًا، عايز أحجز ميعاد (من الموقع)","مرحبًا، أرغب في حجز موعد (من الموقع)"),
("\\nالموبايل: ","\\nالهاتف المحمول: "),
("تركيب الزرعة تحت بنج موضعي.","تركيب الزرعة تحت تخدير موضعي.")]
n=0
for d,_,fs in os.walk(root):
    for fn in fs:
        if not (fn.endswith(".html") or fn.endswith(".js") or fn.endswith(".txt")): continue
        fp=os.path.join(d,fn)
        if "/en/" in fp.replace(os.sep,"/"): continue
        s0=open(fp,encoding="utf-8").read(); s=s0
        for a,b in R: s=s.replace(a,b)
        if s!=s0: open(fp,"w",encoding="utf-8").write(s); n+=1
print("msa fix2 files",n)

import sys,os,re,json,glob
# Keeps CTAs and the clinic intro in the original Egyptian Arabic.
# Runs after zzz-msa-arabic.py and reverses only the selected entries of the MSA map.
root=sys.argv[1] if len(sys.argv)>1 else "public"
here=os.path.dirname(os.path.abspath(__file__))
M={}
for f in sorted(glob.glob(os.path.join(here,"zzz-msa-*.json"))):
    try: M.update(json.load(open(f,encoding="utf-8")))
    except Exception as e: print("bad",f,e)
EXACT={"احجز موعدك","اطّلع على قائمة الأسعار","ابتسامتك القادمة…","تبدأ بكلمة","احجز عبر واتساب","موعدك",
"جهّز رسالة واتساب","أرسل عبر واتساب","احجز موعدًا","زرنا في…","هل أنت مستعد للبدء؟","هل تفضل الاتصال؟",
"اطّلع على العلاجات","اطّلع على حالات أخرى","تعرّف على الأطباء","تعرّف على الفريق","هل تنزف لثتك؟",
"هل أنت مستعد لمعرفة تكلفة حالتك؟","تريد سعرًا دقيقًا لحالتك؟","خطة وسعر مكتوبان قبل أن تبدأ",
"احجز عبر واتساب أو اتصل بنا على 010 33522085.","نستقبلكم من السبت إلى الخميس",
"من الزيارة الأولى حتى اللمسة الأخيرة","الفريق…","وراء ابتسامتك","مكان هادئ…","عيادة هادئة…",
"بكلمات مرضانا.","التفاصيل التي يتحدث عنها مرضانا.","الشرح أولًا","خطة واضحة قبل أن نبدأ","الأجواء",
"هادئة كأنك في بيتك","خطة مصممة لك","السمعة الطيبة","تشعر فيها كأنك في بيتك","لماذا يختارنا مرضى 6 أكتوبر؟",
"خطة واضحة ومكتوبة قبل أي علاج، ونشرح كل خطوة.","تقييم 5.0 على جوجل من 300 تقييم، ونرد على كل تقييم.",
"الهاتف وواتساب","رقم الهاتف المحمول","غير متأكد / استشارة","كيف أحجز؟","هل أحتاج إلى حجز لإجراء الكشف؟",
"هل أحتاج إلى حجز لطوارئ الأسنان؟","هل يمكنني الحضور بعد العمل؟","واتساب أو اتصال على","احجز موعدًا | إنهانسد لطب الأسنان"}
PREFIX=("اعرف المزيد عن","راسلنا على واتساب أو اتصل بنا، وسنحدد","اكتب بياناتك، وستُفتح","احجز عبر واتساب، أو اتصل بنا، أو افتح",
"أرسل لنا رسالة","أرسل لنا صورة لابتسامتك","بعد الاستشارة والصور نقدم لك خطة واضحة","راسلنا على واتساب قبلها بيوم",
"من السبت إلى الخميس من 2 ظهرًا حتى 10 مساءً، والحجز","نستقبلكم من السبت إلى الخميس من 2 ظهرًا حتى 10 مساءً، والحجز",
"من جلسة التبييض حتى الزراعة","عيادة أسنان هادئة في 6 أكتوبر، في ويست جيت","افتُتحت إنهانسد","يبدأ كل علاج بالشرح",
"فريق من الأخصائيين، ليكون","صُمم لتشعر كأنك","تقع إنهانسد لطب الأسنان في الدور","من الاستقبال حتى كرسي العلاج",
"عيادة إنهانسد لطب الأسنان في ويست جيت بيزنس هب، الدور الثاني، عيادة 317. أخصائيون","لسنا في الشيخ زايد",
"يقولها مرضانا دائمًا","لا يحتفظ الموقع","لا يتأكد الموعد","راسلنا على واتساب أو اتصل بنا على 010 33522085، وسنؤكد",
"نعم، احجز عبر واتساب أو الهاتف","عبر واتساب أو الهاتف 010 33522085، وسنؤكد","نعم، نستقبلكم من السبت إلى الخميس حتى 10 مساءً. راسلنا",
"اتصل بنا أو راسلنا على واتساب أولًا","اتصل بنا أو راسلنا على واتساب على 010 33522085 أولًا","راسلنا على واتساب على 010 33522085 وسنخبرك بأقرب","التعقيم والنظافة أساس","عيادة هادئة صُممت لراحتك","نحدد معك اللون","تقييم 5.0 من 300 تقييم على جوجل، ونرد")
R={};Q={}
for k,v in M.items():
    if not k or not v or k==v: continue
    if v in EXACT or v.startswith(PREFIX) or v.endswith("؟"): R[v]=k
    if v.endswith("؟"): Q[v]=k
# FAQ answers: Egyptian leaning to standard Arabic (MSA text -> new text)
import hashlib
try: H=json.load(open(os.path.join(here,"zzz-faq-egyptian.json"),encoding="utf-8"))
except Exception as e: H={}; print("no faq json",e)
A={}
for v in set(M.values()):
    hv=hashlib.sha1(v.encode("utf-8")).hexdigest()[:10]
    if hv in H: A[v]=H[hv]
akeys=sorted(A,key=len,reverse=True)
def faq_block(m):
    t=m.group(0)
    for a in akeys:
        for x,y in ((a,A[a]),(esc_text(a),esc_text(A[a]))):
            if x in t: t=re.sub(r'(>\s*)'+re.escape(x)+r'(\s*<)',lambda mm:mm.group(1)+y+mm.group(2),t)
    return t
def ld_block(m):
    try: d=json.loads(m.group(2))
    except Exception: return m.group(0)
    ch=[0]
    def walk(x):
        if isinstance(x,dict):
            if x.get("@type")=="Question" and isinstance(x.get("name"),str) and x["name"].strip() in Q:
                x["name"]=Q[x["name"].strip()]; ch[0]=1
            if x.get("@type")=="Answer" and isinstance(x.get("text"),str):
                t=x["text"]
                for a in akeys:
                    if a in t: t=t.replace(a,A[a])
                if t!=x["text"]: x["text"]=t; ch[0]=1
            for v in x.values(): walk(v)
        elif isinstance(x,list):
            for v in x: walk(v)
    walk(d)
    if not ch[0]: return m.group(0)
    return m.group(1)+json.dumps(d,ensure_ascii=False)+m.group(3)
keys=sorted(R,key=len,reverse=True)
def esc_attr(s): return s.replace("&","&amp;").replace('"',"&quot;")
def esc_text(s): return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
n=0
for d,_,fs in os.walk(root):
    for fn in fs:
        if not fn.endswith(".html"): continue
        fp=os.path.join(d,fn)
        if "/en/" in fp.replace(os.sep,"/"): continue
        s0=open(fp,encoding="utf-8").read(); s=s0
        s=re.sub(r'<details[^>]*>[\s\S]*?</details>',faq_block,s)
        s=re.sub(r'(<script type="application/ld\+json">)([\s\S]*?)(</script>)',ld_block,s)
        for a0 in keys:
            b0=R[a0]
            for a,b in ((a0,b0),(esc_text(a0),esc_text(b0)),(esc_attr(a0),esc_attr(b0))):
                if a not in s: continue
                s=re.sub(r'(>\s*)'+re.escape(a)+r'(\s*<)',lambda m:m.group(1)+b+m.group(2),s)
                s=re.sub(r'((?:aria-label|title|alt)=")'+re.escape(a)+r'(")',lambda m:m.group(1)+b+m.group(2),s)
        if s!=s0: open(fp,"w",encoding="utf-8").write(s); n+=1
J=[("من فضلك اكتب رقم هاتف محمول صحيحًا.","من فضلك اكتب رقم موبايل صحيح."),
("مرحبًا، أرغب في حجز موعد (من الموقع)","أهلاً، عايز أحجز ميعاد (من الموقع)"),
("\\nالهاتف المحمول: ","\\nالموبايل: ")]
for d,_,fs in os.walk(root):
    for fn in fs:
        if fn.endswith(".js") and "/en/" not in os.path.join(d,fn).replace(os.sep,"/"):
            fp=os.path.join(d,fn); s0=open(fp,encoding="utf-8").read(); s=s0
            for a,b in J: s=s.replace(a,b)
            if s!=s0: open(fp,"w",encoding="utf-8").write(s)
print("egyptian cta/intro: entries",len(R),"pages",n)

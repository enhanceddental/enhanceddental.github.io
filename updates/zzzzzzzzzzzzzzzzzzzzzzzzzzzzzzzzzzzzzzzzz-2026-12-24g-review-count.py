"""24 Dec 2026. Google review count is 316 (from the owner)."""
import sys,os,re,glob
ROOT=sys.argv[1] if len(sys.argv)>1 else "."
PAT=re.compile(r"(?<![\w.,#-])315(?= ?(?:تقييم|مريض|reviews|patient|Google|</strong>))")
n=0
for p in glob.glob(os.path.join(ROOT,"*.html"))+glob.glob(os.path.join(ROOT,"en","*.html"))+[os.path.join(ROOT,"llms.txt")]:
    s=open(p,encoding="utf-8").read(); t,k=PAT.subn("316",s)
    if k: open(p,"w",encoding="utf-8").write(t); n+=k
print("review-count: replaced",n)

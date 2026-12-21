import sys
FONTS = """
@font-face{font-family:Alex;src:url(alexandria-arabic-600-normal.woff2);font-weight:600}
@font-face{font-family:Alex;src:url(alexandria-arabic-400-normal.woff2);font-weight:400}
@font-face{font-family:Plex;src:url(ibm-plex-sans-arabic-arabic-400-normal.woff2);font-weight:400}
@font-face{font-family:Plex;src:url(ibm-plex-sans-arabic-arabic-300-normal.woff2);font-weight:300}
@font-face{font-family:Bodoni;src:url(bodoni-moda-latin-400-italic.woff2);font-style:italic}
@font-face{font-family:Jost;src:url(jost-latin-400-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1200px;height:900px;background:#14100e;overflow:hidden}
.gold{color:#c8a978}.cream{color:#f3ece1}
"""
def split(photo, pos, title, sub, l1, l2, en, ts=76):
    return f"""<html><head><meta charset=utf-8><style>{FONTS}
.ph{{position:absolute;left:0;top:0;width:600px;height:900px;background:url({photo}) {pos}/cover}}
.bar{{position:absolute;left:600px;top:0;width:3px;height:900px;background:#c8a978}}
.r{{position:absolute;left:603px;top:0;width:597px;height:900px;background:#17120f;direction:rtl;text-align:right;padding:0 70px}}
.logo{{position:absolute;right:70px;top:68px;width:250px}}
.ln{{position:absolute;right:70px;width:90px;height:1.5px;background:#c8a978}}
h1{{position:absolute;right:70px;top:285px;font:600 {ts}px Alex;color:#f3ece1;white-space:nowrap}}
h2{{position:absolute;right:70px;top:385px;font:600 40px Alex;color:#c8a978;white-space:nowrap}}
.t{{position:absolute;right:70px;font:400 30px Plex;color:#efe7da;white-space:nowrap}}
.wide{{position:absolute;right:70px;width:470px;height:1px;background:#6b5a43;top:690px}}
.addr{{position:absolute;right:70px;top:728px;font:300 26px Plex;color:#cfc6b8}}
.en{{position:absolute;right:70px;top:795px;font:italic 30px Bodoni;color:#c8a978;direction:ltr}}
</style></head><body><div class=ph></div><div class=bar></div><div class=r>
<img class=logo src=logo-gold.png><div class=ln style="top:228px"></div>
<h1>{title}</h1><h2>{sub}</h2>
<div class=t style="top:490px">{l1}</div><div class=t style="top:545px">{l2}</div>
<div class=wide></div><div class=addr>ويست جيت بيزنس هب، ٦ أكتوبر</div><div class=en>{en}</div></div></body></html>"""
def dark(photo, pos, t1, t2, price, note, en_bottom):
    return f"""<html><head><meta charset=utf-8><style>{FONTS}
.ph{{position:absolute;inset:0;background:url({photo}) {pos}/cover;filter:brightness(.32) saturate(.8)}}
.g{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(20,16,14,.35),rgba(20,16,14,.75))}}
.logo{{position:absolute;right:96px;top:70px;width:238px}}
h1{{position:absolute;right:96px;top:290px;font:600 70px/1.45 Alex;color:#f3ece1;direction:rtl;text-align:right}}
.ln{{position:absolute;right:96px;top:522px;width:72px;height:1.5px;background:#c8a978}}
.p{{position:absolute;right:96px;top:556px;font:400 38px Plex;color:#c8a978;direction:rtl}}
.n{{position:absolute;right:96px;top:626px;font:300 27px Plex;color:#d9d0c3;direction:rtl}}
.wa{{position:absolute;right:96px;top:800px;font:400 24px Plex;color:#e8e0d3;direction:rtl}}
.wa b{{font:400 26px Jost;color:#c8a978;margin-right:10px;letter-spacing:1px}}
.rv{{position:absolute;left:72px;top:803px;font:400 21px Jost;color:#e8e0d3;letter-spacing:3px}}
.rv span{{color:#c8a978}}
</style></head><body><div class=ph></div><div class=g></div>
<img class=logo src=logo-cream.png>
<h1>{t1}<br>{t2}</h1><div class=ln></div><div class=p>{price}</div><div class=n>{note}</div>
<div class=wa>احجز على واتساب <b dir=ltr style="unicode-bidi:isolate">010 33522085</b></div>
<div class=rv><span>★</span> 5.0 &nbsp;GOOGLE · 300+ REVIEWS</div></body></html>"""
P = {
 "implant": split("implant-setup.jpg","center 60%","زراعة الأسنان","مع جرّاح الوجه والفكين","دكتور محمود عاطف","أشعة وخطة وسعر مكتوبين قبل البدء","Dental Implants · 6th of October"),
 "rct-or-extraction": dark("tx-root-canal.jpg","center 70%","قالولك السنة","لازم تتخلع؟","استنى قبل ما تقرر","أخصائي علاج الجذور يقولك بصراحة: تتنقذ ولا لأ",""),
 "implant-pain": dark("implant-setup.jpg","center 40%","هي الزرعة","بتوجع؟","بنج موضعي · ضغط مش ألم","أشعة وتقييم للعظم قبل أي خطوة · د. محمود عاطف",""),
 "retreatment": split("tx-root-canal.jpg","38% center","إعادة حشو العصب","لسه ممكن سنتك تتنقذ","سنتك رجعت توجع بعد الحشو؟","د. مؤمن جبر، أخصائي علاج الجذور","Retreatment · 6th of October", ts=56),
}
for k,v in P.items(): open(f"{k}.html","w").write(v)

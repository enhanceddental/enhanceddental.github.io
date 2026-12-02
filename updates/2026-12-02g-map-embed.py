import sys,os
root=sys.argv[1] if len(sys.argv)>1 else "public"
SRC="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3456.1946675690942!2d30.957036!3d29.973834999999998!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x145857006b32f6bd%3A0xaef382f99f905b51!2sEnhanced%20Dental%20Clinic!5e0!3m2!1sen!2seg!4v1796222311131!5m2!1sen!2seg"
MAPS="https://maps.google.com/?cid=12606563790575655761"
T={"ar":("موقع العيادة على الخريطة","ويست جيت بيزنس هب، الدور الثاني، عيادة CL317، الحي الأول، 6 أكتوبر، الجيزة","افتح في خرائط جوجل","خريطة موقع عيادة إنهانسد لطب الأسنان في 6 أكتوبر"),
   "en":("Find us on the map","Westgate Business Hub, 2nd Floor, Clinic CL317, First District, 6th of October, Giza","Open in Google Maps","Map of Enhanced Dental Clinic in 6th of October")}
pages=["contact.html","dentist-6th-of-october.html","dentist-sheikh-zayed.html"]
n=0
for lang,pre in (("ar",""),("en","en")):
    h,addr,op,tit=T[lang]
    blk=('<section class="section map-embed" id="map"><div class="wrap"><h2 class="display h2" style="margin-bottom:14px">%s</h2>'
         '<p class="muted" style="margin:0 0 18px">%s · <a href="%s" target="_blank" rel="noopener" style="color:var(--gold)">%s</a></p>'
         '<div style="position:relative;width:100%%;aspect-ratio:16/9;min-height:300px;border-radius:14px;overflow:hidden">'
         '<iframe src="%s" title="%s" style="position:absolute;inset:0;width:100%%;height:100%%;border:0" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>'
         '</div></div></section>')%(h,addr,MAPS,op,SRC,tit)
    for p in pages:
        fp=os.path.join(root,pre,p)
        if not os.path.exists(fp): continue
        s=open(fp,encoding="utf-8").read()
        if 'class="section map-embed"' in s: continue
        i=s.find("</main>")
        if i<0: continue
        j=s.rfind("<section",0,i)
        if j<0: j=i
        s=s[:j]+blk+s[j:]
        open(fp,"w",encoding="utf-8").write(s); n+=1
print("map embed added",n)

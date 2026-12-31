import os
from PIL import Image,ImageDraw,ImageFont
os.makedirs('/home/claude/repo/klein',exist_ok=True);O='/home/claude/repo/klein/'
FA=ImageFont.truetype('/home/claude/fl/Anton-Regular.ttf',900)
CR=(245,236,220);WH=(255,255,255);GE=(255,190,40);SW=(20,20,20);RO=(214,38,32)
def ink(t,c):
    l,a,r,b=FA.getbbox(t);im=Image.new('RGBA',(r-l+60,b-a+60));ImageDraw.Draw(im).text((30-l,30-a),t,font=FA,fill=c+(255,));return im.crop(im.getchannel('A').getbbox())
def bar(w,h,c): return Image.new('RGBA',(round(w),h),c+(255,))
def build(W,H,cx,y0,items,gap,Hmax,st=1.35):
    # items: (text,farbe,breite) oder ('-',farbe,breite,dicke); Schrift bis st gestreckt, damit die Höhe gefüllt wird
    def mk(s):
        o=[]
        for i in items:
            if i[0]=='-': o.append(bar(i[2],i[3],i[1]));continue
            k=ink(i[0],i[1]);o.append(k.resize((round(i[2]),round(k.height*i[2]/k.width*s)),Image.LANCZOS))
        return o
    s=st
    while s>.8 and sum(x.height for x in mk(s))+gap*(len(items)-1)>Hmax: s-=.02
    im=Image.new('RGBA',(W,H));y=y0;L=mk(s);tot=sum(x.height for x in L)+gap*(len(L)-1)
    if y0<0: y=(H-tot)//2
    for x in L: im.alpha_composite(x,(round(cx-x.width/2),round(y)));y+=x.height+gap
    print(round(s,2),im.getchannel('A').getbbox());return im
# Thermobecher 1640x2500, sichtbare Vorderseite x 40..960
w=920;cx=500
for n,a in {'the1':[('MONTAG',SW,w),('-',GE,w,26),('TO',RO,w),('GO.',RO,w)],'the2':[('ERST',SW,w),('-',GE,w,26),('KAFFEE.',RO,w),('DANN',RO,w),('REDEN.',RO,w)],'the3':[('UNTER-',SW,w),('WEGS.',SW,w),('-',GE,w,26),('ABER',RO,w),('KOFFEI-',RO,w),('NIERT.',RO,w)]}.items(): build(1640,2500,cx,-1,a,70,2280).save(O+n+'.png')
w=2840
for n,a in {'koch1':[('ICH KOCHE.',CR,w),('-',GE,w,50),('DU SPÜLST.',CR,w)],'koch2':[('REZEPT?',CR,w),('-',GE,w,50),('GEFÜHL.',CR,w)],'koch3':[('GRILLMEISTER.',CR,w),('-',GE,w,50),('LAUT EIGENER',CR,w),('AUSSAGE.',CR,w)]}.items(): build(3000,3000,1500,60,a,130,2860).save(O+n+'.png')
for n,a in {'hal1':[("ICH WAR'S",WH,1720),('-',WH,1300,18),('NICHT.',GE,1150)],'hal2':[('GUTER JUNGE.',WH,1720),('-',WH,1300,18),('MEISTENS.',GE,1180)],'hal3':[('DER DACKEL',WH,1720),('-',WH,1300,18),('HAT ES',GE,1000),('GEHÖRT.',GE,860)]}.items(): build(1890,2480,945,490,a,60,1120,1.2).save(O+n+'.png')
# Mütze: gleiche Buchstabengröße wie die Schwester-Mützen, weit gesetzt, dünnere Striche werden sauber weiß gestickt
im=Image.new('RGBA',(1500,531));L=[ink(c,WH) for c in 'KALT.'];h=250;k=h/ink('K',WH).height;L=[x.resize((round(x.width*k),round(x.height*k)),Image.LANCZOS) for x in L]
g=85;tot=sum(x.width for x in L)+g*3+40;x=(1500-tot)//2
for j,l in enumerate(L):
    im.alpha_composite(l,(x,85+h-l.height));x+=l.width+(g if j<3 else 40)
    if j==3: x+=0
im.alpha_composite(bar(700,24,(255,205,0)),(400,378));im.save(O+'mue1.png');print(im.getchannel('A').getbbox())
s=Image.new('RGB',(1700,760),'gray');d=ImageDraw.Draw(s)
for k,(n,c) in enumerate([('the1','white'),('the2','white'),('the3','white'),('koch1','black'),('koch2','black'),('koch3','black'),('hal1','black'),('hal2','black'),('hal3','black'),('mue1',(180,0,50))]):
    i=Image.open(O+n+'.png');i.thumbnail((330,375));xx,yy=k%5*340,k//5*380;s.paste(c,(xx,yy,xx+i.width,yy+i.height));s.paste(i,(xx,yy),i)
s.save('/home/claude/fl/b.png')
src=Image.open('/tmp/t072.png').convert('RGBA');W,H=src.size;print(W,H,src.getchannel('A').getbbox())
FB=ImageFont.truetype('/home/claude/fl/ArchivoBlack-Regular.ttf',900)
def inkb(t,c):
    global FA
    a=FA;FA=FB;r=ink(t,c);FA=a;return r
w=round(W*.345);parts=[ink('ICH GEHE.',(214,64,38)),inkb('DIE KAFFEE-',SW),inkb('MASCHINE BLEIBT.',SW),inkb('VIEL GLÜCK.',SW)]
parts=[p.resize((w,round(p.height*w/p.width)),Image.LANCZOS) for p in parts];g=round(H*.03);tot=sum(p.height for p in parts)+g*3;s=min(1,H*.80/tot)
b=Image.new('RGBA',(w,tot));y=0
for p in parts: b.alpha_composite(p,(0,y));y+=p.height+g
b=b.resize((round(w*s),round(tot*s)),Image.LANCZOS);im=Image.new('RGBA',(W,H))
for cx in (.2386,.764): im.alpha_composite(b,(round(W*cx-b.width/2),(H-b.height)//2))
im.save(O+'ta072.png');q=Image.new('RGB',im.size,'white');q.paste(im,(0,0),im);q.thumbnail((900,500));q.save('/home/claude/fl/m1.png');print(s)

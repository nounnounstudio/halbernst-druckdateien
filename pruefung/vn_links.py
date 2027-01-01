import json,os,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
P=json.load(open('P.json'));L=json.load(open('left.json'));B=json.load(open('/home/claude/halbernst-druckdateien/pruefung/befund_2026-12-31.json'))
import re
LASS='6220500 1073620 1908308 6517076 7093588 0897236 5812436 8204500 6736084 7628756 9286612 6014036 7989972 3032148 2948692'.split() # Woerterbuch und Listen: bewusst links
c=[i for i in B if 'linksbuendig' in B[i] and i in L and i[-7:] not in LASS+['2123732']]
c=sorted(c,key=lambda i:-L[i])[:12]
fb=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
W=320;O=Image.new('RGB',(3*(2*W+30),4*(W+60)),'white');d=ImageDraw.Draw(O)
for k,i in enumerate(c):
    p=f'vn_{i}.jpg'
    if not os.path.exists(p): subprocess.run(['curl','-sSf','--retry','4','-o',p,P[i]['u'].split('?')[0]+'?width=1400'],check=True)
    im=Image.open(p).convert('RGBA');w=Image.new('RGBA',im.size,(255,)*4);w.alpha_composite(im);a=np.array(w.convert('RGB').resize((1400,1400)))
    x0,x1,y0,y1=385,1000,285,900;r=a[y0:y1,x0:x1]
    df=np.abs(r.astype(int)-np.median(r.reshape(-1,3),axis=0)).max(2)
    m=df>70;mk=cv2.dilate((df>28).astype('uint8'),np.ones((7,7)))
    # nur nahe an Tinte
    mk&=cv2.dilate(m.astype('uint8'),np.ones((15,15)))
    bg=cv2.inpaint(r,mk*255,5,cv2.INPAINT_TELEA).astype(float)
    ra=r/np.maximum(bg,1);rows=m.sum(1)>=2;xs=np.where(m.sum(0)>=2)[0];mid=(xs[0]+xs[-1])/2
    out=bg.copy();b=[];s=None
    for y in range(len(rows)+1):
        v=y<len(rows) and rows[y]
        if v and s is None:s=y
        if not v and s is not None:b.append([s,y]);s=None
    # Umlautpunkte/Kommas zum naechsten Block: Luecke unter 6 px oder flacher Block
    g=[b[0]]
    for q in b[1:]:
        if q[0]-g[-1][1]<3 or g[-1][1]-g[-1][0]<9 or q[1]-q[0]<9: g[-1][1]=q[1]
        else: g.append(q)
    for n,(s,e) in enumerate(g):
        t=max(0,s-4) if n==0 else (g[n-1][1]+s)//2
        u=min(len(rows),e+4) if n==len(g)-1 else (e+g[n+1][0])//2
        x=np.where(m[s:e].any(0))[0];sh=int(round(mid-(x[0]+x[-1])/2));l,h=max(0,x[0]-5),x[-1]+6
        out[t:u,l+sh:h+sh]*=ra[t:u,l:h]
    N=a.copy();N[y0:y1,x0:x1]=out.clip(0,255)
    X=k%3*(2*W+30)+8;Y=k//3*(W+60)+6
    d.text((X,Y),f"{k+1} {P[i]['t'].split(' | ')[0][:52]}",fill='black',font=fb);d.text((X,Y+22),'Vorher',fill=(160,0,0),font=f);d.text((X+W+4,Y+22),'Nachher (Entwurf)',fill=(0,120,0),font=f)
    for z,q in((0,a),(1,N)): O.paste(Image.fromarray(q[200:1100,250:1150]).resize((W,W-20)).crop((0,0,W,W-20)),(X+z*(W+4),Y+42))
O.save('Vorher_Nachher_2027-01-01.png');print(O.size,[P[i]['t'][:30] for i in c])

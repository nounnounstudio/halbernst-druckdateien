import json,os,sys,re,numpy as np
from PIL import Image,ImageDraw,ImageFont
import vor as V, sq
from vor import P,stack,ink
R='/home/claude/halbernst-druckdateien/';O=R+'f3112/'
Image.MAX_IMAGE_PIXELS=None
CR=(245,240,228);YE=(255,190,40);BL=(30,30,30)
M={} # id -> {hell,dunkel}
only=sys.argv[1:]
def save(im,i,mode): 
    f=f'{i}_{mode}.png';im.save(O+f,optimize=False,compress_level=6);M.setdefault(i,{})[mode]=f
# 2 Kunst dunkel
bright={'16041081241940','16041568239956','16042132504916'}
for i,src in json.load(open('slug.json')).items():
    a=np.array(Image.open(R+src).convert('RGBA'));al=a[...,3]>60;rows=al.any(1);t=np.where(rows)[0][0];g=t
    # Ueberschrift: erster Block
    while True:
        a0=g
        while rows[g]:g+=1
        if g-a0>200: break
        while not rows[g]:g+=1
    h=a[t:g];red=h[...,3]>0;h[red,:3]=YE
    if g-t>800: print('Kopf hoch?',i,P[i]['t'],t,g)
    if i in bright:
        # Zeichnung: Block(e) bis zum Schriftzug; Schrift ist schon hell
        z=a[g:];rgb=z[...,:3].astype(float);L=rgb.mean(2);al2=z[...,3]/255
        cream=(np.abs(rgb-np.array(CR)).max(2)<14)
        rr=np.where((cream&(z[...,3]>200)).sum(1)>150)[0];first=rr[0] if len(rr) else len(z)
        # Beginn des Schriftblocks: letzte Leerzeile davor
        e=max(0,first-130)
        d=(np.clip((250-L)/250,0,1)*al2)[:e];d=np.clip(d*1.35,0,1);d[d<.08]=0
        z[:e,:,:3]=CR;z[:e,:,3]=(d*255).astype('uint8')
    save(Image.fromarray(a),i,'dunkel')
def canvas(pr,w=4100,hm=4700,W=4500,H=5400,top=40):
    pr=pr.crop(pr.getbbox());s=min(w/pr.width,hm/pr.height);pr=pr.resize((round(pr.width*s),round(pr.height*s)),Image.LANCZOS)
    o=Image.new('RGBA',(W,H),(0,0,0,0));o.alpha_composite(pr,((W-pr.width)//2,top));return o
# 4 Zahlen
LFT=json.load(open('left.json'))
sq.HY.update({'JAHRHUNDERT.':'JAHR~HUNDERT.','LIEBLINGSTOPF.':'LIEBLINGS~TOPF.','LAUTSTÄRKE.':'LAUT~STÄRKE.','EINARBEITEN.':'EIN~ARBEITEN.','RESTAURANTS':'RESTAU~RANTS'})
for i in LFT:
    m=re.match(r'(\d+), (.*)',P[i]['t'].split(' | ')[0])
    if not m: continue
    txt=m[2].upper().replace('ß','SS');txt+='' if txt[-1] in '.?!' else '.'
    for mode,C in(('hell',sq.LIGHT),('dunkel',sq.DARK)):
        sq._raw.clear();o=sq.render([('B',txt.split())],C,4500,5400,4100,4700,top=40,big=(m[1],'R'))[0];save(o,i,mode)
# 5 Statement
PF,AB='Pacifico-Regular.ttf','ArchivoBlack-Regular.ttf'
ST={'0615636':[(AB,'NUR NOCH'),(AB,'EINE'),(PF,'Monstera')],'5742932':[(PF,'Soft'),(PF,'Life.'),(AB,'HARTES'),(AB,'NEIN.')],'9513428':[(PF,'Hunde-'),(PF,'mama'),(AB,'MIT HANG'),(AB,'ZUM SOFA')],
'8445780':[(AB,'MENTAL GEHT’S'),(AB,'MIR GUT.'),('G','Körperlich'),('G','bin ich ein'),('G','Croissant.')],'0127060':[(PF,'Romantisiere'),(PF,'dein Leben.'),(AB,'AUCH MONTAGS')],'1599828':[(PF,'Delulu'),(AB,'IST AUCH'),(AB,'EINE LÖSUNG')],
'4132820':[(PF,'Romantisiere'),(PF,'dein Leben.'),(AB,'AUCH MONTAGS')],'6164436':[(PF,'Slay,'),(AB,'ABER'),(AB,'GEMÜTLICH')]}
import glob
g='EBG.ttf'
_F=V.F
def FF(n,s):
    if n=='G':
        return ImageFont.truetype(g,s)
    return _F(n,s)
V.F=FF
for s,L in ST.items():
    i=next(x for x in P if x.endswith(s) and P[x]['k'] in('T-Shirt','Stofftasche') and 'Statement' in P[x]['t']);bag=P[i]['k']=='Stofftasche'
    for mode,c in(('hell',BL),) if bag else (('hell',BL),('dunkel',CR)):
        pr=stack([(a,b,c) for a,b in L],cap=1880)
        if bag:
            pr=pr.crop(pr.getbbox());k=min(3420/pr.width,3420/pr.height);pr=pr.resize((round(pr.width*k),round(pr.height*k)),Image.LANCZOS);o=Image.new('RGBA',(3600,3600),(0,0,0,0));o.alpha_composite(pr,((3600-pr.width)//2,(3600-pr.height)//2))
        else:o=canvas(pr)
        save(o,i,mode)
# 3 Memes
src=open(R+'pruefung/memecard.py').read().split("m=json.load")[0];ns={};exec(src,ns)
KM={'8052180':10,'4226260':5,'1680084':2,'9702484':4,'0778068':7,'9342420':9,'0451156':6,'8086996':3}
for s,n in KM.items():
    i=next(x for x in P if x.endswith(s) and P[x]['k']=='T-Shirt');f=f'{i}_dunkel.png'
    ns['conv'](R+f'kunstmeme/km{n:02d}_card.png',O+f,4500,5400,200,4300,40,4740);M[i]={'dunkel':f}
# 1 Tasse, Halstuch
i=next(x for x in P if x.endswith('8332884') and P[x]['k']=='Tasse')
pr=stack([('Anton-Regular.ttf','ICH GEHE.',(200,58,35)),(AB,'DIE KAFFEE-',(20,20,20)),(AB,'MASCHINE BLEIBT.',(20,20,20)),(AB,'VIEL GLÜCK.',(20,20,20))],cap=1500);pr=pr.crop(pr.getbbox());k=820/pr.width;pr=pr.resize((820,round(pr.height*k)),Image.LANCZOS)
o=Image.new('RGBA',(2475,1155),(0,0,0,0));[o.alpha_composite(pr,(c-410,578-pr.height//2)) for c in(619,1856)];save(o,i,'hell')
i=next(x for x in P if P[x]['k']=='Hunde-Halstuch' and x.endswith('0786388'));a=Image.open(R+'besonderes/hal1.png').convert('RGBA');b=a.crop(a.getbbox());o=Image.new('RGBA',a.size,(0,0,0,0));o.alpha_composite(b,((a.width-b.width)//2,495));save(o,i,'hell')
# 6 Komma weg
from scipy import ndimage as nd
def komma(f,i,mode):
    im=Image.open(R+f).convert('RGBA');a=np.array(im);l,n=nd.label(a[...,3]>40);B=nd.find_objects(l)
    big=[(j,b) for j,b in enumerate(B,1) if (b[0].stop-b[0].start)>30]
    # Komma: kleine Komponente ganz rechts, tiefer als Nachbarn
    H=a.shape[0];q=[(j,b) for j,b in big if (b[1].stop-b[1].start)<.05*H and (b[0].stop-b[0].start)<.13*H and b[1].stop>max(x[1].stop for _,x in big)-12 and a[b[0],b[1]][l[b[0],b[1]]==j][0][0]>a[b[0],b[1]][l[b[0],b[1]]==j][0][2]+60]
    print(f,len(q),[(b[0].start,b[0].stop,b[1].start,b[1].stop) for _,b in q]);assert len(q)==1
    j,b=q[0];a[l==j]=0
    # weiche Kante des Kommas
    a[b[0].start-6:b[0].stop+6,b[1].start-4:b[1].stop+8]=0
    r=(a[...,3]>40)
    y=b[0].start+2;y0=y
    while r[y0].any():y0-=1
    y1=y
    while r[y1].any():y1+=1
    xs=np.where(r[y0:y1].any(0))[0];ln=Image.fromarray(a[y0:y1,xs[0]:xs[-1]+1]);L=b[1].stop-xs[0]
    a[y0:y1]=0;o=Image.fromarray(a);o.alpha_composite(ln.resize((L,y1-y0),Image.LANCZOS),(int(xs[0]),y0));save(o,i,mode)
h=next(x for x in P if x.endswith('6550228') and P[x]['k']=='Hoodie');t=next(x for x in P if x.endswith('0074964') and P[x]['k']=='Stofftasche');fl=next(x for x in P if x.endswith('5528532') and P[x]['k']=='Trinkflasche')
komma('hq/hast_du_schon_gegessen_oma_hq_hell.png',h,'hell');komma('hq/hast_du_schon_gegessen_oma_hq_dunkel.png',h,'dunkel');komma('ht/hast_du_schon_gegessen_oma_t_hell.png',t,'hell');komma('flasche8/16029035528532.png',fl,'hell')
json.dump(M,open('M3112.json','w'));print(len(M),sum(len(v) for v in M.values()))

its=[(v[x],x) for i,v in M.items() for x in v]
for p in range(0,len(its),78):
    q=its[p:p+78];s=Image.new('RGB',(13*150,6*182),'black')
    for n,(f,x) in enumerate(q):
        im=Image.open(O+f).resize((146,175 if True else 146));b=Image.new('RGBA',im.size,(255,)*4 if x=='hell' else ((25,60,45,255) if n%2 else (115,38,60,255)));b.alpha_composite(im.convert('RGBA'));s.paste(b.convert('RGB'),(n%13*150,n//13*182))
    s.save(f'k{p//78}.jpg',quality=88)

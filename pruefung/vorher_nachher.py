import sys,json,os,urllib.request,glob,numpy as np
import concurrent.futures as cf
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,'/home/claude/halbernst-druckdateien/pruefung')
G='/usr/share/fonts/truetype/google-fonts/ofl/'
_t=ImageFont.truetype
def tt(f,*a,**k):
    if not os.path.exists(f):
        c=glob.glob(G+'*/'+f)+glob.glob('/usr/share/fonts/**/'+f,recursive=True); f=c[0]
    return _t(f,*a,**k)
ImageFont.truetype=tt
import sq
P=json.load(open('P.json'));D=json.load(open('D.json'));N=1400
os.makedirs('hi',exist_ok=True)
def get(i,c=None):
    f=f'hi/{i}_{(c or "x").replace(" ","")}.png'
    if not os.path.exists(f):
        u=(D[i][c] if c else P[i]['u']).split('?')[0]+'?width=1400';
        for _ in range(5):
            try: urllib.request.urlretrieve(u,f+'.t');Image.open(f+'.t').load();os.replace(f+'.t',f);break
            except Exception as e: err=e
    im=Image.open(f).convert('RGBA');b=Image.new('RGBA',im.size,(255,)*4);b.alpha_composite(im);return b.convert('RGB').resize((N,N))
def blank(ids,c=None,q=80):
    with cf.ThreadPoolExecutor(12) as ex: A=np.stack([np.array(x)[250:1300] for x in ex.map(lambda i:get(i,c),ids)])
    L=A.sum(3);k=np.argsort(L,0)[int(len(ids)*q/100)]
    r=np.array(get(ids[0],c));r[250:1300]=np.take_along_axis(A,k[None,...,None],0)[0];return Image.fromarray(r)
full=lambda s:next(i for i in P if i.endswith(s) )
def ty(k): return sorted(i for i in P if P[i]['k']==k and P[i]['u'])
tees=ty('T-Shirt');txt=[i for i in D if P[i]['k']=='T-Shirt' and 'Kunst' not in P[i]['t'] and 'Statement' not in P[i]['t']]
def dk(c): return blank([i for i in txt if D[i].get(c)][:120:5],c,15)
def F(n,s): return ImageFont.truetype(n,s)
def ink(f,t,col):
    f=F(f,900);l,a,r,b=f.getbbox(t);im=Image.new('RGBA',(r-l+500,b-a+500),(0,0,0,0));ImageDraw.Draw(im).text((250-l,250-a),t,font=f,fill=col+(255,));return im.crop(im.split()[3].getbbox())
def stack(L,W0=4100,gap=150,cap=1900):
    I=[]
    for x in L:
        m=ink(*x);s=min(W0/m.width,cap/m.height);I.append(m.resize((round(m.width*s),round(m.height*s))))
    o=Image.new('RGBA',(W0,sum(m.height for m in I)+gap*(len(I)-1)),(0,0,0,0));y=0
    for m in I:o.alpha_composite(m,((W0-m.width)//2,y));y+=m.height+gap
    return o
def put(bl,pr,cx,top,w,hmax=.38):
    b=bl.convert('RGBA');s=min(w*N/pr.width,hmax*N/pr.height);p=pr.resize((round(pr.width*s),round(pr.height*s)),Image.LANCZOS);b.alpha_composite(p,(round(cx*N-p.width/2),round(top*N)));return b.convert('RGB')
R,B=(214,64,38),(20,20,20);CR=(245,240,228);Y=(255,190,40)
def num(big,segs,C=sq.LIGHT):
    sq._raw.clear();o=sq.render([(c,w.split()) for c,w in segs],C,4500,5400,4100,4700,top=40,big=(big,'R') if big else None)[0];return o.crop(o.getbbox())
out=[]
def add(t,a,b,box): out.append((t,a.crop([int(v*N) for v in box]),b.crop([int(v*N) for v in box])))
TB=(.2,.16,.8,.76)
if __name__=='__main__':
    # Tasse
    i=full('6388332884') if any(x.endswith('6388332884') for x in P) else full('8332884')
    a=get(i);mb=blank(ty('Tasse')[:60:3]+ty('Tasse')[-8:],None,85)
    add('1 Tasse Ich gehe: Rand abgeschnitten',a,put(mb,stack([('Anton-Regular.ttf','ICH GEHE.',R),('ArchivoBlack-Regular.ttf','DIE KAFFEE-',B),('ArchivoBlack-Regular.ttf','MASCHINE BLEIBT.',B),('ArchivoBlack-Regular.ttf','VIEL GLÜCK.',B)],cap=1500),.511,.36,.36,.36),(.15,.12,.9,.87))
    # Halstuch
    i=next(x for x in P if P[x]['k']=='Hunde-Halstuch' and "war's" in P[x]['t'].replace('’',"'"));a=get(i);b=a.copy()
    ImageDraw.Draw(b).rectangle((.36*N,.30*N,.68*N,.485*N),fill=a.getpixel((int(.5*N),int(.52*N))))
    st=stack([('Anton-Regular.ttf',"ICH WAR'S",(245,245,240)),('Anton-Regular.ttf','NICHT.',Y)],gap=250);add('2 Halstuch: oben abgeschnitten',a,put(b,st,.5,.34,.24,.2),(.05,.12,.95,.9+.12))
    DH,FG,NV=dk('Dark Heather'),dk('Forest Green'),dk('Navy')
    wb=blank(tees[:200:8],None,85)
    def art(t,suf,c,bl):
        i=next(x for x in tees if x.endswith(suf));a=get(i,c);w=np.array(get(i)).astype(float);wh=np.array(wb).astype(float)
        dark=np.clip((wh-w).max(2)/200,0,1);dark[dark<.09]=0
        m=np.zeros((N,N,4),'uint8');red=(w[...,0]-w[...,1]>70)
        ys=np.where(red[300:600,400:1000].sum(1)>8)[0]+300;hb=ys.max()+3 if len(ys) else 0
        m[...,:3]=CR;m[:hb,:,:3]=Y;m[...,3]=(np.clip(dark*1.25,0,1)*255);m[:300]=0;m[950:]=0;m[:,:380]=0;m[:,1010:]=0
        b=bl.convert('RGBA');b.alpha_composite(Image.fromarray(m));add(t,a,b.convert('RGB'),TB)
    art('3 Glückskäfer: Käfer kaum sichtbar','1241940','Dark Heather',DH)
    art('4 Kraut und Rüben: Rübe kaum sichtbar','8239956','Forest Green',FG)
    art('5 Nicht dick: Nashorn kaum sichtbar','2504916','Dark Heather',DH)
    def age(t,suf,pr,bl=wb,k='T-Shirt',box=TB,cx=.496,top=.227,w=.324):
        i=next(x for x in ty(k) if x.endswith(suf));add(t,get(i),put(bl,pr,cx,top,w),box)
    age('6 T-Shirt 50: Zahl steht links','8269012',num('50',[('B','EIN HALBES JAHRHUNDERT. DIE BESSERE HÄLFTE KOMMT.')]))
    age('7 T-Shirt 29: Zahl steht links','6231636',num('29',[('B','ZUM ERSTEN MAL. WEITERE FOLGEN.')]))
    kb=blank(ty('Kindershirt'),None,80)
    age('8 Kindershirt 11: Zahl steht links','6457940',num('11',[('B','ZU ALT FÜR SPIELZEUG. SAGT KEINER AUSSER MIR.')]),kb,'Kindershirt',(.2,.14,.8,.74),.498,.206,.30)
    age('9 T-Shirt Delulu: klein','1599828',stack([('Pacifico-Regular.ttf','Delulu',B),('ArchivoBlack-Regular.ttf','IST AUCH',B),('ArchivoBlack-Regular.ttf','EINE LÖSUNG',B)]))
    age('10 T-Shirt Romantisiere: klein','0127060',stack([('Pacifico-Regular.ttf','Romantisiere',B),('Pacifico-Regular.ttf','dein Leben.',B),('ArchivoBlack-Regular.ttf','AUCH MONTAGS',B)]))
    # Meme ohne Karte
    i=next(x for x in tees if x.endswith('9702484'));a=get(i,'Navy');w=get(i);wa=np.array(w).astype(float);d=(np.array(wb).astype(float)-wa).max(2)
    rows=np.where((d[300:1000,480:900]>50).mean(1)>.7)[0]+300;cols=np.where((d[rows[0]+20:rows[-1]-20]>50).mean(0)>.85)[0]
    ph=w.crop((cols[0],rows[0],cols[-1],rows[-1])).convert('RGBA');W=2000;ph=ph.resize((W,round(W*ph.height/ph.width)))
    tx=[('Ich, wenn jemand schreibt:'),('Wir müssen reden.')];f=F('ArchivoBlack-Regular.ttf',128);pr=Image.new('RGBA',(W,360+ph.height),(0,0,0,0));dr=ImageDraw.Draw(pr)
    for n,l in enumerate(tx):dr.text((0,n*160),l,font=f,fill=CR+(255,))
    pr.alpha_composite(ph,(0,360));add('11 Kunst-Meme dunkel: Schrift auf Karte blass',a,put(NV,pr,.496,.227,.30),TB)
    i=next(x for x in ty('Stofftasche') if x.endswith('0074964'));bb=blank(ty('Stofftasche')[:60],None,85)
    add('12 Tasche Oma: Komma nach Fragezeichen',get(i),put(bb,num(None,[('R','HAST DU SCHON GEGESSEN?'),('B','OMA.')]),.499,.499,.297,.297),(.25,.42,.75,.92))
    t=300;s=Image.new('RGB',(3*(2*t+30),4*(t+62)+10),'white');d=ImageDraw.Draw(s);f=F('DejaVuSans-Bold.ttf',17);g=F('DejaVuSans.ttf',14)
    for n,(ti,a,b) in enumerate(out):
        x=n%3*(2*t+30)+10;y=n//3*(t+62)+5;d.text((x,y),ti,font=f,fill='black');d.text((x,y+24),'Vorher',font=g,fill='#a00');d.text((x+t+4,y+24),'Nachher (Entwurf)',font=g,fill='#070')
        s.paste(a.resize((t,t)),(x,y+44));s.paste(b.resize((t,t)),(x+t+4,y+44))
    s.save('Vorher_Nachher_2026-12-31.png');print(s.size)

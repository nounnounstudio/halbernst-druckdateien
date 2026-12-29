import json,os,re,sys
from PIL import Image,ImageDraw,ImageFont
import numpy as np, sq
from sq import render,LIGHT,DARK
sq.HY.update({'KAISERSCHMARRN.':'KAISER~SCHMARRN.','BEZIEHUNGSARBEIT.':'BEZIEHUNGS~ARBEIT.','STADTMUSIKANTEN':'STADT~MUSIKANTEN','ERWACHSENSEIN':'ERWACHSEN~SEIN','GRUNDGEFÜHL.':'GRUND~GEFÜHL.','PFLICHTGEFÜHL.':'PFLICHT~GEFÜHL.','PFLEGEKRAFT,':'PFLEGE~KRAFT,'})
from gen_ht import parse
W,H,BW,HMAX,TOP=4500,5400,4100,4700,40
P=json.load(open('audit/P.json'));F=json.load(open('audit/F.json'))
F={i:r for i,r in F.items() if P[i]['k']=='T-Shirt' and i!='16082969067860'}
FT={'P':ImageFont.truetype('Pacifico-Regular.ttf',900),'A':ImageFont.truetype('ArchivoBlack-Regular.ttf',900),'F':ImageFont.truetype('AbrilFatface-Regular.ttf',900),'N':ImageFont.truetype('Anton-Regular.ttf',900)}
g=ImageFont.truetype('EBGaramond-Italic.ttf',900); g.set_variation_by_axes([650]); FT['G']=g
def ink(f,t,col):
    f=FT[f]; l,tt,r,b=f.getbbox(t); im=Image.new('RGBA',(r-l+500,b-tt+500),(0,0,0,0)); ImageDraw.Draw(im).text((250-l,250-tt),t,font=f,fill=col+(255,)); return im.crop(im.split()[3].getbbox())
def stack(lines,W0=BW,H0=HMAX,gap=150,cap=.40):
    ims=[im if isinstance(im,Image.Image) else ink(*im) for im in lines]; ims=[(lambda s:i.resize((round(i.width*s),round(i.height*s)),Image.LANCZOS))(min(W0/i.width,H0*cap/i.height)) for i in ims]
    tot=sum(i.height for i in ims)+gap*(len(ims)-1); s=min(1,H0/tot); out=Image.new('RGBA',(W,H),(0,0,0,0)); y=TOP
    for i in ims:
        q=i.resize((round(i.width*s),round(i.height*s)),Image.LANCZOS) if s<1 else i
        out.alpha_composite(q,(round(W/2-q.width/2),round(y))); y+=q.height+gap*s
    return out
ST={'Introvertiert':'G:Intro-|G:vertiert,|A:ABER GUT|A:ANGEZOGEN','Lass mal':'A:LASS MAL|P:vibe|P:checken','Ich hab’s':'G:Ich hab’s|G:verstanden,|A:ICH HÖR|A:NUR NICHT ZU','Mein Kater':'A:MEIN KATER|P:hat mich|P:adoptiert','Slay':'P:Slay,|A:ABER|A:GEMÜTLICH','Girl Dinner':'P:Girl|P:Dinner|A:CLUB','Main Char':'P:Main|P:Character|A:ENERGY','Meine Pfl':'A:MEINE|A:PFLANZEN|A:UND ICH|P:Me-Time','Katzenmama':'P:Katzen-|P:mama|A:VOLLZEIT,|A:UNBEZAHLT','Kaffee, Kater':'G:Kaffee,|G:Kater,|G:Kopfkino.','Plant Mom':'P:Plant|P:Mom|A:MEHR PFLANZEN|A:ALS PROBLEME.|A:FAST.','Lieber Hund':'P:Lieber|P:Hund|A:ALS DRAMA','Ich bin nicht zickig':'G:Ich bin|G:nicht zickig,|A:ICH HAB|A:NUR GRENZEN','Heute ist ein':'A:HEUTE IST EIN|P:Jogging-|P:hosen-Tag','Ich gieße':'G:Ich gieße|G:nicht,|G:ich führe|G:Beziehungen.','Beste Freundin':'P:Beste|P:Freundin.|A:KEIN PLAN,|A:ABER DABEI'}
SC={'Das kommt mir pf':'n629','Ich verstehe nur Sp':'n626','Das kommt mir nord':'n625','Das kommt mir sä':'n618','Ohne Gaffee':'n178','Zwischen Harz':'n184','Kamel':'n406','Brüllender':'n403','Nashorn':'n407','Pferd mit gold':'n405','Adler mit':'n404','Sixpack':'n529','Mein Tempo':'n527','Guter Junge':'n509','Alles gut |':'n528','Prost':'n514','Delfin':'n510','Rawr':'n521','Gemüse':'n516','Montag |':'n518','Bitte Abstand':'igel','Bild konnte':'kaputt','Ich, wenn der Paket':'km08'}
CR=(245,240,228);BL=(30,30,30)
def star(col):
    import math
    im=Image.new('RGBA',(1700,420),(0,0,0,0));d=ImageDraw.Draw(im)
    for cx,cy,r in [(250,240,150),(850,210,200),(1450,240,150)]:
        d.polygon([(cx+(r if k%2==0 else r*.42)*math.sin(k*math.pi/5),cy-(r if k%2==0 else r*.42)*math.cos(k*math.pi/5)) for k in range(10)],fill=col+(255,))
    return im.crop(im.getbbox())
def make(i,mode):
    t=P[i]['t'];C=LIGHT if mode=='hell' else DARK;R,B=C['R'],C['B']
    for k,v in ST.items():
        if t.startswith(k) and 'Statement' in t: 
            c=BL if mode=='hell' else CR; return stack([(a.split(':',1)[0],a.split(':',1)[1],c) for a in v.split('|')])
    for k,v in SC.items():
        if t.startswith(k):
            f=f'/tmp/src/{v}_{mode}.png'; f=f if os.path.exists(f) else f'/tmp/src/{v}_hell.png'
            im=Image.open(f).convert('RGBA'); a=im.split()[3].point(lambda x:255 if x>12 else 0); im=im.crop(a.getbbox()); s=min(BW/im.width,HMAX/im.height); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
            o=Image.new('RGBA',(W,H),(0,0,0,0)); o.alpha_composite(im,(round(W/2-im.width/2),TOP)); return o
    if t.startswith('Merry'): return stack([('P','Merry',R),('N','& MÜDE',B)],cap=.55)
    if t.startswith('HALBERNST'): return stack([('N','HALB',B),('N','ERNST',R),('A','HUMOR ZUM ANZIEHEN',B)],cap=.46)
    if t.startswith('Halb ernst'): return stack([star(R).resize((900,round(900*star(R).height/star(R).width))) if 0 else ('F','Halb',B),('F','ernst.',B),('F','Ganz',R),('F','ehrlich.',R)],gap=170)
    if t.startswith('Stiefel'):
        def row(a,b):
            tx=stack([('N',a,B),('N',b,B)],W0=2700,H0=2200,gap=110,cap=.5); tx=tx.crop(tx.getbbox()); h=tx.height; o=Image.new('RGBA',(1300+tx.width,h),(0,0,0,0)); d=ImageDraw.Draw(o); s=1000; y=(h-s)//2
            d.rectangle((0,y,s,y+s),outline=B+(255,),width=90); d.line([(190,y+480),(430,y+740),(960,y+60)],fill=R+(255,),width=150,joint='curve'); o.alpha_composite(tx,(1300,0)); return o
        return stack([row('STIEFEL','GEPUTZT'),row('ERWARTUNGEN','HOCH')],gap=330,cap=.5)
    big,segs=parse(t.split(' | ')[0]); sq._raw.clear(); return render(segs,C,W,H,BW,HMAX,top=TOP,big=big)[0]
if __name__=='__main__':
    os.makedirs('ts_out',exist_ok=True); m={}
    for i in F:
        for mode in ('hell','dunkel'):
            f=f'ts_out/{i}_{mode}.png'
            if not os.path.exists(f): make(i,mode).save(f)
        m[P[i]['t']]={k:f'{i}_{k}.png' for k in ('hell','dunkel')}; print(len(m),flush=True)
    json.dump(m,open('ts_map.json','w'),ensure_ascii=False)

import json,os
from PIL import Image
import gen_ts as G
from gen_ts import P,ink,BL,CR
from hp import make as hpmake
from sq import LIGHT,DARK
F=json.load(open('audit/F.json'));rm=json.load(open('raster_map.json'));ht=json.load(open('ht_map.json'))
G.ST.update({'Nur noch':'A:NUR NOCH|A:EINE|P:Monstera','Hundemama':'P:Hunde-|P:mama|A:MIT HANG|A:ZUM SOFA','Delulu':'P:Delulu|A:IST AUCH|A:EINE LÖSUNG','Soft Life':'P:Soft|P:Life.|A:HARTES|A:NEIN.','Mental geht':'A:MENTAL GEHT’S|A:MIR GUT.|G:Körperlich|G:bin ich ein|G:Croissant.'})
os.makedirs('rest_out',exist_ok=True);m={}
def fitbox(im,x0,x1,y0,y1,center):
    im=im.convert('RGBA');im=im.crop(im.split()[3].point(lambda x:255 if x>12 else 0).getbbox());s=min((x1-x0)/im.width,(y1-y0)/im.height);im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    o=Image.new('RGBA',(3600,3600),(0,0,0,0));o.alpha_composite(im,(round((x0+x1-im.width)/2),round((y0+y1-im.height)/2) if center else y0));return o
for i in F:
    k,t=P[i]['k'],P[i]['t']
    if k not in('Hoodie','Stofftasche') or t in ht: continue
    m[t]={}
    st=k=='Stofftasche' and 'Statement' in t
    for mode in ('hell',) if k=='Stofftasche' else ('hell','dunkel'):
        if st:
            v=next(v for kk,v in G.ST.items() if t.startswith(kk)); im=G.stack([(*a.split(':',1),BL) for a in v.split('|')],W0=3420,H0=3420,gap=125)
        elif '–' in t: im=hpmake(t.split(' – ')[0],LIGHT if mode=='hell' else DARK)[0]
        else: im=Image.open('ht_out/'+rm[t].get(mode,rm[t]['hell']))
        im=fitbox(im,90,3510,90,3510,True) if k=='Stofftasche' else fitbox(im,360,3240,90,3480,False)
        f=f'{i}_{mode}.png'; im.save('rest_out/'+f); m[t][mode]=f
json.dump(m,open('rest_map.json','w'),ensure_ascii=False);print(len(m))
its=[(v[x],x,t) for t,v in m.items() for x in v];c=13;s=Image.new('RGB',(c*170,((len(its)+c-1)//c)*170),(210,210,210))
for n,(f,x,t) in enumerate(its):
    im=Image.open('rest_out/'+f).resize((166,166),Image.LANCZOS);b=Image.new('RGBA',im.size,(255,255,255,255) if x=='hell' else (25,60,45,255));b.alpha_composite(im);s.paste(b.convert('RGB'),(n%c*170+2,n//c*170+2))
s.save('rest.jpg',quality=88)

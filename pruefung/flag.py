import json,collections
from PIL import Image,ImageDraw
P=json.load(open('P.json'));M=json.load(open('M.json'))
REF={'T-Shirt':(.31,.38,.496),'Kindershirt':(.30,.345,.498),'Hoodie':(.265,.316,.517),'Stofftasche':(.297,.297,.499),'Trinkflasche':(.092,.311,.513),'Tasse':(.42,.336,.529)}
F={}
for i,m in M.items():
    k=P[i]['k']
    if k not in REF: continue
    W,H,C=REF[k];r=[]
    if m['w']<.88*W and m['h']<.88*H: r.append('klein')
    if m['w']*m['h']<.35*W*H and m['h']<.4*H: r.append('flach')
    if abs(m['cx']-C)>.012: r.append('schief')
    if r: F[i]=r
json.dump(F,open('F.json','w'))
c=collections.Counter((P[i]['k'],x) for i,r in F.items() for x in r);print(c)
c=collections.Counter((P[i]['k'],P[i]['t'].split(' | ')[-1]) for i,r in F.items() if 'klein' in r);print('klein',c.most_common(40))
c=collections.Counter((P[i]['k'],P[i]['t'].split(' | ')[-1]) for i,r in F.items() if 'flach' in r);print('flach',c.most_common(40))
def sheet(ids,name,c=12):
    s=Image.new('RGB',(c*170,((len(ids)+c-1)//c)*186),'white');d=ImageDraw.Draw(s)
    for n,i in enumerate(ids):
        im=Image.open(f'img/{i}.jpg').convert('RGBA');bg=Image.new('RGBA',im.size,(255,255,255,255));bg.alpha_composite(im);bg=bg.convert('RGB');w,h=bg.size
        bg=bg.crop((int(.18*w),int(.18*h),int(.82*w),int(.82*h))).resize((166,166));s.paste(bg,(n%c*170,n//c*186));d.text((n%c*170+2,n//c*186+168),' '.join(F.get(i,[]))+' '+i[-5:],fill='red')
    s.save(name,quality=80)
sheet([i for i in F if P[i]['k']!='T-Shirt'],'f_rest.jpg');sheet([i for i in F if P[i]['k']=='T-Shirt'][:180],'f_tee.jpg',15)

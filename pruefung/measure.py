import json,numpy as np,collections
from PIL import Image
P=json.load(open('P.json'))
# Suchbereich (Anteile) und Produktkoerper links/rechts
R={'T-Shirt':(.27,.73,.12,.9),'Kindershirt':(.27,.73,.12,.9),'Hoodie':(.33,.67,.2,.62),'Stofftasche':(.27,.73,.45,.93),'Trinkflasche':(.44,.56,.3,.84),'Tasse':(.3,.755,.2,.6),'Kochschürze':(.36,.65,.15,.9),'Thermobecher':(.4,.6,.3,.8)}
out={}
for i,p in P.items():
    if p['k'] not in R or not p['u']: continue
    im=Image.open(f'img/{i}.jpg').convert('RGBA');bg=Image.new('RGBA',im.size,(255,255,255,255));bg.alpha_composite(im)
    a=np.array(bg.convert('RGB').resize((700,700))).astype(int);x0,x1,y0,y1=[int(v*700) for v in R[p['k']]]
    r=a[y0:y1,x0:x1];med=np.median(r.reshape(-1,3),axis=0)
    d=np.abs(r-med).max(2)>70
    ys=np.where(d.sum(1)>=2)[0];xs=np.where(d.sum(0)>=2)[0]
    if len(xs)==0: out[i]=None;continue
    out[i]=dict(w=(xs[-1]-xs[0])/700,h=(ys[-1]-ys[0])/700,cx=(xs[0]+xs[-1])/2/700+x0/700,top=(ys[0]+y0)/700,bot=(ys[-1]+y0)/700)
json.dump(out,open('M.json','w'))
for k in R:
    v=[m for i,m in out.items() if P[i]['k']==k and m]
    if not v: continue
    f=lambda q:[round(float(x),3) for x in np.percentile([m[q] for m in v],[0,10,50,90,100])]
    print(k,len(v),'leer',sum(1 for i,m in out.items() if P[i]['k']==k and not m),*(f'{q}:{f(q)}' for q in ['w','h','cx','top']))

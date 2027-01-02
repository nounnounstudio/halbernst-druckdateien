# wie left.py, teilt aber zusammengewachsene kleine Zeilen (Umlautpunkte) und meldet schon ab 5 % Rest rechts
import json,sys,numpy as np
from PIL import Image
P=json.load(open('P.json'));B=json.load(open(sys.argv[1]));out={}
for i,p in P.items():
    if p['k'] not in('T-Shirt','Kindershirt') or not p['u']: continue
    a=np.array(Image.open(f'img/{i}.jpg').convert('RGB').resize((700,700))).astype(int)[84:630,189:511]
    d=np.abs(a-np.median(a.reshape(-1,3),axis=0)).max(2)>70
    rows=d.sum(1)>=2;b=[];s=None
    for y in range(len(rows)+1):
        v=y<len(rows) and rows[y]
        if v and s is None:s=y
        if not v and s is not None:
            if y-s>=5:
                q=[(s,y)] if y-s<8 else [(s,(s+y)//2),((s+y)//2,y)]
                for s0,y0 in q:
                    x=np.where(d[s0:y0].any(0))[0];b.append((s0,y0,x[0],x[-1]))
            s=None
    if len(b)<2: continue
    L=min(q[2] for q in b);R=max(q[3] for q in b);W=R-L
    if all(q[2]-L<=7 for q in b) and any(R-q[3]>.05*W for q in b): out[i]=round(float(max(R-q[3] for q in b)/W),2)
new=[i for i in out if i not in B];print(len(out),len(new),'befund nicht gefunden',[i for i in B if 'links' in B[i][0] and i not in out])
json.dump(new,open('left_new.json','w'))
for i in new: print(i,out[i],P[i]['t'][:70])

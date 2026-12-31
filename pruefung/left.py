import json,numpy as np
from PIL import Image
P=json.load(open('P.json'));out={}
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
                x=np.where(d[s:y].any(0))[0];b.append((s,y,x[0],x[-1]))
            s=None
    if len(b)<2: continue
    L=min(q[2] for q in b);R=max(q[3] for q in b);W=R-L
    # linksbuendig: alle Zeilen beginnen links, mindestens eine endet deutlich vor rechts
    if all(q[2]-L<=6 for q in b) and any(R-q[3]>.12*W for q in b): out[i]=round(float(max(R-q[3] for q in b)/W),2)
json.dump(out,open('left.json','w'));print(len(out))
import re
num=[i for i in out if re.match(r'\d+\b',P[i]['t'])]
print('Zahl',len(num));
for i in sorted(out,key=lambda i:-out[i]):
    if i not in num: print(i[-7:],out[i],P[i]['t'][:70])

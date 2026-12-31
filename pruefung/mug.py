import json,os,urllib.request,numpy as np
import concurrent.futures as cf
from PIL import Image,ImageDraw
P=json.load(open('P.json'));I=sorted(i for i in P if P[i]['k']=='Tasse')
def dl(i):
    f=f'mug/{i}.jpg'
    if not os.path.exists(f): urllib.request.urlretrieve(P[i]['u'].split('?')[0]+'?width=1400',f)
with cf.ThreadPoolExecutor(16) as ex:list(ex.map(dl,I))
r=[]
for i in I:
    a=np.array(Image.open(f'mug/{i}.jpg').convert('RGB').resize((1400,1400))).astype(int)[280:1130,420:1057]
    d=np.abs(a-np.median(a.reshape(-1,3),axis=0)).max(2)>70
    c=d.sum(0);x=np.where(c>=2)[0];L,R=x[0],x[-1]
    r.append((i,int(L+420),int(R+420),int(d[:,L:L+3].any(1).sum()),int(d[:,R-2:R+1].any(1).sum())))
import collections
print(collections.Counter((a[1]//4*4,a[2]//4*4) for a in r).most_common(25))
json.dump(r,open('mug.json','w'))
S=Image.new('RGB',(1500,1500),'white');d=ImageDraw.Draw(S)
sel=[a for a in r if a[2]-a[1]>=500]
print(len(sel))
sel=sorted(sel,key=lambda a:-(a[3]+a[4]))
n=0
for part in range(0,len(I),50):
    ids=I[part:part+50];s=Image.new('RGB',(5*300,10*170),'white');d=ImageDraw.Draw(s)
    for n,i in enumerate(ids):
        im=Image.open(f'mug/{i}.jpg').convert('RGB').crop((400,380,1080,1080));im=im.resize((290,int(290*700/680)));y=im.size[1]
        im=im.crop((0,y//2-78,290,y//2+78));s.paste(im,(n%5*300,n//5*170));d.text((n%5*300,n//5*170+157),i[-7:],fill='red')
    s.save(f'm_{part//50}.jpg',quality=88)

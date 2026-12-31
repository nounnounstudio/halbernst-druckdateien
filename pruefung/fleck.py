# Kakao und Tee: grauen Scan-Rest hinter der Pflanze entfernen, weiße Blüten/Schnittflächen weiß füllen
import sys,numpy as np
sys.path.insert(0,'pruefung')
from PIL import Image
from scipy import ndimage as nd
from gelb import bands
SEED={'kakao':[(235,200)],'tee':[(364,592),(382,590),(383,600),(388,404),(420,520),(454,517),(446,520),(427,410),(1160-750,350),(1115-750,545),(1140-750,460),(1150-750,350),(1165-750,345),(1130-750,520),(1100-750,560),(1140-750,500)]}
for n,cut in (('kakao',(3000,1010)),('tee',(2850,1040))):
    d=np.asarray(Image.open(f'ts/pd2/{n}_dunkel2.png')).copy();h=np.asarray(Image.open(f'kunst-pd/{n}_hell.png').convert('RGBA')).astype(int)
    bs=bands(h[:,:,3]);big=max(bs,key=lambda b:b[1]-b[0]);q=slice(big[0],big[1]+1);H=h[q].copy();H[:max(0,cut[1]-big[0]),cut[0]:,3]=0
    a=H[:,:,3:]/255;C=H[:,:,:3]*a+255*(1-a);mn=C.min(axis=2);sat=C.max(axis=2)-mn
    white=(mn>(222 if n=='tee' else 226))&(sat<30); E=int(sys.argv[1]); w2=nd.binary_erosion(white,iterations=E,border_value=1)
    lab,k=nd.label(np.pad(w2,1,constant_values=True)); ids={lab[0,0]}
    for x,y in SEED[n]:
        v=lab[round(y*4500/745)-big[0]+1,round(x*4500/745)+1]; print(n,x,y,v); ids.add(v)
    ids.discard(0); bg=nd.binary_dilation(np.isin(lab,list(ids))[1:-1,1:-1],iterations=E+1)&white
    keep=~bg; l2,k2=nd.label(keep); sz=nd.sum(keep,l2,range(1,k2+1)); keep=np.isin(l2,1+np.nonzero(sz>2500)[0])
    al=nd.gaussian_filter(nd.binary_erosion(keep,iterations=2).astype(float),1.2)
    if n=='tee': al[3880-big[0]:,1500:1990]=0
    O=np.dstack([C,al*255]).clip(0,255).astype('uint8');O[O[:,:,3]==0]=0;d[q]=O
    Image.fromarray(d).save(f'ts/pd2/{n}_dunkel2.png',compress_level=6)
s=Image.new('RGB',(1500,560),(25,28,30))
for k,n in enumerate(('kakao','tee')):
    i=Image.open(f'ts/pd2/{n}_dunkel2.png').crop((900,900,3600,3950));i.thumbnail((745,555));s.paste(i,(k*750,0),i)
s.save('/home/claude/fl/z.png')

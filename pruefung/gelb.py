# Überschrift (oberstes Textband) der Kunstmotiv-T-Shirts für dunkle Stoffe gelb färben; dunkle Zeichnungen aufhellen
import glob,os,sys
import numpy as np
from PIL import Image
Y=(255,190,40);CR=(245,240,228);HELL={'marienkaefer','nashorn','ruebe'};SKIP={'kohl','krake_sw','igel'}
def bands(a,gap=6):
    r=np.nonzero(a.max(axis=1)>20)[0];o=[];s=p=r[0]
    for x in r[1:]:
        if x-p>gap:o.append((s,p));s=x
        p=x
    o.append((s,p));return o
def do(f):
    n=os.path.basename(f)[:-11];a=np.asarray(Image.open(f).convert('RGBA')).copy();b=[x for x in bands(a[:,:,3]) if x[1]-x[0]>25]
    b=[x for x in bands(a[:,:,3]) if x[1]-x[0]>25]; k0=1 if b[0][1]-b[0][0]<200 else 0; h=(b[0][0],b[k0][1]);m=slice(h[0]-3 if h[0]>3 else 0,h[1]+3);z=a[m]; vis=z[:,:,3]>200; med=np.median(z[vis][:,:3],axis=0)
    a[m][:,:,:3]=Y; a[m,:,:3]=Y
    if n in HELL:
        hl=np.asarray(Image.open(f.replace('_dunkel','_hell')).convert('RGBA')).astype(float);big=max(bands(hl[:,:,3]),key=lambda x:x[1]-x[0]);q=slice(h[1]+4,b[-2][0]-4) if n=='marienkaefer' else slice(big[0],big[1]+1)
        L=hl[q][:,:,:3].mean(axis=2)/255;al=np.clip((1-L)*1.25,0,1)*hl[q][:,:,3]; a[q,:,:3]=CR; a[q,:,3]=al.astype('uint8')
    a[a[:,:,3]==0]=0
    Image.fromarray(a).save(f'ts/pd2/{n}_dunkel2.png',compress_level=9); return n,h,med.astype(int).tolist(),len(b)
if __name__=='__main__':
    from multiprocessing import Pool
    F=[f for f in sorted(glob.glob('kunst-pd/*_dunkel.png')+glob.glob('kunst-neu/shirt/*_dunkel.png')) if os.path.basename(f)[:-11] not in SKIP]
    with Pool(4) as p: R=p.map(do,F)
    for r in R:
        if abs(r[1][1]-r[1][0]-400)>200 or r[2][0]<150 or r[2][1]>70: print('prüfen',r)
    print(len(R),R[:3])

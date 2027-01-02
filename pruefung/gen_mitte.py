# Setzt linksbuendige Zeilen mittig. Design, Groesse und Farben bleiben gleich. Ausgabe mitte/<id>_<hell|dunkel>.png und mitte/map.json
import json,os,re,subprocess,sys,numpy as np
from io import BytesIO
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image
P=json.load(open(sys.argv[1]));S=json.load(open(sys.argv[2]))
KID={'16083376832852':718,'16083297108308':784,'16083122815316':724}
def rend(svg): return Image.open(BytesIO(subprocess.run(['rsvg-convert'],input=svg.encode(),capture_output=True,check=True).stdout)).convert('RGBA')
def span(im):
    x=np.where((np.asarray(im)[...,3]>40).any(0))[0];return x[0],x[-1]
def job(a):
    i,mode=a
    if os.path.exists(f'mitte/{i}_{mode}.png'): return i,mode,'schon da'
    if i in KID or i!='15989443232084' and not os.path.exists(f'brust/{S[i]:03d}_{mode}_brust.svg'):
        src=f'neu2/kinder/{KID[i]}_{mode}_brust.png' if i in KID else f'neu-png/{S[i]:03d}_{mode}_brust.png';o=np.array(Image.open(src).convert('RGBA'));al=o[...,3]>40;r=al.any(1)
        e=np.flatnonzero(np.diff(np.r_[0,r.astype(int),0]));L=[list(q) for q in zip(e[::2],e[1::2])];n=np.zeros_like(o);d=[]
        for s,t in L:
            x=np.where(al[s:t].any(0))[0];k=2250-round((x[0]+x[-1])/2);d.append(int(k));y0,y1=max(0,s-3),t+3
            n[y0:y1]=np.maximum(n[y0:y1],np.roll(o[y0:y1],k,1))
        im=Image.fromarray(n);orig=Image.fromarray(o)
    else:
        src=f'anlaesse2/SIL01_{mode}_brust.svg' if i=='15989443232084' else f'brust/{S[i]:03d}_{mode}_brust.svg'
        s=open(src).read();pa=re.findall(r'<path[^>]*/>',s);h=s[:s.index('<path')];f=s[s.rindex('/>')+2:]
        sc=float((re.search(r'scale\(([\d.]+)\)',h) or [0,1])[1]);d=[]
        for p in pa:
            a0,a1=span(rend(h+p+f));d.append(round((2250-(a0+a1)/2)/sc))
        im=rend(h+''.join(f'<g transform="translate({k},0)">{p}</g>' for k,p in zip(d,pa))+f);orig=rend(s)
    fn=f'{i}_{mode}.png';im.save('mitte/'+fn);b0,b1=orig.getbbox(),im.getbbox()
    return i,mode,src,im.size,d,b0,b1
M={}
J=[(i,m) for i in S for m in('hell','dunkel')]
with T(8) as ex:
    for r in ex.map(job,J):
        print(*r);M.setdefault(P[r[0]]['t'],{})[r[1]]=f'{r[0]}_{r[1]}.png'
json.dump(M,open('mitte/map.json','w'),ensure_ascii=False,indent=1);print(len(M))

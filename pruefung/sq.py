from PIL import Image, ImageDraw, ImageFont
import numpy as np, itertools
A='Anton-Regular.ttf'
_F=ImageFont.truetype(A,1200); _asp={}; _raw={}
def asp(line):
    if line not in _asp:
        l,t,r,b=_F.getbbox(line); _asp[line]=(b-t)/(r-l)
    return _asp[line]
def raw(txt,color):
    k=(txt,color)
    if k not in _raw:
        l,t,r,b=_F.getbbox(txt)
        im=Image.new('RGBA',(r-l+40,b-t+40),(0,0,0,0)); ImageDraw.Draw(im).text((20-l,20-t),txt,font=_F,fill=color+(255,))
        a=np.asarray(im)[:,:,3]; ys,xs=np.nonzero(a>0); _raw[k]=im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    return _raw[k]
HY={'LIEBLINGSSCHWESTER.':'LIEBLINGS~SCHWESTER.','GEGENKANDIDATIN.':'GEGEN~KANDIDATIN.','LIEBLINGSONKEL.':'LIEBLINGS~ONKEL.','KAFFEEMASCHINE':'KAFFEE~MASCHINE','JAHRHUNDERT.':'JAHR~HUNDERT.','KUSCHELMODUS':'KUSCHEL~MODUS'}
def joinl(toks):
    s=''
    for i,t in enumerate(toks):
        if t.endswith('~'): s+=t[:-1] if i<len(toks)-1 else t[:-1]+'-'
        else: s+=t+(' ' if i<len(toks)-1 else '')
    return s
def partitions(ws,maxk=6):
    n=len(ws); res=[]
    for k in range(1,min(n,maxk)+1):
        for cuts in itertools.combinations(range(1,n),k-1):
            idx=(0,)+cuts+(n,); res.append([joinl(ws[idx[i]:idx[i+1]]) for i in range(k)])
    return res
def layout(segs,BW,HMAX,cap_ratio=0.42,big=None):
    """segs: list of (color,[words]); big: optional (text,color) for a big number on top. Returns list of (line,color,height) best fit."""
    CAP=HMAX*cap_ratio
    opts=[partitions(w)[:300] for c,w in segs]
    avail=HMAX-(min(BW*asp(big[0]),HMAX*0.42)*1.12 if big else 0)
    best=None
    for combo in itertools.product(*opts):
        hs=[]
        for lines in combo: hs+=[min(BW*asp(l),CAP) for l in lines]
        tot=sum(hs)+0.08*np.mean(hs)*(len(hs)-len(segs))+0.18*np.mean(hs)*(len(segs)-1)
        st=min(1.25,max(1.0,avail/tot))
        sc=0.6*np.std(hs)/np.mean(hs)+2.0*max(0,1-tot*1.25/avail)+3*max(0,tot/avail-1)+0.03*len(hs)+0.3*(st-1)+0.8*max(0,max(hs)/min(hs)/2.8-1)
        if best is None or sc<best[0]: best=(sc,combo,st)
    return best
def render(segs,colors,W,H,BW,HMAX,top=None,big=None):
    sc,combo,st=layout(segs,BW,HMAX,big=big)
    parts=[];gaps=[]
    def fit(im,w,cap,stretch):
        if stretch!=1: im=im.resize((im.width,round(im.height*stretch)),Image.LANCZOS)
        s=w/im.width
        if im.height*s>cap: s=cap/im.height
        return im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    if big:
        b=fit(raw(big[0],colors[big[1]]),BW,HMAX*0.42,1.0); parts.append(b); gaps.append(int(b.height*0.12))
    for (c,_),lines in zip(segs,combo):
        for li,l in enumerate(lines):
            im=fit(raw(l,colors[c]),BW,HMAX*0.42*st,st); parts.append(im)
            gaps.append(int(im.height*0.08) if li<len(lines)-1 else int(im.height*0.18))
    gaps=gaps[:len(parts)-1]
    tot=sum(p.height for p in parts)+sum(gaps); s=min(1,HMAX/tot)
    out=Image.new('RGBA',(W,H),(0,0,0,0))
    y=(top if top is not None else (H-tot*s)/2)
    for i,p in enumerate(parts):
        q=p.resize((round(p.width*s),round(p.height*s)),Image.LANCZOS) if s<1 else p
        out.alpha_composite(q,(round(W/2-q.width/2),round(y))); y+=q.height+(gaps[i]*s if i<len(gaps) else 0)
    return out,[l for ls in combo for l in ls],st
LIGHT={'R':(214,64,38),'B':(20,20,20)}
DARK={'R':(255,190,40),'B':(245,245,240)}

import numpy as np
s=open('/home/claude/repo/pruefung/klein.py').read();exec(s[:s.index('# Thermobecher')])
def stroke(im): # größte waagerechte Strichbreite
    a=np.asarray(im.getchannel('A'))>128;b=0
    for r in a[::6]:
        x=np.flatnonzero(np.diff(np.r_[0,r.astype(int),0]));b=max(b,max(x[1::2]-x[::2],default=0))
    return b
for n in ('mue2','mue3'):
    q=Image.open(f'/home/claude/halbernst-druckdateien/besonderes/{n}.png').convert('RGBA').crop((0,0,1500,340));print(n,stroke(q),q.getbbox())
h=185;k=h/ink('K',WH).height;L=[ink(c,WH) for c in 'KALT.'];L=[x.resize((round(x.width*k),round(x.height*k)),Image.LANCZOS) for x in L];print('neu',[stroke(x) for x in L])
im=Image.new('RGBA',(1500,531));g=135;tot=sum(x.width for x in L)+g*3+30;x=(1500-tot)//2;x0=x
for j,l in enumerate(L):
    im.alpha_composite(l,(x,135+h-l.height));x+=l.width+(g if j<3 else 30)
im.alpha_composite(bar(tot,20,(255,205,0)),(x0,360));im.save(O+'mue1b.png');print(im.getbbox())
b=Image.new('RGB',im.size,(180,0,50));b.paste(im,(0,0),im);b.resize((600,212)).save('/home/claude/fl/m1.png')

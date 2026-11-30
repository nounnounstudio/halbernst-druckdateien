import json,os
from PIL import Image
S='/home/claude/halbernst-druckdateien/kunst-pd/'
R='/home/claude/halbernst-druckdateien/kunst-kat/'
P=json.load(open(S+'plan.json'))
for d in ['hoodie','tasse','tasche','flasche']: os.makedirs(R+d,exist_ok=True)
def load(slug,v):
    im=Image.open(f'{S}{slug}_{v}.png').convert('RGBA'); return im.crop(im.split()[-1].getbbox())
def fit(im,bw,bh):
    s=min(bw/im.width,bh/im.height); return im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
cnt={}
for x in P:
    s,k=x['slug'],x['kategorie']; cnt[k]=cnt.get(k,0)+1
    if k=='Hoodie':
        for v in ('hell','dunkel'):
            d=fit(load(s,v),3400,3800); c=Image.new('RGBA',(4500,5400),(0,0,0,0)); c.paste(d,(2250-d.width//2,1550),d)
            c.save(f'{R}hoodie/{s}_{v}_hoodie.png',optimize=True)
    elif k=='Tasse':
        d=fit(load(s,'hell'),1000,841); c=Image.new('RGBA',(2475,1155),(0,0,0,0))
        for cx in (619,1856): c.paste(d,(cx-d.width//2,157+(841-d.height)//2),d)
        c.save(f'{R}tasse/{s}_tasse.png',optimize=True)
    elif k=='Stofftasche':
        d=fit(load(s,'hell'),3400,2918); c=Image.new('RGBA',(4500,4500),(0,0,0,0))
        c.paste(d,(2250-d.width//2,791+(2918-d.height)//2),d); c.save(f'{R}tasche/{s}_tasche.png',optimize=True)
    elif k=='Trinkflasche':
        d=fit(load(s,'hell'),1150,1900); c=Image.new('RGBA',(2610,3141),(0,0,0,0))
        c.paste(d,(652-d.width//2,1500-d.height//2),d); c.save(f'{R}flasche/{s}_flasche.png',optimize=True)
print(cnt)

# Nachkontrolle eines Gelato-Laufs: createdAt direkt am Variantenbild. Aufruf: nach2.py <Startzeit UTC> <Ergebnisdateien ...>
import json,sys,subprocess,os
def okb(f,z):
    if not z: return False
    try: Image.open(f).convert('RGB').load();return True
    except Exception: return False
from PIL import Image,ImageDraw
T0=sys.argv[1];DK=('Dark Heather','Maroon','Forest Green','Navy','Black');J=[];dk=json.load(open('dk.json'))
c={}
for f in sys.argv[2:]:
  for p in json.load(open(f))['data']['nodes']:
    i=p['id'][-14:];only='Kunst-Meme' in p['title'] or i in dk
    V=[(v['title'],(v['media']['nodes'] or [None])[0]) for v in p['variants']['nodes']]
    N=[(t,m) for t,m in V if not only or t.split(' / ')[0] in DK];n=[(t,m) for t,m in N if m and m['createdAt']>T0];o=sum(m is None for _,m in V)
    st='fertig' if len(n)==len(N) else 'offen' if not n else 'teilweise';c.setdefault(st,[]).append(i)
    fm=p['featuredMedia']
    if st!='fertig' or o or (not only and fm['createdAt']<T0): print(i,p['title'][:50],st,len(n),len(N),'ohne Bild',o,'Hauptbild',fm and fm['createdAt'][:16])
    if st!='offen':
      h=[x for x in n if x[0].split(' / ')[0] not in DK];d=[x for x in n if x[0].split(' / ')[0] in DK]
      for L in (h,d):
        if L: t,m=L[len(J)%len(L)];J.append((i,t.split(' / ')[0],m['image']['url'],p['title']))
print({k:len(v) for k,v in c.items()})
s=186;o=Image.new('RGB',(10*s,(len(J)+9)//10*(s+12)),'white');d=ImageDraw.Draw(o)
for k,(i,t,u,ti) in enumerate(J):
    f=f'neu/{i}_{t.replace(" ","")}.jpg';[subprocess.run(['curl','-sSf','-o',f,u.split('?')[0]+'?width=700']) for z in range(6) if not okb(f,z)]
    im=Image.open(f).convert('RGBA');b=Image.new('RGBA',im.size,(255,)*4);b.alpha_composite(im);w,h=im.size
    bx=(0,0,w,h) if 'flasche' in ti or 'tasche' in ti else (int(.2*w),int(.18*h),int(.8*w),int(.78*h))
    o.paste(b.convert('RGB').crop(bx).resize((s-3,s-3)),(k%10*s,k//10*(s+12)));d.text((k%10*s+2,k//10*(s+12)+s-3),i[-7:]+' '+t,fill='red')
o.save('neu2.jpg',quality=86)

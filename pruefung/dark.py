import json,glob,os,collections,subprocess,concurrent.futures as cf
from PIL import Image,ImageDraw
P=json.load(open('P.json'));dk=json.load(open('dk.json'));V={}
for f in glob.glob('/root/.claude/projects/-home-claude-halbernst-druckdateien/2df77b1b-de3a-5c06-96c2-cba7a3be93a6/tool-results/toolu_*.txt'):
    j=json.load(open(f))['data']
    if 'nodes' not in j: continue
    for p in j['nodes']:
        V[p['id'][-14:]]=[(v['title'],v['media']['nodes'][0] if v['media']['nodes'] else None) for v in p['variants']['nodes']]
D=('Dark Heather','Maroon','Forest Green','Navy','Black')
col=collections.Counter(t.split(' / ')[0] for v in V.values() for t,_ in v);print(col)
print('ohne Bild',{i:sum(m is None for _,m in v) for i,v in V.items() if any(m is None for _,m in v)})
T={}
for i,v in V.items():
    g={}
    for t,m in v:
        c=t.split(' / ')[0]
        if c in D and m: g.setdefault(c,m)
    T[i]=g
old=[];
for i in dk:
    ds={m['createdAt'][:16] for m in T[i].values()}
    a=[c for c,m in T[i].items() if m['createdAt']<'2026-12-31']
    if a: old.append(i);print('ALT',i,P[i]['t'][:60],a)
print(len(dk),'davon dunkel alt',len(old))
json.dump(old,open('old.json','w'))
J=[(i,c,m['image']['url']) for i,g in T.items() for c,m in (list(g.items()) if i not in dk else list(g.items()))]
def dl(x):
    i,c,u=x;f=f'dark/{i}_{c.replace(" ","")}.jpg'
    for _ in range(5):
        if os.path.exists(f):
            try: Image.open(f).convert('RGB').load();return
            except Exception: os.remove(f)
        subprocess.run(['curl','-sSf','-m','60','-o',f,u.split('?')[0]+'?width=500'],capture_output=True)
    return x
with cf.ThreadPoolExecutor(16) as ex: print('kaputt',[x for x in ex.map(dl,J) if x][:3],len(J))
# je Produkt eine dunkle Farbe (wechselnd), dazu alle Farben fuer 20
def cell(f,s):
    im=Image.open(f).convert('RGBA');bg=Image.new('RGBA',im.size,(255,)*4);bg.alpha_composite(im);bg=bg.convert('RGB');w,h=bg.size
    return bg.crop((int(.2*w),int(.18*h),int(.8*w),int(.78*h))).resize((s-3,s-3))
def sheet(L,n,c=10,s=190):
    im=Image.new('RGB',(c*s,(len(L)+c-1)//c*(s+13)),'white');d=ImageDraw.Draw(im)
    for k,(i,q) in enumerate(L):
        im.paste(cell(f'dark/{i}_{q.replace(" ","")}.jpg',s),(k%c*s,k//c*(s+13)));d.text((k%c*s+2,k//c*(s+13)+s-3),i[-7:]+' '+q,fill='red')
    im.save(n,quality=86)
sheet([(i,list(T[i])[k%len(T[i])]) for k,i in enumerate(dk) if T[i]],'d1.jpg')
oth=[i for i in T if i not in dk]
sheet([(i,c) for i in oth for c in list(T[i])[:5]],'d2.jpg')
print('ohne dunkle Farbe',[i for i in T if not T[i]])

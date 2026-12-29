import json,glob,os,re,collections,urllib.request,concurrent.futures as cf
fs=sorted(glob.glob('/tmp/claude-tool-results/*/*.txt'),key=os.path.getmtime)[-9:]
P={}
for f in fs:
    t=open(f).read()
    if 'featuredMedia' not in t: continue
    j=json.loads(t[t.index('{'):t.rindex('}')+1])
    for k,v in j['data'].items():
        for p in v['nodes']:
            m=p['featuredMedia']; u=m['image']['url'] if m and m.get('image') else None
            P[p['id'].split('/')[-1]]=dict(t=p['title'],k=p['productType'],u=u)
json.dump(P,open('P.json','w'),ensure_ascii=False)
print(len(P),collections.Counter(p['k'] for p in P.values())); print('ohne Bild:',[(i,p['t']) for i,p in P.items() if not p['u']])
def dl(i):
    f=f'img/{i}.jpg'
    if P[i]['u'] and not os.path.exists(f):
        try: urllib.request.urlretrieve(P[i]['u'].split('?')[0]+'?width=700',f)
        except Exception as e: return (i,str(e))
with cf.ThreadPoolExecutor(20) as ex: print([r for r in ex.map(dl,P) if r][:5])

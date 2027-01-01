import json,glob,os,collections,subprocess,concurrent.futures as cf
P={}
for f in glob.glob('/root/.claude/projects/-home-claude-halbernst-druckdateien/2df77b1b-de3a-5c06-96c2-cba7a3be93a6/tool-results/toolu_*.txt'):
    t=open(f).read()
    if 'featuredMedia' not in t: continue
    j=json.loads(t[t.index('{'):t.rindex('}')+1])
    for k,v in j['data'].items():
        if k=='shop':continue
        print(k,len(v['nodes']),v['pageInfo']['hasNextPage'])
        for p in v['nodes']:
            m=p['featuredMedia'];u=m['image']['url'] if m and m.get('image') else None
            P[p['id'].split('/')[-1]]=dict(t=p['title'],k=p['productType'],u=u,c=(m or {}).get('createdAt'))
json.dump(P,open('P.json','w'),ensure_ascii=False)
print(len(P),collections.Counter(p['k'] for p in P.values()));print('ohne Bild',[(i,p['t']) for i,p in P.items() if not p['u']])
from PIL import Image
def dl(i):
    f=f'img/{i}.jpg'
    if not P[i]['u']: return
    for _ in range(5):
        if os.path.exists(f):
            try: Image.open(f).convert('RGB').load(); return
            except Exception: os.remove(f)
        r=subprocess.run(['curl','-sSf','-m','60','-o',f,P[i]['u'].split('?')[0]+'?width=700'],capture_output=True,text=True)
    return i,r.stderr
with cf.ThreadPoolExecutor(16) as ex: r=[x for x in ex.map(dl,P) if x]
print('kaputt',len(r),r[:3])

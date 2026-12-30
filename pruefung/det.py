import json,glob,os,re
from collections import Counter
P={}
for f in sorted(glob.glob('/tmp/claude-tool-results/*/*.txt'),key=os.path.getmtime)[-3:]:
    t=open(f).read();j=json.loads(t[t.index('{'):t.rindex('}')+1])['data'];assert j['shop']['name']=='Halbernst'
    for p in j['products']['nodes']:P[p['id']]=p
rest=json.load(open('/home/claude/repo/csv/rest_map.json'));rt=set(rest)
L={};more=0;skip=Counter();amb=0
for i,p in P.items():
    if p['title'] in rt: skip['rest']+=1;continue
    m=[x for x in p['media']['nodes'] if x.get('id')];vs={v['media']['nodes'][0]['id'] for v in p['variants']['nodes'] if v['media']['nodes']}
    used=[x for x in m if x['id'] in vs]
    if len(used)<len(vs): skip['var image beyond 100']+=1
    if not used: skip['none']+=1;continue
    mn=min(x['createdAt'] for x in used)
    if mn<'2026-12-29T12:00': skip['old in use']+=1;continue
    o=[x for k,x in enumerate(m) if x['id'] not in vs and x['createdAt']<mn and k>0]
    more+=p['media']['pageInfo']['hasNextPage'];amb+=sum(1 for x in m if x['id'] not in vs and x['createdAt']>=mn)
    if o:L[i]=[x['id'] for x in o]
n=[x['id'] for p in P.values() for x in p['media']['nodes'] if x.get('id')]
al=[x for l in L.values() for x in l]
print(len(P),len(L),len(al),len(set(al)),more,amb,dict(skip),Counter(len(l) for l in L.values()).most_common(8))
names=[x['image']['url'].split('/')[-1].split('?')[0] for p in P.values() for x in p['media']['nodes'] if x.get('id') in set(al)]
print([z for z in names if not re.match(r'[0-9a-f]{8}-[0-9a-f]{4}-',z)][:10])
c=Counter(x['createdAt'][:10] for p in P.values() for x in p['media']['nodes'] if x.get('id') in set(al));print(c)
json.dump(L,open('det.json','w'))
print(list(L.items())[0][0],al[:3])

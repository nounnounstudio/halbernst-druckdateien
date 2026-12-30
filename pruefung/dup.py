import json,glob,os,urllib.request,io
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
import numpy as np
gone={'75935908233556','75926730998100','75935689310548','75959932420436','75963612365140','75956052230484'}
P={}
for f in sorted(glob.glob('/tmp/claude-tool-results/*/*.txt'),key=os.path.getmtime)[-3:]:
    t=open(f).read()
    j=json.loads(t[t.index('{'):t.rindex('}')+1])['data']
    for p in j['products']['nodes']:P[p['id']]=p
rest=json.load(open('/home/claude/repo/csv/rest_map.json'))
def g(x):
    for _ in range(3):
        try:
            i=Image.open(io.BytesIO(urllib.request.urlopen(x['image']['url']+'&width=160',timeout=30).read())).convert('RGBA');b=Image.new('RGBA',i.size,'white');b.alpha_composite(i)
            return x['id'],np.asarray(b.convert('RGB').resize((160,160))).astype(int)[25:125,30:130]
        except Exception as e: er=e
    return x['id'],None
bad={};dup=0;ex=[];kn=0
with ThreadPoolExecutor(24) as T:
  for i,p in P.items():
    if p['title'] in rest or ' – ' in p['title']: continue
    m=[x for x in p['media']['nodes'] if x.get('id')];vs={v['media']['nodes'][0]['id'] for v in p['variants']['nodes'] if v['media']['nodes']}
    u=[x for x in m if x['id'] not in vs and x['id'].split('/')[-1] not in gone]
    if not u: continue
    D=dict(T.map(g,m));U=[D[x['id']] for x in m if x['id'] in vs and D[x['id']] is not None]
    for x in u:
        a=D[x['id']]
        if a is None: kn+=1;continue
        d=min(np.abs(a-b).mean() for b in U)
        if d<3: dup+=1
        else: bad.setdefault(i,[]).append(x['id']);ex.append((d,p['title'],x))
json.dump(bad,open('bad.json','w'));print('dup',dup,'bad',len(ex),len(bad),'fail',kn);ex.sort(key=lambda z:z[0]);print([round(e[0],1) for e in ex[::10]])
s=Image.new('RGB',(14*130,8*130))
for n,e in enumerate(ex[:112]):
    im=Image.open(urllib.request.urlopen(e[2]['image']['url']+'&width=260')).convert('RGB').resize((260,260)).crop((65,35,195,165));s.paste(im,(n%14*130,n//14*130))
s.save('g.png')

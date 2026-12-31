import json,glob,os
fs=sorted(glob.glob('/tmp/claude-tool-results/*/*.txt'),key=os.path.getmtime)
A={};cur=None
for f in fs:
    t=open(f).read()
    if '"mediaCount"' not in t or '"pageInfo":{"hasNextPage"' not in t: continue
    try: d=json.loads(t[t.index('{'):t.rindex('}')+1])['data']
    except Exception: continue
    if 'products' in d and d['products']['nodes'] and 'status' in str(d['products']['nodes'][0]['media']['nodes'][:1]):
        for p in d['products']['nodes']: A[p['id'][-14:]]=p
        cur=d['products']['pageInfo']
T='2026-12-30T18:17';c={}
for i,p in A.items():
    vs=[v['media']['nodes'][0] if v['media']['nodes'] else None for v in p['variants']['nodes']]
    b=[]
    if any(v is None for v in vs): b.append('Var ohne Bild %d'%sum(v is None for v in vs))
    if any(v and v['createdAt']<T for v in vs): b.append('Var alt')
    ids={v['id'] for v in vs if v}
    o=[m for m in p['media']['nodes'] if m and m['createdAt']<T]
    if o: b.append('alt %d'%len(o))
    if any(m['status']!='READY' for m in p['media']['nodes']): b.append('nicht bereit')
    if p['media']['pageInfo']['hasNextPage']: b.append('>100')
    if 'Stofftasche' in p['title'] and not any('aus der Nähe' in (m['alt'] or '') for m in p['media']['nodes'][1:2]): b.append('keine Nahaufnahme an 2')
    k='Tasche' if 'Stofftasche' in p['title'] else 'Hoodie' if 'Hoodie' in p['title'] else 'Shirt' if 'T-Shirt' in p['title'] else '?'
    c[k]=c.get(k,0)+1
    if b: print(i,p['title'][:50],b)
print(len(A),c,cur)

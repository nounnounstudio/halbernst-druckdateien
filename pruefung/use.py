import json,glob,os,urllib.request
from PIL import Image
P={}
for f in sorted(glob.glob('/tmp/claude-tool-results/*/*.txt'),key=os.path.getmtime)[-3:]:
    t=open(f).read()
    j=json.loads(t[t.index('{'):t.rindex('}')+1])['data']
    for p in j['products']['nodes']:P[p['id']]=p
rest=json.load(open('/home/claude/repo/csv/rest_map.json'));C=[]
for i,p in P.items():
    if p['title'] in rest or 'Hoodie' not in p['title'] or ' – ' in p['title']: continue
    M={x['id']:x for x in p['media']['nodes'] if x.get('id')};g={}
    for v in p['variants']['nodes']:
        if v['media']['nodes']: 
            x=M.get(v['media']['nodes'][0]['id'])
            if x: g.setdefault(x['createdAt'],(v['title'],x))
    k=sorted(g);C.append((p['title'],k[0],g[k[0]],k[-1],g[k[-1]]))
C.sort(key=lambda z:z[1]);json.dump(C,open('use.json','w'))
import sys
W=14;s=Image.new('RGB',(W*150,((len(C)*1+W-1)//W)*150),'white')
for n,c in enumerate(C):
    im=Image.open(urllib.request.urlopen(c[2][1]['image']['url']+'&width=300')).convert('RGB').resize((300,300)).crop((75,40,225,190));s.paste(im,(n%W*150,n//W*150))
s.save('g.png')
for n,c in enumerate(C[:86]): print(n,c[1][5:16],c[3][5:16],c[0][:32],end=' | ')

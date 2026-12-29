import json,re,os
from hp import make
from sq import LIGHT,DARK
m=json.load(open('ht_map.json')); out={}
for t in m:
    main,kind=t.split(' | ')
    if 'Hoodie' not in kind: continue
    slug=re.sub(r'[^a-z0-9]+','_',main.lower())[:40]+'_hp'
    files={}
    for nm,cols in [('hell',LIGHT),('dunkel',DARK)]:
        f=f'{slug}_{nm}.png'
        if not os.path.exists('hp_out/'+f):
            im,ls,st=make(main,cols); im.save('hp_out/'+f)
        files[nm]=f
    out[t]=files; print(len(out),slug,flush=True)
json.dump(out,open('hp_map.json','w'),ensure_ascii=False)

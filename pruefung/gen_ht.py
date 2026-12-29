from sq import *
import re, os, json, sys
def parse(main):
    m=re.match(r'^(\d+),\s+(.*)$',main)
    big=None
    if m: big=(m.group(1),'R'); rest=m.group(2); segs_txt=[('B',rest)]
    elif main.startswith('18 Jahre, '): big=('18','R'); segs_txt=[('R','Jahre'),('B',main[len('18 Jahre, '):])]
    else:
        parts=re.split(r'(?<=[.?!:])\s+',main,maxsplit=1)
        if len(parts)==2: segs_txt=[('R',parts[0]),('B',parts[1])]
        else:
            c=main.split(', ',1)
            segs_txt=[('R',c[0]+','),('B',c[1])] if len(c)==2 else [('R',main)]
    # terminal punctuation on last seg
    if not big and not re.search(r'[.?!]$',segs_txt[-1][1]): segs_txt[-1]=(segs_txt[-1][0],segs_txt[-1][1]+'.')
    segs=[(c,t.upper().replace('ß','SS').replace('’',"'").split()) for c,t in segs_txt]
    nseg=[]
    for c,ws in segs:
        w2=[]
        for w in ws:
            if w in HY: a,b=HY[w].split('~'); w2+=[a+'~',b]
            else: w2.append(w)
        nseg.append((c,w2))
    return big,nseg
if __name__=='__main__':
    os.makedirs('ht_out',exist_ok=True)
    out={}
    for line in open('ht_titles.txt',encoding='utf-8'):
        t=line.strip()
        if not t: continue
        main,kind=t.split(' | ')
        if any(k in kind for k in ['Kunst','Statement']): continue
        hoodie='Hoodie' in kind
        big,segs=parse(main)
        slug=re.sub(r'[^a-z0-9]+','_',main.lower())[:40]+('_h' if hoodie else '_t')
        files={}
        import sq; sq._raw.clear()
        if all(os.path.exists(f'ht_out/{slug}_{nm}.png') for nm in (['hell','dunkel'] if hoodie else ['hell'])):
            out[t]={nm:f'{slug}_{nm}.png' for nm in (['hell','dunkel'] if hoodie else ['hell'])}; continue
        for nm,cols in ([('hell',LIGHT),('dunkel',DARK)] if hoodie else [('hell',LIGHT)]):
            im,ls,st=render(segs,cols,3600,3600,3420,3420,top=(90 if hoodie else None),big=big)
            im.save(f'ht_out/{slug}_{nm}.png'); files[nm]=f'{slug}_{nm}.png'
        out[t]=files; print(slug,ls,round(st,2),flush=True)
    json.dump(out,open('ht_map.json','w'),ensure_ascii=False)

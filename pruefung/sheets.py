import json
from PIL import Image,ImageDraw
P=json.load(open('P.json'));F=json.load(open('F.json'));B=json.load(open('/home/claude/halbernst-druckdateien/pruefung/befund_2027-01-01.json'))
A=sorted(set(F)|set(B));R=[i for i in sorted(P) if i not in A and P[i]['u']][2::5][:210]
print(len(A),len(R))
def sheet(ids,name,c=10,s=190):
    o=Image.new('RGB',(c*s,(len(ids)+c-1)//c*(s+13)),'white');d=ImageDraw.Draw(o)
    for n,i in enumerate(ids):
        im=Image.open(f'img/{i}.jpg').convert('RGBA');b=Image.new('RGBA',im.size,(255,)*4);b.alpha_composite(im);b=b.convert('RGB');w,h=b.size
        if P[i]['k'] in('T-Shirt','Kindershirt','Hoodie','Stofftasche','Tasse'):b=b.crop((int(.18*w),int(.18*h),int(.82*w),int(.82*h)))
        o.paste(b.resize((s-3,s-3)),(n%c*s,n//c*(s+13)));d.text((n%c*s+2,n//c*(s+13)+s-3),i[-7:]+' '+' '.join(F.get(i,[])),fill='red')
    o.save(name,quality=86)
for n in range(0,len(A),60): sheet(A[n:n+60],f'a{n//60}.jpg')
for n in range(0,len(R),70): sheet(R[n:n+70],f'r{n//70}.jpg')
dk=['16041018687828','16041257042260','16041690464596','16042292969812','16084662681940']
S=[i for i in sorted(P) if P[i]['k'] in('T-Shirt','Hoodie') and i not in B and i not in dk and i!='16034925773140'][7::34][:22]
json.dump(dk,open('dk.json','w'));print(' '.join('"gid://shopify/Product/%s",'%i for i in dk+S))

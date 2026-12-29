# Dunkle Kunst-Memes ohne weisse Karte: Gelato faerbt fast schwarzen Text auf dunkler Ware weiss.
import json,os,sys
from PIL import Image
import numpy as np
R='/home/claude/repo/'
def conv(src,dst,W,H,x0,x1,y0,y1):
    a=np.array(Image.open(src).convert('RGBA')).astype(float);al=a[...,3:]/255;rgb=a[...,:3]*al+255*(1-al)
    ys,xs=np.where(a[...,3]>200);t,b,l,r=ys.min(),ys.max(),xs.min(),xs.max();rgb=rgb[t:b+1,l:r+1]
    nw=(rgb.min(2)<246);rows=np.where(nw.mean(1)>.8)[0];p0,p1=rows.min(),rows.max();cols=np.where(nw[p0:p1+1].mean(0)>.8)[0];c0,c1=cols.min(),cols.max()
    ph=Image.fromarray(rgb[p0+3:p1-2,c0+3:c1-2].astype('uint8')).convert('RGBA')
    def txt(z,col):
        al=np.clip((250-z.mean(2))/(250-z.mean(2).min()),0,1);o=np.zeros(z.shape[:2]+(4,),'uint8');o[...,:3]=col;o[...,3]=(al*255).astype('uint8');i=Image.fromarray(o);return i
    top=txt(rgb[8:p0-4,c0:c1+1],(245,240,228));bb=top.split()[3].point(lambda v:255 if v>60 else 0).getbbox();gap=(p0-8)-bb[3];top=top.crop((0,bb[1],top.width,bb[3]))
    # Fusszeile
    foot=txt(rgb[p1+6:-8,c0:c1+1],(190,186,176));fb=foot.split()[3].point(lambda v:255 if v>60 else 0).getbbox();foot=foot.crop((0,fb[1],foot.width,fb[3]))
    w=c1-c0+1;g2=fb[1]+6;hh=top.height+gap+ph.height+g2+foot.height
    o=Image.new('RGBA',(w,hh),(0,0,0,0));o.alpha_composite(top,(0,0));o.alpha_composite(ph,((w-ph.width)//2,top.height+gap));o.alpha_composite(foot,(0,top.height+gap+ph.height+g2))
    s=min((x1-x0)/w,(y1-y0)/hh);o=o.resize((round(w*s),round(hh*s)),Image.LANCZOS)
    f=Image.new('RGBA',(W,H),(0,0,0,0));f.alpha_composite(o,(round((x0+x1-o.width)/2),y0));f.save(dst);return f
m=json.load(open(R+'csv/rest_map.json'));L=[]
for t,v in m.items():
    if 'dunkel' in v and 'Kunst-M' in t: L.append(conv(R+'rest/'+v['dunkel'],R+'rest/'+v['dunkel'].replace('_dunkel','_dunkel2'),3600,3600,360,3240,90,3480))
L.append(conv(R+'ts/16078754742612_dunkel.png',R+'ts/16078754742612_dunkel2.png',4500,5400,200,4300,40,4740))
s=Image.new('RGB',(6*380,2*460),(110,30,50))
for n,i in enumerate(L):
    print(i.getbbox());i.thumbnail((374,454));s.paste(i,(n%6*380,n//6*460),i)
s.save('g.png')

import json,re,sys
from PIL import Image
import sq
from sq import render,LIGHT,DARK
from gen_ht import parse
W,H,BW,HMAX,TOP=4500,5400,4300,5100,100
def make(main,cols):
    big,segs=parse(main); sq._raw.clear()
    return render(segs,cols,W,H,BW,HMAX,top=TOP,big=big)
def sim(im):
    bl=Image.open('hoodie_blank.jpg').convert('RGBA'); s=0.1265
    d=im.resize((round(W*s),round(H*s)),Image.LANCZOS); bl.alpha_composite(d,(774,456)); return bl.convert('RGB')
if __name__=='__main__':
    tiles=[]
    for m in sys.argv[1:]:
        im,ls,st=make(m,LIGHT); print(m,ls,st); tiles.append(sim(im).crop((300,120,1750,1820)))
    s=Image.new('RGB',(len(tiles)*730,860),'white')
    for i,t in enumerate(tiles): t.thumbnail((720,850)); s.paste(t,(i*730,0))
    s.save('hp_test.jpg')

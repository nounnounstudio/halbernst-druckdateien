from PIL import Image
import sys
def crop(src,dst):
    im=Image.open(src).convert('RGB'); s=1150; x0=1030-s//2; y0=815
    im.crop((x0,y0,x0+s,y0+s)).resize((1600,1600),Image.LANCZOS).save(dst,quality=90)
if __name__=='__main__': crop(sys.argv[1],sys.argv[2])

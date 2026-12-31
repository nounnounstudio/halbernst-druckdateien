s=open('/home/claude/repo/pruefung/klein.py').read();exec(s[:s.index('# Thermobecher')])
G=(255,205,1);h=270;L=[ink(c,G) for c in 'KALT.'];k=h/L[0].height;L=[x.resize((round(x.width*k),round(x.height*k)),Image.LANCZOS) for x in L]
im=Image.new('RGBA',(1500,531));g=95;tot=sum(x.width for x in L)+g*3+30;x=x0=(1500-tot)//2
for j,l in enumerate(L): im.alpha_composite(l,(x,80+h-l.height));x+=l.width+(g if j<3 else 30)
im.alpha_composite(bar(tot,34,G),(x0,410));a=im.getchannel('A').point(lambda v:255 if v>127 else 0);o=Image.new('RGBA',im.size,G+(255,));o.putalpha(a);o.save(O+'mue1c.png');print(o.getbbox())

import re
s=open('/home/claude/repo/pruefung/klein.py').read();exec(s[:s.index('# Thermobecher')])
for n,a in {'hal1':[("ICH WAR'S",WH,1480),('-',WH,1000,16),('NICHT.',GE,800)],'hal2':[('GUTER JUNGE.',WH,1540),('-',WH,1000,16),('MEISTENS.',GE,960)],'hal3':[('DER DACKEL',WH,1500),('-',WH,1000,16),('HAT ES GEHÖRT.',GE,1150)]}.items(): build(1890,2480,945,600,a,50,790,1.25).save(O+n+'c.png')

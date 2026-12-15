from tworead import *
def write(name,d):
 print(name,len(d))
 for i,j,q,b in sorted(d):print(i,j,int(q=='-'))
write('free',build(bits()[0]))
for name,j,src,p,txts in testsets():
 if name not in ['','YEA'] or j not in [0,3]:continue
 write('free'+name+str(j),build(src)+p)

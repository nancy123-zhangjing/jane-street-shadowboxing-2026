from phrase import *
from trace import audit
from collections import Counter
def crops4(p,k,flips=False):
 z=get(k)
 r,c,h,w=rooms[p]
 g=T[r:r+h,c:c+w]
 m=np.isin(g,list(SYMBOLS|PUNCT))
 N=np.char.isdigit(g)
 M=np.isin(g,list(PUNCT))
 done=set()
 for i,x in enumerate(views(z)):
  if not flips and i:break
  for j,l in product(range(len(z)-h+1),range(len(z)-w+1)):
   t=x[j:j+h,l:l+w];tag=(i,j,l)
   if (t&N).sum()!=N.sum() or (t&M).any(): continue
   if tuple(t[m]) in done:continue
   done.add(tuple(t[m]))
   a=np.zeros_like(R)
   a[r:r+h,c:c+w]=t
   yield k+'_'+''.join(map(str,tag)),a
def combine(flips=False):
 u=list(crops4(0,'G',flips));v=list(crops4(1,'B',flips));g=list(crops4(2,'P',flips));w=list(crops4(3,'O',flips))
 print(len(u),len(v),len(g),len(w))
 def merge(u,v,lo,hi,s):
  for (t,x),(q,y) in product(u,v):
   a=x+y;d=disp(T[lo:hi],a[lo:hi])
   if d.startswith(s):yield t+q,a
 A=list(merge(u,v,0,5,'GOOD-'));B=list(merge(g,w,6,11,'YE,'))
 print('top',len(A),'bottom',len(B))
 valid=Counter();good=Counter()
 for (t,m),(s,v) in product(A,B):
  a=m+v;u=disp(T[5:6],a[5:6])
  if u!='B':continue
  z=disp(T,a);w=disp(T.T,a.T,True,pol=1)[::-1];valid[z]+=1
  if 'THENEW' in w:good[z,w]+=1
 print('total',sum(valid.values()),valid.most_common(10))
 print(good.most_common(10))
if __name__=='__main__':
 combine(False);combine(True)

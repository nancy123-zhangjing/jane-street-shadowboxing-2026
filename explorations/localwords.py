from reveal import *
from collections import defaultdict
from itertools import product
from pairs import terms
def ords(h,w):
 for f in range(4):
  coord=np.empty((h,w),object)
  for p in product(range(h),range(w)):coord[p]=p
  for rev in [0,1]:
   a=np.rot90(coord,f)[:,::1-2*rev];p,q=a.shape
   yield (f,rev,0),list(a.ravel())
   yield (f,rev,1),[e for i,u in enumerate(a) for e in u[::1-2*(i%2)]]
   yield (f,rev,2),[a[i,t-i] for t in range(h+w-1) for i in range(p) if 0<=t-i<q]
   pts=[];i=j=0;di=0;dj=1
   for _ in range(p*q):
    pts.append(a[i,j])
    if not (0<=i+di<p and 0<=j+dj<q and a[i+di,j+dj] not in pts):
     di,dj=dj,-di
    i+=di;j+=dj
   yield (f,rev,3),pts
   yield (f,rev,4),pts[::-1]
def collect():
 ix=defaultdict(dict)
 for l in open('work/words.txt'):
  w,c=l.split()
  if w.isalpha() and w.isascii() and len(w)>1:
   ix[encode(w,'')][w.upper()]=float(c)
 d=defaultdict(list)
 for k,(r,c,h,w) in zip('GBPO',rooms):
  g=T[r:r+h,c:c+w];z=R[r:r+h,c:c+w]
  for key,L in ords(h,w):
   pos=[p for p in L if g[p] in SYMBOLS]
   for f in range(4):
    for split in range(3):
     pp=sorted(pos,key=lambda p:z[p]*(3-2*split)) if split else pos
     s=''.join('.' if g[p] in ('•—' if f>>z[p]&1 else '•|') else '-' for p in pp)
     for t in ix[s]:d[k].append((ix[s][t],t,key,f,split))
 return d
if __name__=='__main__':
 for k,L in collect().items():
  print(k)
  for f in [1,2,0,3]:
   print(f,' '.join(dict.fromkeys(w for s,w,key,t,b in sorted(L,reverse=True) if t==f))[:240])
  print([t for t in L if t[1] in terms or t[1] in ['THIS','GREAT','OLD','YOU','HELLO','OUT','AND','SEE','NEW','HERE','THAT','NOW','TO','PAST','WELCOME','AULD']][:8])

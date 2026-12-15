from reveal import *
import numpy as np,itertools
from collections import Counter
def lookup(start='GBPO',rot='0000',s=(0,0),dr=(0,0),mode=0):
 Y=np.ones_like(R)*2; m=np.zeros_like(R)
 for i,(k,d,(r,c,h,w)) in enumerate(zip(start,rot,rooms)):
  x=list(views(get(k)))[int(d)]
  t=list('BGPO').index(k)+1
  j=[1,t,5-t,t-1,4-t,[5,3,2,1][t-1],[6,2,1,5][t-1],[3,1,1,3][t-1]][mode]
  a=(0 if r else len(x)-h)+s[0]+dr[0]*j
  b=(0 if c else len(x)-w)+s[1]+dr[1]*j
  iy=np.arange(h)+a;ix=np.arange(w)+b
  jx=np.ix_((iy>=0)&(iy<len(x)),(ix>=0)&(ix<len(x)))
  Y[r:r+h,c:c+w][jx]=x[np.ix_(iy[jx[0].ravel()],ix[jx[1].ravel()])]
 Y[5,5]=0
 return Y
def bank():
 yy=[];tags=[];seen=set()
 U=np.where(np.isin(T,list(SYMBOLS|PUNCT)))
 for dr in itertools.product(range(-2,3),repeat=2):
  for mode in range(8):
   for s in itertools.product(range(-5,6),repeat=2):
    y=lookup(s=s,dr=dr,mode=mode)
    for border in [0,1]:
     k=np.where(y==2,border,y)
     key=k[U].tobytes()
     if key in seen:continue
     seen.add(key)
     yield (dr,mode,s,border),k
if __name__=='__main__':
 from stencilreads import search,build
 build()
 ans=search(bank())
 with open('work/motion.txt','w') as f:
  for a in ans:print(*a,file=f)

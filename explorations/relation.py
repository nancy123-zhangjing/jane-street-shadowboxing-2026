"""Can four aligned binary outputs determine the printed glyphs, even via an arbitrary lookup table?"""
import itertools
from collections import Counter
import numpy as np
from puzzle import grids,SYM_CELLS
def views(x):
 for i in range(4):
  yield np.rot90(x,i)
  yield np.rot90(x.T,i)
def masks(x):
 n=len(x)
 w=n-11
 for r in range(w+1):
  for c in range(w+1):
   yield 'crop',f'{r},{c}',x[r:r+11,c:c+11]
 t=np.lib.stride_tricks.sliding_window_view(x,(w+1,w+1))
 corners=t[:,:,[0,-1],:][:,:,:,[0,-1]]
 for b,u in (('box',t),('corner',corners)):
  t1=u.sum(axis=(-2,-1))
  for s in range(t1.min()+1,t1.max()+1):
   yield b,f'>={s}',t1>=s
  yield b,'xor',t1%2
 # uniform scaling mean thresholds + sampling
 p=np.arange(11)
 j=np.maximum(0,np.minimum((p[:,None]+1)*n,(np.arange(n)+1)*11)-np.maximum(p[:,None]*n,np.arange(n)*11))
 b=j@x@j.T
 for s in np.unique(b)[1:]:yield 'mean',str(s),b>=s
 for f in range(n):
  m=(p*n+f)//11
  yield 'sample',str(f),x[m[:,None],m]
 for r in range(w+1):
  for c in range(w+1):
   t=x[r:r+11,c:c+11]
   for k,axes in (('wrap',((np.arange(n)-r)%11,(np.arange(n)-c)%11)),('reflect',tuple(np.minimum((np.arange(n)-v)%20,(v-np.arange(n))%20) for v in (r,c)))):
    a=np.zeros((11,11),int)
    np.add.at(a,(axes[0][:,None],axes[1]),x)
    count=np.zeros_like(a);np.add.at(count,(axes[0][:,None],axes[1]),1)
    for m,s in [('or',a>0),('and',a==count),('xor',a%2)]:yield k,f'{r},{c},{m}',s
def build(cells=SYM_CELLS):
 index=tuple(np.array(list(cells)).T)
 entries={}
 for color,grid in grids.items():
  q={}
  for i,x in enumerate(views(np.array([list(r) for r in grid])=='#')):
   for group,how,y in masks(x.astype(int)):
    bits=sum(int(v)<<j for j,v in enumerate(y[index]))
    q.setdefault(group,{})[bits]=f'{color}{i}:{how}'
  entries[color]=q
 return entries
def solve(entries,name,syms=SYM_CELLS):
 n=len(syms);full=(1<<n)-1
 masks=[sum((u==v)<<j for j,u in enumerate(syms.values())) for v in set(syms.values())]
 masks3=[full^m for m in masks]
 sets=[{a:v for g,q in entries[k].items() if g in name.split('+') for a,v in q.items()} for k in 'BGPO']
 sets.sort(key=len)
 A,B,C,D=sets
 def split(u,x):
  return [a&b for a in u for b in [x,full^x] if a&b]
 def lower(u):
  tot=0
  for b in u:
   if b&(b-1)==0:continue
   t=sum(1 for m in masks if b&m)
   if t>2:tot+=t-2
  return tot
 counts=[0]*5
 for a,b in itertools.product(A,B):
  f=split([a,a^full],b)
  for c in C:
   u=split(f,c)
   if lower(u):continue
   counts[0]+=1
   for d in D:
    if all(any(not (m&g) for m in masks3) for g in split(u,d)):
     counts[1]+=1
     if counts[1]<=4:print('match',A[a],B[b],C[c],D[d])
 print(name, list(map(len,sets)), 'triples extending to arbitrary 4th mask:', counts[0], 'hits:',counts[1],flush=True)
if __name__=='__main__':
 entries=build()
 for name in ['crop','corner','sample','box','mean','wrap','reflect']:
  solve(entries,name)

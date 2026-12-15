"""Create exact stencil data and a small English model from public word frequencies."""
from puzzle import *
from relation import views
from morse import marks
from sparse import paths,wordlist,abc
import math, numpy as np, os
from collections import Counter

def frequencies():
 a=np.ones((26,26,26,26))*1e-12
 for w,s in wordlist(130000):
  # Count prefixes, suffixes and inside occurrences.
  z=[ord(c)-97 for c in w]
  for i in range(len(w)-3):
   a[tuple(z[i:i+4])]+=10**(s*0.83)
 # Fit boundary probability by maximum order with interpolation
 b=np.zeros((26,26,26));c=np.zeros((26,26));d=np.zeros(26)
 first=np.zeros(26);last=np.zeros(26);f2=np.zeros_like(c);l2=np.zeros_like(c)
 for w,s in wordlist(130000):
  z=[ord(m)-97 for m in w]
  weight=10**(s*0.83)
  for i,m in enumerate(z):
   d[m]+=weight
   if i>0:c[z[i-1],m]+=weight
   if i>1:b[z[i-2],z[i-1],m]+=weight
  first[z[0]]+=weight;last[z[-1]]+=weight
  if len(w)>=2:f2[tuple(z[:2])]+=weight;l2[tuple(z[-2:])]+=weight
 def unit(v):return v/v.sum()
 mix=.20
 first,last,f2,l2=map(unit,(first,last,f2,l2))
 d=unit(d)
 c=unit(unit(c)*(1-mix)+mix*last[:,None]*first)
 b=unit(unit(b)*(1-2*mix)+mix*(l2[:,:,None]*first+last[:,None,None]*f2))
 a=unit(unit(a)*.60+.17*l2[:,:,None,None]*f2+.11*last[:,None,None,None]*b+.11*b[:,:,:,None]*first)
 def norm(v):
  return v/v.sum(axis=-1,keepdims=True)
 h2=norm(c)+.04*d
 h3=norm(b)+.25*norm(h2)
 h4=norm(a)+.40*norm(h3)
 with open('work/model.bin','wb') as f:
  for x in [unit(first+.25*d),norm(h2),norm(h3),norm(h4)]:
   (np.log2(x)*64).round().astype(np.int16).tofile(f)
def gather(path,k,scheme):
 a=np.array([list(l) for l in grids[k]])=='#'
 m=len(a)-11
 for d,t in enumerate(views(a)):
  if scheme=='all':
   yield from ((f'{k}{d}{r}{c}',t[r:r+11,c:c+11]) for r in range(m+1) for c in range(m+1))
  else:
   for r in sorted({0,m//2,m-m//2,m}):
    for c in sorted({0,m//2,m-m//2,m}):
     yield f'{k}{d}{r}{c}',t[r:r+11,c:c+11]
   for j in [0,5,10]:
    u=(np.arange(11)*len(t)+j)//11
    yield f'{k}{d}r{j}',t[u[:,None],u]
def make(path,name,scheme):
 pt=[(r,c) for r,c in path if (r,c) in SYM_CELLS]
 with open('work/'+name+'.txt','w') as f:
  print(''.join(str(abc.index(SYM_CELLS[p])) for p in pt),file=f)
  print(*[sum(path.index(p)<path.index(x) for p in pt) for x in PUNCT_CELLS],file=f)
  for k in grids:
   z={}
   for target,y in gather(path,k,scheme):
    val=sum(int(y[p])<<i for i,p in enumerate(pt))
    if val not in z:z[val]=target
   print(len(z),file=f)
   for val,target in z.items():print(val,target,file=f)
 return z
if __name__=='__main__':
 frequencies()
 for name,path in paths():
  make(path,name,'all')
  make(path,'c'+name+'-c','center')

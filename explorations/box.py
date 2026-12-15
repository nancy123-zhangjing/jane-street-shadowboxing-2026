from source.extra import *
from puzzle import *
import numpy as np, itertools, collections
from relation import views
from collections import Counter,defaultdict
def V():
 v=defaultdict(set);inc=defaultdict(set);adj=defaultdict(set);m={}
 for (i,j),(c,n,u,r) in fold.items():
  c,n,u,r=map(np.array,(c,n,u,r))
  corners={}
  for a,b in itertools.product([0,1],repeat=2):
   p=tuple(int(x) for x in (c+(1-2*a)*u+(2*b-1)*r)//2)
   z=(i+a,j+b)
   v[p].add(z);inc[p].add((i,j));corners[a,b]=p
   assert m.setdefault(z,p)==p
  for (a,b),p in corners.items():
   adj[p].add(corners[1-a,b]);adj[p].add(corners[a,1-b])
 assert len(v)==114 and len(m)==206
 return v,inc,adj,m
v,inc,adj,planar=V()
def walls():
 return [[(i,0,j) for j in range(6)] for i in range(4)]+[[(4,i,j) for j in range(6)] for i in range(4)]+[[(4-i,4,j) for j in range(6)] for i in range(4)]+[[(0,4-i,j) for j in range(6)] for i in range(4)]
def showwalls(fn):
 a=np.array([[str(fn(p)) for p in b] for b in walls()]).T
 for r in a:print(''.join(x.rjust(3) for x in r))
def sections(rotate=True):
 res=[]
 for i in range(4):
  z=np.rot90(GRID_RAW,i)[:6,:5].copy()
  if i%2 and rotate:z=np.where(z=='—','|',np.where(z=='|','—',z))
  res.append(z)
 return res
def sep(arr):
 res=[]
 for j,t in enumerate(arr):
  for a,b in zip(t[:,-1],arr[(j+1)%4][:,0]):
   if a!='.' and b!='.':res.append((a,b))
 return res
def arrangements():
 for perm in itertools.permutations([1,2,3]):
  for fl in itertools.product([0,1],repeat=7):
   yield ((0,)+perm,fl)
def arrange(first,perm,fl):
 return [first[i][::1-2*a,::1-2*b] for i,a,b in zip(perm,(0,)+fl[:3],fl[3:])]
def checks():
 fs=sections()
 for pn in [(0,1,2,3),(0,3,2,1)]:
  for flip in [0,1]:
   print('winding',pn,flip,sep([fs[i][:,::-1] if flip else fs[i] for i in pn]))
 info=Counter()
 for perm,fl in arrangements():
  collisions=sep(arrange(fs,perm,fl))
  info[(len(collisions),sum(x!=y for x,y in collisions))]+=1
 print('seam collisions',info)
if __name__=='__main__':
 checks()
 print('old blue over folded orange')
 for a in list(views(np.array([list(r) for r in blue_grid])=='#'))[:2]:
  print('split colors',sum(len(set(a[x] for x in t))>1 for t in v.values()),'of',sum(len(t)>1 for t in v.values()))
  showwalls(lambda p:''.join('#' if a[x] else '.' for x in sorted(v[p])))
 print('clues sum:')
 showwalls(lambda p:sum(nums.get(x,0) for x in inc[p]) or '.')

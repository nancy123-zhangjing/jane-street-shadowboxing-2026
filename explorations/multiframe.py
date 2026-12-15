from reveal import *
from pairs import terms
from itertools import product,permutations
from collections import defaultdict
def frames(T=T,R=R):
 for k in range(4):
  a,b=np.rot90(T,k),np.rot90(R,k)
  for vis in [0,1]:
   for proj in [k%2,1-k%2]:
    yield (k,vis,proj),[''.join('.' if s in ('•|' if not proj else '•—') else '-' for s,n in zip(x,y) if n==vis and s in SYMBOLS) for x,y in zip(a,b)]
def transition(t,prev,nxt):
 return {a+g for a in prev for g in nxt if t.startswith(a+g)}
def readings():
 for key,v in frames():
  print(key,' '.join(q or '_' for q in v))
def permcode(parts,cut=3):
 v=[decode.get(z,'?' if z else '_') for z in parts]
 w=''.join(v).strip('_')
 for j in range(1,len(w)+1):
  y=(w+w)[j:j+len(w)]
  yield y
def mingles():
 A=list(frames());seen=set();best={}
 for a,u in A:
  for b,v in A:
   for j,d in product(range(11),[-1,1]):
    for ty in range(4):
     def mixt(x,y):
      if ty==0:return x+y
      if ty==1:return x if x else y
      if ty==2:return x if not y else ''
      if ty==3:return x if x and y else ''
     ans=[mixt(p,v[(k*d+j)%11]) for k,p in enumerate(u)]
     for w in permcode(ans):
      if w in seen or '?' in w:continue
      seen.add(w)
      if any(t in w for t in terms if len(t)>=4):best[w]=a,b,j,d,ty
 return best
if __name__=='__main__':
 from phrase import build,score
 build()
 res=mingles()
 for a in terms:
  if len(a)<4:continue
  t=sorted([w for w in res if a in w],key=lambda w: (score(w)[0]+.22*len(w.replace('_',''))),reverse=True)
  if t: print(a,len(t),t[:5],res[t[0]])

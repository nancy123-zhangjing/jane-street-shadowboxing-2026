from reveal import *
from sparse import wordlist
from itertools import product,permutations
from functools import lru_cache
import re
def build(N=140000):
 global words
 words=dict(wordlist(N))
@lru_cache(None)
def cost(t):
 if not t:return 0,''
 if '?' in t:return -100,t
 best=words.get(t,-10-len(t)),t
 for k in range(1,len(t)):
  if t[:k] in words:
   c,w=cost(t[k:])
   if c+words[t[:k]]-0.7>best[0]:best=(c+words[t[:k]]-0.7,t[:k]+' '+w)
 return best
def score(w):
 u=re.split('[-.,_]',w.lower());vals=[cost(x) for x in u if x]
 return sum(x for x,y in vals)/max(1,sum(len(x) for x in u)),','.join(y for x,y in vals)
def reduce(first,rs):
 for pol in [0,1]:
  for ax in [0,1]:
   q=T.T if ax else T; a=first.T if ax else first
   for rev in [0,1]:
    t=disp(q,a,ax,rev,False,pol)
    for x in [t,t[::-1]]:
     if x.count('?'):continue
     val,st=score(x)
     if val>-1.63 and len(x.replace('_',''))>=7:yield val,x,st,pol,ax,rev,rs
def mosaics():
 cand=[{} for _ in rooms]
 for key in grids:
  for d in range(8):
   t=place(key*4,dirs=str(d)*4)
   for i,(r,c,h,w) in enumerate(rooms):
    a=t[r:r+h,c:c+w];f=T[r:r+h,c:c+w]
    tag=tuple(a[np.isin(f,list(SYMBOLS|PUNCT))])
    cand[i].setdefault(key,{}).setdefault(tag,(a,key+str(d)))
 for seq in permutations('BGPO'):
  for it in product(*(cand[i][s].values() for i,s in enumerate(seq))):
   a=np.zeros_like(R)
   for (r,c,h,w),(g,k) in zip(rooms,it):a[r:r+h,c:c+w]=g
   yield a,''.join(k for g,k in it)
if __name__=='__main__':
 build();ans={}
 for i,(m,k) in enumerate(mosaics()):
  for x in reduce(m,k):
   ans.setdefault(x[1],x)
 print(i)
 for x in sorted(ans.values(),reverse=True)[:60]:print(*x)

from reveal import *
from sparse import *
from collections import defaultdict
from functools import lru_cache
ix=defaultdict(list)
for t,s in wordlist(225000):
 if len(t)<2 and t not in ("a","i"):continue
 ix[encode(t,'')].append((s,t))
@lru_cache(None)
def split(s):
 if not s:return [(0,'')]
 x=[]
 for j in range(1,len(s)+1):
  if s[:j] not in ix:continue
  for sc,w in ix[s[:j]][:3]:
   for n,p in split(s[j:])[:3]:
    x.append((sc+n-0.65,w+' '+p))
 return sorted(x,reverse=True)[:8]
def calc(Q=R,T=T):
 for i,(a,b) in enumerate([(T,Q),(T.T,Q.T)]):
  for t in [1,-1]:
   for u in [1,-1]:
    for y in [0,1]:
     s=''.join('.' if q in ('•|' if not y else '•—') else '-' for q,r in zip(a[::t,::u].ravel(),b[::t,::u].ravel()) if q in SYMBOLS and r)
     print(i,t,u,y,s,*[p for n,p in split(s)[:4]],sep=' | ')
if __name__=='__main__':
 calc()
 print('incl R')
 calc((R==1)|(np.indices(R.shape)[0]==10))

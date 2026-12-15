from reveal import *
from itertools import product,permutations
from collections import defaultdict
from pairs import terms
import re
def morse_chars(xs):
 return ''.join(decode.get(z,'?' if z else '_')for z in xs)
def pool(kind):
 # pinwheel assembled on each of its two faces
 A={}
 for p,(i,j,h,w) in enumerate(rooms):
  d=defaultdict(list)
  for k in range(4):
   a,b=np.rot90(T,k)[0:6,0:5],np.rot90(R,k)[0:6,0:5]
   c=np.isin(a,list('—■')).astype(int)
   v=np.isin(a,list('|■')).astype(int)
   x=[c,v,np.where(b,c,v),np.where(b,v,c)][kind%4]
   for q,flip in product([0,1],range(4)):
    m=np.isin(a,list(SYMBOLS))
    e=np.where((b==q)&m,x,-1)
    if h==5:e=e.T
    e=e[::1-2*(flip&1),::1-2*(flip>>1)]
    s=tuple(''.join('.-'[u]for u in l if u>=0)for l in e)
    d[k].append((s,(k,q,flip)))
  A[p]=d
 return A
def candidate(A,key):
 def pairs(x,y):
  ans={}
  for (s,t),(u,v) in product(A[x][key[x]],A[y][key[y]]):
   if x==0:
    m=[a+b for a,b in zip(s,u)]
    free=s[-1]
   else:
    m=[a+b for a,b in zip(s,u[1:])]
    free=u[0]
   if any(len(z)>4 for z in m):continue
   w=morse_chars(m)
   if '?'in w:continue
   ans.setdefault((w,free),(t,v))
  return ans
 for ((a,m),f),((b,n),g) in product(pairs(0,1).items(),pairs(2,3).items()):
  for o in ['','.']:
   t=morse_chars([m+o+n])
   if t=='?':continue
   yield a+t+b,(f,g,o)
def run():
 from phrase import build,score
 build()
 for kind in [0,1,2,3]:
  A=pool(kind)
  ans={}
  for key in permutations(range(4)):
   for a,v in candidate(A,key):
    ans.setdefault(a,v)
  print(kind,len(ans),flush=True)
  for t in terms+['CALENDAR','DECEMBER','OLDYEAR','GREET','TIMER','MORSE','STARTTHENEW']:
   if len(t)<5 and t not in ['YEAR','TWEN','RING','DEAR']:continue
   u=[s for s in ans if t in s.replace('_','')]
   if u:print(t,len(u),sorted(u,key=lambda s:score(s.replace('_','')),reverse=True)[:4],flush=True)
  print(sorted([(score(s.replace('_','')),s,v) for s,v in ans.items() if len(s.replace('_',''))>=8],reverse=True)[:4],flush=True)
if __name__=='__main__':run()

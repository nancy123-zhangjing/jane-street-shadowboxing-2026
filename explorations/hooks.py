from puzzle import SYM_CELLS,NUMBERS
from functools import lru_cache
from collections import Counter
from itertools import product
def solve(allowed):
 @lru_cache(None)
 def f(r,c,n):
  if not n:return (0,1,'')
  best=1000;cnt=0;bestp=None
  for i,j in product(range(2 if n>1 else 1),repeat=2):
   y,x=r+i*(n-1),c+j*(n-1)
   m,q,p=f(r+1-i,c+1-j,n-1)
   line=[(y,w) for w in range(c,c+n) if w!=x]+[(w,x) for w in range(r,r+n) if w!=y]+[(y,x)]
   types='h'*(n-1)+'v'*(n-1)+'c'
   m+=sum(sym in allowed and tt not in allowed[sym] for sym,tt in zip(map(SYM_CELLS.get,line),types))
   if m<best:best=m;cnt=q;bestp=str(i*2+j)+p
   elif m==best:cnt+=q
  return best,cnt,bestp
 return f(0,0,11)
if __name__=='__main__':
 for h,v in ['hv','vh','HV','VH']:
  for t in ['','■','•']:
   al={'—':h.lower()+('c' if h.isupper() else ''),'|':v.lower()+('c' if v.isupper() else '')}
   if t:al[t]='c'
   print(al,solve(al))
 print('only ■',solve({'■':'c'}))

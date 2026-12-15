from reveal import *
import re
from functools import lru_cache
from collections import defaultdict
from itertools import product,permutations
def makelex():
 D=defaultdict(list)
 for l in open('work/words.txt'):
  w,s=l.strip().split();w=w.upper()
  if not re.fullmatch('[A-Z]+',w):continue
  if len(w)==1 and w not in 'IA':continue
  D[encode(w,'')].append((float(s)-.6,w))
 for w in 'BYE YEAR OLD NEW TIME 2026 2027 YEARS CALENDAR HELLO TWENTY SIX SEVEN AND GOODBYE HAPPY GOOD DEAR MONTH RING WELCOME START END PAST LAST AGAIN UNTIL FAREWELL DAY NEXT DAYS FATHER OUT IN CHANGE BEGIN ANOTHER MEET SOLVERS PUZZLES SOLVER PUZZLE SHADOW BOX JANUARY MORSE HELLO GOODBYE NIGHT SEE LAST CHRISTMAS CLOCK OVER DECEMBER YEAR'.split():D[encode(w,'')].append((-1.7 if w not in ['PUZZLES','CALENDAR','SHADOW','MORSE','BEGIN','CHRISTMAS'] else -2,w))
 return {k:max(v)for k,v in D.items()}
def read(a,ori,d,e,col=None):
 s=T.copy();i,j=(0,1)if not ori else (1,0)
 f=sorted([p for p in SYM_CELLS if a[p]],key=lambda p:(p[i]*d,p[j]*e))
 return ''.join('.-'[s[p] in ('—■','|■')[ori if col is None else col]]for p in f)
def possible(masks,combine=True):
 for k in permutations(range(len(masks))) if combine else [range(len(masks))]:
  for w in product(*[masks[j]for j in k]):yield ''.join(w),k,w
def base(a,u,cols=False):
 return sorted({read(a,o,d,e,u) for d,e in product([1,-1],repeat=2)for o in ([u] if not cols else [0,1])})
def cands():
 i,j=np.indices(R.shape)
 c=R==1;w=R==0;tail=w&(i==10)
 for col in [False,True]:
  for id,ar in enumerate([[(tail|c,0)],[(c,1),(tail,0)],[(c,0),(w,1)],[(c,1),(tail,0),(c,0),(w,1)],[(c|tail,0),(w,1),(c,1)],[(c&(j>=7),1),(w,1),(c,0)],[(c&(j>=7),1),(w,1),(c&((j<5)|(j>7)),0)],[(c&(j>=7),1),(w,1),(c&(j<5),0),(c&(j>7),0)],[(c|tail,0),(w,1),(c&(j>=7),1)]]):
   yield col,id,[base(a,u,col)for a,u in ar]
def main():
 D=makelex()
 @lru_cache(100000)
 def fit(txt):
  if not txt:return 0,''
  best=-999,''
  for j in range(1,min(31,len(txt))+1):
   e=txt[:j]
   if e not in D:continue
   s,w=D[e];b,q=fit(txt[j:]);best=max(best,(s+b,w+' '+q))
  return best
 for col,k,sets in cands():
  if col and k==7:continue
  hits={}
  for s,order,parts in possible(sets):
   sc,z=fit(s)
   if z not in hits:hits[z]=(sc,order,parts)
  print(k,col,len(hits))
  for z in sorted(hits,key=hits.get,reverse=True)[:5]:print(round(hits[z][0],2),z, hits[z][1])
if __name__=='__main__':main()

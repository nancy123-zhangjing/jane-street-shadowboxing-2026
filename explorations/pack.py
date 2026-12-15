from groupperm import *
from functools import lru_cache
import string
def modes(x,free=True):
 for r in range(4):
  a=np.rot90(x,r)
  for b in [0,1]:
   if not free and b!=r%2:continue
   for j in [1,-1]:
    yield r,b,j,[''.join('.' if s in ('•—' if b else '•|') else '-' for s in y[::j] if s in SYMBOLS) for y in a]
def parts(x,s,free=True):
 d={}
 for r,b,j,Z in modes(x,free):
  while not Z[0]:Z=Z[1:]
  while not Z[-1]:Z=Z[:-1]
  for start in range(len(s)-len(Z)+1):
   options=[]
   for k,seq in enumerate(Z):
    opts=[sum(1<<q for q in t) for t in itertools.combinations(range(len(s[start+k])),len(seq)) if ''.join(s[start+k][q] for q in t)==seq]
    options.append(opts)
   for qs in product(*options):
    key=sum(item<<((i+start)*5) for i,item in enumerate(qs))
    d.setdefault(key,(r,b,j,start,' '.join(sub or '_' for sub in Z)))
 return d
def fits2(w,mask=R,free=True):
 s=[marks[q] if q in marks else '' for q in w.upper()]
 tar=sum(((1<<len(v))-1)<<(5*k) for k,v in enumerate(s))
 A,B,C,D=[parts(x,s,free) for x in pieces(mask)]
 mat={}
 for p,x in A.items():
  for q,y in B.items():
   if not (p&q):mat[p|q]=x,y
 results=[]
 for p,x in C.items():
  for q,y in D.items():
   if p&q:continue
   if tar^(p|q) in mat:
    results.append(mat[tar^(p|q)]+(x,y))
 return results
if __name__=='__main__':
 for w in ['calenda','RTATHENEW','ART THE NEW','LEAP YEA','DARK YEA','LOST YEA','LAST YEA','TWENTY SIX','FATHER TIME','2026','STRANGER','FRIENDS','TWENTYSIX','CALENDAR','OLD YEAR','YEAR','GOODBYE','OLD','HAPPY','NEXT YEAR','CHIPS','TOMORROW','PARTNER','WELCOME','MISTER','THE NEW','EVERYONE']:
  mask=R.copy()
  if len(encode(w,'',''))>18:mask[10,:]=1
  for f in [False,True]:
   X=fits2(w,mask,f)
   if X:print(w,len(X),f,X[0])

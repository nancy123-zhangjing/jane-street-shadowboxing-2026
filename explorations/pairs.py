from reveal import *
from itertools import product
from collections import defaultdict
import re
import functools
def split2(s,rev1,rev2):
 a=set()
 for mask in range(1<<len(s)):
  p,q=[''.join(v for i,v in enumerate(s) if (mask>>i)&1==b)[::(rev1,rev2)[b]] for b in [0,1]]
  x,y=decode.get(p,'?' if p else '_'),decode.get(q,'?' if q else '_')
  if not ('?' in x+y or x.isdigit() or y.isdigit()):a.add((x,y))
 return a
def groups(ty,f=1,g=1,Q=T):
 L=[]
 for i,line in enumerate(Q.T if ty%2 else Q):
  s=''.join('.' if x in ('•—' if ty in (1,2) else '•|') else '-' for x in line if x in SYMBOLS)
  L.append(split2(s,f,g))
 return L
terms=['SEEYOU','SEEU','SEETHE','UNTIL','TILL','WITH','TOTHE','HELLO','YOUI','YOUT','YOUN','AGAIN','GOODYEAR','YEARS','WORD','THENEW','THENE','THETE','THOLD','START','PART','DEPART','NEXT','NEWY','YEARN','YEAR','OLDY','THEOLD','OLDE','ENTY','TWENTY','SIX','TWOT','LAST','CALEN','DEAR','DECEM','PUZZL','TIME','SOLV','ANOTHER','ATHER','TOTHER','FRIEND','WORLD','CHIPS','GOOD','BYE','SHAD','BOX','BACK','HAPPY','MERRY','AROUND','OTHER','EARTH','ROUN','OLDA','INTHE','AND','WELCO','WELCOME','RING','FATHER','UNTI','BEGIN','LATER','THEN','OFTHE','FROM','TOT','WISH','PAST','END','SEASON','SOON']
def places(word,L,start=0):
 for s in [word,word[::-1]]:
  for i in range(start,len(L)-len(s)+1):
   if all(any(a==q for a,b in k) for q,k in zip(s,L[i:])):
    yield i,s,[set(b for a,b in k if a==q) for q,k in zip(s,L[i:])]
if __name__=='__main__':
 for ty in range(4):
  for f,g in product([1,-1],repeat=2):
   L=groups(ty,f,g)
   print(ty,f,g,math.prod(map(len,L)) if False else np.prod([len(k) for k in L]))
   print(' '.join(t+str(j)+('+' if s==t else '-') for t in terms if len(t)>=4 for j,s,A in places(t,L)))

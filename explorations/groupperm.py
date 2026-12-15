from reveal import *
from itertools import product,permutations
from collections import defaultdict
def groups2(crop,rotation=False):
 vv={}
 for d in range(4):
  q=np.rot90(crop,d)
  for fl,rev in product([0,1],repeat=2):
   s=[''.join('.' if k in ('•—' if fl else '•|') else '-' for k in l[::1-2*rev] if k in SYMBOLS) for l in q]
   t=''.join(decode.get(x,'?') for x in s if x)
   u=''.join(s)
   if rotation and fl!=d%2:continue
   vv.setdefault(t,(d,fl,rev))
   if u in decode:vv.setdefault(decode[u],(d,fl,rev,'all'))
 return vv
def pieces(mask=R):
 for r,c,h,w in rooms:
  yield np.where(mask,T,'.')[r:r+h,c:c+w]
def subsets(mask=R,rotation=False):
 A=[groups2(x,rotation) for x in pieces(mask)]
 for perm in permutations(range(4)):
  for p in product(*(A[i] for i in perm)):
   yield ''.join(p),''.join('GBPO'[k] for k in perm),p
def analyze(mask=R):
 import phrase
 phrase.build()
 for key in ['','R']:
  best={};hits={};thems=set()
  for x,k,p in subsets(mask):
   y=x+key
   if y in best:continue
   if any(w in y for w in ['YEAR','THENEW','GOO','LAST','TIME','OLD','HAPPY','WINT','CALEN','SOLV','SHAD','CHIP','TWEN','LIGH','FATHER','CRUE','WORLD','JANES','SIX']):thems.add(y)
   if y.lower() in phrase.words:hits[y]=k,p
   if '?' in x or len(x)<4:continue
   best[y]=k,p
  bestscores=sorted([(phrase.score(y),y) for y in best],reverse=True)
  print(len(best),hits,len(thems),bestscores[:5])
  print([q for q in bestscores if q[1] in thems][:6])
if __name__=='__main__':
 for g in pieces():print(groups2(g))
 analyze()

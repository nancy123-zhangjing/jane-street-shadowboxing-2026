from originals import *
from pairs import terms
from itertools import product,permutations
def fix():
 old['P'][6,18]=0
 # actual error in P? replaced below
def bank2():
 for keys in ['GBPO','BGPO']:
  for d in product(range(8),repeat=4):
   g=place(keys,arr=old,dirs=d)
   yield (keys,d),g
def counts():
 A=place(arr=old)
 for k in 'BGPO':
  h=old[k];print(k,*h.sum(1))
 for a,b in [(T,R),(T.T,R.T)]:
  c=A if a is T else A.T
  for i in range(4):print(i,Counter(a[(b*2+c)==i]))
def search():
 seen={};ans={}
 X=np.isin(T,list(SYMBOLS))
 for k,a in bank2():
  key=tuple(a[X])
  if key in seen:continue
  seen[key]=k
  for idx,q in enumerate([a,a^R]):
   for x,y,v in [(T,q,0),(T.T,q.T,1)]:
    for flip,rev in product(range(2),repeat=2):
     s=disp(x,y,v,rev,punc=False,pol=flip)
     if '?' in s or any(x.isdigit() for x in s):continue
     for t in [s,s[::-1]]:ans.setdefault(t,(k,idx,v,rev,flip))
 for t in terms:
  if len(t)<4:continue
  hits=[u for u in ans if t in u.replace('_','')]
  if hits:print(t,len(hits),hits[:4])
 print(len(ans))
if __name__=='__main__':counts();search()

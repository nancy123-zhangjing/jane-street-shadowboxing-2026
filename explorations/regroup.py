from phrase import *
from box import sections
from itertools import product,permutations
from collections import Counter
from masksentence import pattern
def crews(extra=0):
 data=[]
 for i,k in enumerate('GBOP'):
  m=[]
  mask=(R==1) | ((np.arange(11)[:,None]>8) if extra else False)
  x=np.rot90(np.where(mask,T,'.'),i)[:6,:5]
  for r,c in product([0,1],repeat=2):
   q=x[::1-2*r,::1-2*c]
   for f in [0,1]:
    z=np.where(q=='—','|',np.where(q=='|','—',q)) if f else q
    def grouped(a):
     return [''.join('.' if y in '•|' else '-' for y in l if y in SYMBOLS) for l in a]
    m.append((r,c,f,grouped(z),grouped(z.T)))
  data.append(m)
 return data
def emit(allflip=False,extra=False):
 def combo(X,Y):
  return [a+b for a,b in zip(X,Y)]
 sets=crews(extra)
 for perm in permutations(range(4)):
  for rot in [0,1,2,3] if not allflip else [-1]:
   groups=[[(r,c,f,x,y) for r,c,f,x,y in sets[i] if rot==-1 or f==[p%2,i%2,i%2^(p%2),0][rot]] for p,i in enumerate(perm)]
   def buildlo(L,reverse=False):
    res={}
    for a,b in product(*L):
     q=combo(a[3][:5],b[4][::-1])
     if reverse:q=[s[::-1] for s in q]
     if any(len(s)>5 for s in q):continue
     word=''.join(decode.get(s,'_' if not s else '?') for s in q)
     if '?' in word:continue
     res.setdefault((word,a[3][5]),(a[:3],b[:3]))
    return res
   u=buildlo(groups[:2]);w=buildlo(groups[2:],True)
   for ((t,x),a),((v,y),b) in product(u.items(),w.items()):
    m=decode.get(x+y[::-1],'_' if not (x+y) else '?')
    if m=='?':continue
    yield t+m+v[::-1].translate(str.maketrans('ABCD','ABCD')),perm,a+b
def analyze(extra):
 build();d={};targets=[]
 for t,perm,f in emit(True,extra):
  if t in d:continue
  v=t.replace('_','');d[t]=(perm,f)
  if any(x in v for x in ['THENEW','YEAR','BOXING','TWENTY','CALEN','SOLVER','JANE','TIMES','PUZZ','SHADOW','MISTER','SIX','WORLD','HAPPY','DECEM','GOOD','BYE','OLD','BEHIND','SANTA','CLOCK']):targets.append(t)
 vals=sorted(((score(t),t) for t in d if len(t.strip('_'))>=6 and not any(a.isdigit() for a in t)),reverse=True)
 print('total',len(d),'notable',len(targets),targets[:15]);print(*vals[:5],sep='\n')
if __name__=='__main__':
 analyze(False);analyze(True)

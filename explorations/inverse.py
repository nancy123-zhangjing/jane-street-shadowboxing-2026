from reveal import *
from itertools import product
from collections import Counter,defaultdict
from phrase import build,score
def solutions(codes):
 z=0
 choices=[]
 for i,(w,r) in enumerate(zip(codes,T)):
  positions=[j for j,x in enumerate(r) if x in SYMBOLS]
  def check(b):
   comp=''.join('.' if r[k] in '•|' else '-' for j,k in enumerate(positions) if b>>j&1)
   return w=='?' or comp==marks.get(w,'')
  choices.append([sum(1<<k for j,k in enumerate(positions) if b>>j&1) for b in range(2**len(positions)) if check(b)])
 yield from product(*choices)
def parse(x,rev=False,flip=0,extra=False):
 r=[]
 for j,y in enumerate(T.T):
  syms=[(t,(x[i]>>j)&1) for i,t in enumerate(y) if t in SYMBOLS]
  if rev:syms.reverse()
  choices=set()
  for k in range(2**len(syms) if extra else 1):
   w=''.join('.' if t in ('•—' if not flip else '•|') else '-' for i,(t,e) in enumerate(syms) if not e or k>>i&1)
   if not w:choices.add('_')
   elif w in decode:choices.add(decode[w])
  r.append(''.join(sorted(choices)))
 return r
if __name__=='__main__':
 build()
 for fmt in ['GOOD_BYE__R','GOOD_BYE___','GOOD_BYE_MR','GOOD_BYE__A','GOOD_BYE__E','GOOD_BYE__I','GOOD_BYE__N','GOOD_BYE__T','GOOD_BYE__U']:
  vals={}
  for x in solutions(fmt):
   d=sum((R[i,j]==(x[i]>>j&1)) for i,j in SYM_CELLS)
   for rev,fl in product(range(2),repeat=2):
    opts=parse(x,rev,fl,False)
    if not all(opts):continue
    m=''.join(opts)
    for w in (m,m[::-1]):
     if w not in vals or d<vals[w][0]:vals[w]=(int(d),rev,fl)
  sc=sorted([(score(w)[0],w,u) for w,u in vals.items() if not any(a.isdigit() for a in w)],reverse=True)
  print(fmt,len(vals),sc[:4])

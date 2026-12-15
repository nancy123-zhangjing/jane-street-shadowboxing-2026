from phrase import *
from itertools import product
from collections import defaultdict
def dataset(extra=False,proj=1,rev=0):
 a=[[] for _ in range(4+int(extra))]
 for k,(r,c,h,w) in enumerate(rooms):
  for p,q in SYM_CELLS.items():
   i,j=p
   if not(r<=i<r+h and c<=j<c+w):continue
   if R[p]:g=k
   elif extra and i==10:g=4
   else:continue
   dot=q in ('•—' if proj&1 else '•|')
   a[g].append((j if proj<2 else i,i if proj<2 else j,'.' if dot else '-'))
 return a
def combine(data,dz,rev):
 D=defaultdict(list)
 for g,t in enumerate(data):
  for v,u,b in t:D[v+dz[g]].append((u,g,b))
 raw=[''.join(q[2] for q in sorted(D[j],reverse=rev)) for j in sorted(D)]
 return ''.join(decode.get(x,'?') for x in raw)
def main():
 build();ans=[];seen=set()
 for extra,proj in product([0,1],range(4)):
  data=dataset(extra,proj)
  for ofs in product(range(-6,7),repeat=3):
   for dz in [(0,)+ofs+(0,) if extra else (0,)+ofs]:
    for rev in [0,1]:
     t=combine(data,dz,rev)
     if '?' in t or any(q.isdigit() for q in t):continue
     for x in [t,t[::-1]]:
      if x in seen:continue
      seen.add(x)
      if any(q in x for q in ['YEAR','THENEW','TWENTY','HAPPY','DAYS','TIMER','SHADOW','SIX','DECEM','CALEN','MERRY','WORLD','BOXING','JANES','HELLO','FATHER']):print('theme',x,proj,dz,rev)
      sc=score(x);ans.append((sc,x,proj,dz,rev))
 print(len(seen),*sorted(ans,reverse=True)[:10],sep='\n')
if __name__=='__main__':main()

from freeassign import *
from itertools import product
from phrase import score,build
def atlas(mode=0):
 d={}
 for p,s in SYM_CELLS.items():
  i,j=p
  if mode==0 and not R[p]:continue
  if mode==1 and not R[p] and i!=10:continue
  if mode==2 and R[p]:continue
  if mode==3 and not R[p] and i!=10:continue
  if mode==3 and R[p] and j<=6:continue
  d.setdefault(s,[]).append((i,j,int(s in '—■'),int(s in '|■')))
 return d
def cases(mode):
 groups=atlas(mode)
 keys=list(groups.keys())
 def act(key,t):
  l=[]
  for a,b,h,v in groups[key]:
   if t&1:a,b,h,v=b,a,v,h
   if t&2:a=10-a
   if t&4:b=10-b
   l.append((a,b,h,v))
  return l
 A={k:[act(k,t)for t in range(8)]for k in keys}
 results={}
 for shifts in product(range(8),repeat=len(keys)):
  f=[s for i,k in enumerate(keys)for s in A[k][shifts[i]]]
  if len(set((i,j)for i,j,h,v in f))!=len(f):continue
  if max(Counter(v[0]for v in f).values())>4:continue
  for fixed in [0,1]:
   z=['']*11
   for i,j,h,v in sorted(f):z[i]+='.-'[h if not fixed else v]
   t=''.join(decode.get(s,'?' if s else '_')for s in z)
   if '?' not in t:results.setdefault(t,(shifts,fixed))
 return results
if __name__=='__main__':
 build()
 for m in [0,1,2]:
  ans=cases(m)
  print(m,len(ans))
  for t in terms+['CALENDAR','DECEMBER','OLDYEAR','GREET','TIME','TIMER','MORSE']:
   if len(t)<4:continue
   g=[w for w in ans if t in w.replace('_','')]
   if g:print(t,len(g),sorted(g,key=lambda t:score(t.replace('_','')),reverse=True)[:3])
  print(sorted([(score(s.replace('_','')),s,v) for s,v in ans.items() if len(s.replace('_',''))>=7],reverse=True)[:5])

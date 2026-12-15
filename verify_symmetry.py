"""Independent uniqueness checks for the 2018 and 2021 rule sets."""
from ortools.sat.python import cp_model as cp
from puzzle import *
from source.extra import *
from itertools import product
from collections import Counter
from math import prod
D=[(-1,0),(0,1),(1,0),(0,-1)]
def build(n):
 m=cp.CpModel()
 z={(i,j):m.new_bool_var(f'x{i},{j}') for i,j in product(range(n),repeat=2)}
 return m,z
def solver():
 s=cp.CpSolver();s.parameters.num_workers=1
 return s
def conn(m,z):
 # Allow all but disconnected grids. Iteratively forbid a complete component isolated from any selected cell on its outside.
 s=solver();num=0
 while True:
  status=s.solve(m)
  if status==cp.INFEASIBLE:return
  assert status in [cp.FEASIBLE,cp.OPTIMAL]
  num+=1
  sel={p for p in z if s.value(z[p])}
  groups=[];rem=sel.copy()
  while rem:
   root=rem.pop();q=[root];surr=set()
   for i,j in q:
    for a,b in D:
     r=i+a,j+b
     if r in rem:q.append(r);rem.remove(r)
     elif r in z and r not in sel:surr.add(r)
   groups.append((q,surr))
  if len(groups)==1:
   yield sel,num
   m.add_bool_or([v.Not() if p in sel else v for p,v in z.items()])
  else:
   for q,edge in groups:
    other=min(sel-set(q))
    m.add_bool_or([z[other].Not(),z[q[0]].Not()]+[z[p] for p in edge])
def check_b():
 n=len(blue);sol=0;tested=0
 for r,c in product(range(2*n-1),repeat=2):
  if (r+c)%2:continue
  def turn(x):return ((r+c)//2-x[1],x[0]+(c-r)//2)
  def valid(x):
   for _ in range(4):
    x=turn(x)
    if min(x)<0 or max(x)>=n:return False
   return True
  cells={p for p in product(range(n),repeat=2) if valid(p)}
  reg=Counter(blue[i][j] for i,j in cells)
  if len(reg)!=24:continue
  m,z=build(n)
  for p,v in z.items():
   m.add(v==z[turn(p)] if p in cells else v==0)
  k=m.new_int_var(1,min(reg.values()),'amount')
  for a in range(24):
   m.add(sum(z[i,j] for i,j in cells if blue[i][j]==a)==k)
  tested+=1
  for x,tries in conn(m,z):
   sol+=1
   ref={p for p in z if blue_grid[p[0]][p[1]]=='#'}
   print('B',r,c,len(x)//24,tries,'matches',x==ref,flush=True)
   if x!=ref:print(sorted(x))
 print('B centers',tested,'total connected',sol)
def gsym(n):
 for r,c in product(range(2*n-1),repeat=2):
  if all(0<=r-i<n and 0<=c-j<n for i,j in green):yield '180',r,c,lambda i,j:(r-i,c-j)
 for k in range(2*n-1):
  for name,op in [('row',lambda i,j:(k-i,j)),('col',lambda i,j:(i,k-j)),('diag',lambda i,j:(j+k-n+1,i-k+n-1)),('anti',lambda i,j:(k-j,k-i))]:
   if all(min(op(*p))>=0 and max(op(*p))<n for p in green):yield name,k,0,op
def check_g():
 n=13;sol=0;tested=0
 for name,u,v,act in gsym(n):
  m,z=build(n)
  for p,t in z.items():
   q=act(*p);m.add(t==z.get(q,0))
  for (i,j),a in green.items():
   m.add(z[i,j]==1)
   arms=[]
   for di,dj in D:
    x,y=i+di,j+dj;r=[]
    while (x,y) in z:r.append(z[x,y]);x+=di;y+=dj
    h=m.new_int_var(0,len(r),'arm')
    for t,cell in enumerate(r):
     hit=m.new_bool_var('hit');m.add(h>t).only_enforce_if(hit);m.add(h<=t).only_enforce_if(~hit)
     m.add_implication(hit,cell)
     end=m.new_bool_var('end');m.add(h==t).only_enforce_if(end);m.add(h!=t).only_enforce_if(~end)
     m.add_implication(end,~cell)
    arms.append((h,len(r)))
   m.add_allowed_assignments([h for h,d in arms],[x for x in product(*(range(d+1) for h,d in arms)) if prod(max(1,k) for k in x)==a])
  tested+=1
  for x,tries in conn(m,z):
   sol+=1
   ref={p for p in z if green_grid[p[0]][p[1]]=='#'}
   if sol<=5:print('G',name,u,v,tries,len(x),'matches',x==ref,'diff',sorted(x^ref),flush=True)
   if sol>20:break
 print('G symmetries',tested,'total',sol,flush=True)
if __name__=='__main__':check_g();check_b()

"""Test sightlines and shade projections on the two cylindrical strip geometries."""
from strips import bands
from puzzle import SYMBOLS
import itertools
from pysat.solvers import Solver
from pysat.formula import IDPool
from collections import Counter
def ray_slots(v,wrap,topo):
 h,w=v.shape
 def cells(r,c,dr,dc):
  path=[]
  while True:
   r+=dr;c+=dc
   if not 0<=c<w:
    if wrap:c%=w
    else:break
   if not 0<=r<h:
    if topo=='reflect':
     r-=dr;dr=-dr;c=(c+w//2)%w
    elif topo=='torus':r%=h
    else:break
   t=r*w+c+1
   if t in path:break
   path.append(t)
  return path
 for (r,c),sym in __import__('numpy').ndenumerate(v):
  if sym not in SYMBOLS and not sym.isdigit():continue
  i=r*w+c+1
  rays=[cells(r,c,dr,dc) for dr,dc in [(0,-1),(0,1),(-1,0),(1,0)]]
  rays=[r[:r.index(i)] if i in r else r for r in rays]
  yield i,sym,rays
def armsets(R):
 a,b=R
 for i in range(len(a)+1):
  for j in range(len(b)+1):
   pts=set(a[:i])|set(b[:j])
   ends=set(a[i:i+1])|set(b[j:j+1])
   if not ends&pts:
    yield (i,j,len(pts)),pts,ends
def build(v,wrap,topo,num,sy):
 pool=IDPool(start_from=121)
 clauses=[]
 def sel(arm,col):
  (a,b,k),pts,ends=arm
  t=pool.id()
  for i in pts:clauses.append([-t,i*col])
  for i in ends:clauses.append([-t,-i*col])
  return t,(a,b,k)
 for i,sym,rays in ray_slots(v,wrap,topo):
  orient=1
  if sym.isdigit():
   fn,col,selfcol,offset=num
   if selfcol:clauses.append([i*selfcol])
  else:
   if sy=='none':continue
   fn,col=sy,1
   if sym=='•' and sy not in ('hv','same','zero','cross'):
    clauses.append([-i]);continue
   if sy not in ('hv','same','cross'):
    clauses.append([-i] if sym=='•' else [i])
  opts=[list(sel(u,col) for u in armsets(row)) for row in (rays[:2],rays[2:])]
  for row in opts:clauses.append([t for t,_ in row])
  for th,(l,r,h) in opts[0]:
   cand=[]
   for tv,(a,b,z) in opts[1]:
    if sym.isdigit():
     val={'sum':h+z,'max':max(h,z),'prod':(h+1)*(z+1),'green':max(1,l)*max(1,r)*max(1,a)*max(1,b),'0prod':h*z,'mmax':max(l,r)+max(a,b),'lmax':max(l,r,a,b),'area':(max(l,r)+1)*(max(a,b)+1)}[fn]
     if val+offset==int(sym):cand.append(tv)
    else:
     if fn=='maxLR':h,z=max(l,r),max(a,b)
     if fn in ['hv','cross']:
      if fn=='cross':g='•—|■'[int(l*r>0)+2*int(a*b>0)]
      else:g='•—|■'[int(h>0)+2*int(z>0)]
     else:
      g='—' if h>z else '|' if z>h else '■' if h else '•'
     if g==sym:cand.append(tv)
   clauses.append([-th]+cand)
 return clauses
def test():
 for transpose in [0,1]:
  for topo in ['open','torus','reflect']:
   for wrap in [1,0]:
    modes=['arm','maxLR','hv','zero','cross','same']
    results=Counter()
    for orient,sign in itertools.product([0,1],[1,-1]):
     name,v=next((name,v) for name,v in bands() if name[:4]==(transpose,orient,0,sign))
     candidates=[(f,col,selfcol,off) for f,col,selfcol,off in itertools.product(['sum','max','prod','green','0prod','mmax','lmax','area'],[1,-1],[1,-1,0],[0,1]) if off==0 or f in ['sum','max','lmax','mmax']]
     initial=build(v,wrap,topo,('sum',1,1,1),'none')
     for sy in modes:
      # Build the signature constraints independently of the chosen numbers.
      import numpy as np
      b=v.copy()
      b[np.char.isdigit(b)]='.'
      base=build(b,wrap,topo,None,sy)
      with Solver(name='g4',bootstrap_with=base) as s:
       if not s.solve():continue
      results[sy]+=1
      highest=max(abs(t) for q in base for t in q)
      c=v.copy()
      for m in SYMBOLS:c[c==m]='.'
      for i,num in enumerate(candidates):
       nums=build(c,wrap,topo,num,'none')
       nums=[[((abs(q)+highest)*(1 if q>0 else -1) if abs(q)>120 else q) for q in clause] for clause in nums]
       with Solver(name='g4',bootstrap_with=base+nums) as s:
        if s.solve():print('fit',name,topo,wrap,sy,num,flush=True)
    print(transpose,topo,wrap,results,flush=True)
if __name__=='__main__':test()

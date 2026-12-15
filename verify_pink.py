"""Allow any binary grid. No 3-of-4 black in a 2 x 2 is equivalent to the rectangle rule. Use lazy cuts on actual violated components."""
from verify_symmetry import *
def components(z,s):
 rest=set(z)
 while rest:
  p=rest.pop();q=[p];v=s.value(z[p]);edge=set()
  for i,j in q:
   for a,b in D:
    n=i+a,j+b
    if n in z and s.value(z[n])!=v:edge.add(n)
    if n in rest and s.value(z[n])==v:q.append(n);rest.remove(n)
  yield set(q),edge,v
def test():
 m,z=build(12)
 for i,j in product(range(11),repeat=2):
  m.add(sum(z[i+a,j+b] for a,b in product([0,1],repeat=2))!=3)
 # A common size for both colors, with a small bound for white components
 area={p:m.new_int_var(1,144,'') for p in z}
 for p,(i,j) in enumerate(z):
  c=i,j
  if c in pink:m.add(area[c]==pink[c])
  m.add(area[c]>=3).only_enforce_if(~z[c])
  for di,dj in [(1,0),(0,1)]:
   u=i+di,j+dj
   if u in z:
    m.add(area[c]==area[u]).only_enforce_if([z[c],z[u]])
    m.add(area[c]==area[u]).only_enforce_if([~z[c],~z[u]])
 for (i,j),v in pink.items():
  bb=[]
  for h in range(1,13):
   if v%h:continue
   w=v//h
   for p,q in product(range(max(0,i+1-h),min(12-h,i)+1),range(max(0,j+1-w),min(12-w,j)+1)):
    group=set(product(range(p,p+h),range(q,q+w)))
    if any(pink.get(x,v)!=v for x in group):continue
    lit=m.new_bool_var('rect')
    for x in group:m.add_implication(lit,z[x])
    for x,y in group:
     for a,b in D:
      n=x+a,y+b
      if n in z and n not in group:m.add_implication(lit,~z[n])
    bb.append(lit)
  m.add(sum(bb)==z[i,j])
 # For whites, use a distance bound: every member can reach a clue in at most size-1 steps.
 for (i,j),v in pink.items():
  if v<3: continue
  prev={(i,j):~z[i,j]}
  for step in range(1,v):
   nex={}
   for p in z:
    if abs(p[0]-i)+abs(p[1]-j)>step or pink.get(p,v)!=v:continue
    nb=[prev[(p[0]+a,p[1]+b)] for a,b in D if (p[0]+a,p[1]+b) in prev]
    if p in prev:nb.append(prev[p])
    if not nb:continue
    lit=m.new_bool_var('')
    m.add_bool_or(nb+[~lit]);m.add_implication(lit,~z[p])
    for l in nb:m.add_bool_or([~l,z[p],lit])
    nex[p]=lit
   prev=nex
  m.add(sum(prev.values())+v*z[i,j]==v)
 s=solver();num=hits=0
 while True:
  status=s.solve(m)
  if status==cp.INFEASIBLE:break
  assert status in (cp.OPTIMAL,cp.FEASIBLE)
  num+=1
  valid=True
  for grp,edge,v in components(z,s):
   a,b=zip(*grp)
   rect=len(grp)==(max(a)-min(a)+1)*(max(b)-min(b)+1)
   if v==rect and all(pink.get(p,len(grp))==len(grp) for p in grp):continue
   valid=False
   m.add_bool_or([(z[p] if not v else ~z[p]) for p in grp]+[(z[p] if v else ~z[p]) for p in edge])
  if valid:
   hits+=1
   print('P match',all(s.value(t)==(pink_grid[i][j]=='#') for (i,j),t in z.items()),flush=True)
   m.add_bool_or([~v if s.value(v) else v for v in z.values()])
 print('P valid',hits,'tried',num,flush=True)
if __name__=='__main__':test()

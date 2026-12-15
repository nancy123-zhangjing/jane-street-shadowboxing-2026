"""Independent exhaustive folded-net test. Cuboid coordinates and solid dimensions are doubled."""
from verify_symmetry import *
from verify_pink import components
def constraints():
 m,z=build(16)
 for (i,j),a in nums.items():
  m.add(z[i,j]==1)
  m.add(sum(z.get((r,c),0) for r,c in product(range(i-1,i+2),range(j-1,j+2)))==a)
 for (i,j),directions in arrows.items():
  m.add(z[i,j]==0)
  options=[]
  for step in range(1,16):
   if not all((i+step*u,j+step*v) in z for s,(u,v) in zip('URDL',D) if s in directions):continue
   lit=m.new_bool_var('');options.append(lit)
   for s,(u,v) in zip('URDL',D):
    for t in range(1,step+1):
     p=i+t*u,j+t*v
     if p in z:m.add(z[p]==int(s in directions and t==step)).only_enforce_if(lit)
  m.add_exactly_one(options)
 for (i,j),t in z.items():
  nb=[z[i+u,j+v] for u,v in D if (i+u,j+v) in z]
  m.add_bool_or(nb+[~t])
  if len(nb)==4:m.add_bool_or([~x for x in nb]+[t])
  if i and j:
   m.add_forbidden_assignments([t,z[i-1,j],z[i,j-1],z[i-1,j-1]],[[1,0,0,1],[0,1,1,0]])
 return m,z
def forced(m,z):
 s=solver()
 cnt=sum(z.values())
 m.minimize(cnt)
 assert s.solve(m)==cp.OPTIMAL
 a=s.value(cnt)
 m.maximize(cnt);assert s.solve(m)==cp.OPTIMAL
 b=s.value(cnt)
 always={p:s.value(v) for p,v in z.items()}
 while True:
  obj=sum(z[p] if v else 1-z[p] for p,v in always.items());m.minimize(obj)
  assert s.solve(m)==cp.OPTIMAL
  if s.value(obj)==len(always):break
  always={p:v for p,v in always.items() if s.value(z[p])==v}
 m.clear_objective()
 return a,b,always
def groups(ps):
 rem=set(ps)
 while rem:
  q=[rem.pop()]
  for i,j in q:
   for a,b in D:
    p=i+a,j+b
    if p in rem:rem.remove(p);q.append(p)
  yield q
def states(low,high):
 # Axes can be renamed and reflected. Place the root on z=0, grid directions along +x,+y.
 for x,y,z in product(range(1,high//4+1),repeat=3):
  area=2*(x*y+y*z+x*z)
  if low<=area<=high:
   for i,j in product(range(1,2*x,2),range(1,2*y,2)):yield (2*x,2*y,2*z),area,((i,j,0),-3,1,2)
def walk(frame,a,b,box):
 p,n,s,t=frame
 d=s*a+t*b;axis=abs(d)-1
 w=list(p);w[axis]+=1 if d>0 else -1
 if w[axis] in [0,box[axis]]:
  w[abs(n)-1]-=1 if n>0 else -1
  return tuple(w),d,(-n*a if a else s),(-n*b if b else t)
 w[axis]+=1 if d>0 else -1
 return tuple(w),n,s,t
def unfold(cells,root,box,base,full=False):
 used={base[0]:root};f={root:base};q=[root];paths={root:{root}}
 for i,j in q:
  for a,b in D:
   p=i+a,j+b
   if p not in cells:continue
   h=walk(f[i,j],a,b,box);loc=h[0]
   if p in f:
    if f[p]!=h:return None,paths[i,j]|paths[p]
    continue
   if loc in used:return None,paths[i,j]|paths[used[loc]]|{p}
   paths[p]=paths[i,j]|{p};f[p]=h;used[loc]=p;q.append(p)
 if full:
  for p in circles:
   r,n,_,_=f[p];opp=list(r);axis=abs(n)-1;opp[axis]=box[axis]-opp[axis]
   if used.get(tuple(opp)) not in circles:return None,cells
  for p in squares:
   r,n,_,_=f[p]
   if not any(f[u][1]==n and sum(abs(i-j) for i,j in zip(f[u][0],r))==2 for u in squares):return None,cells
 return f,None
def test():
 m,z=constraints()
 low,high,known=forced(m,z)
 core=max(groups(p for p,x in known.items() if x),key=len)
 root=core[0]
 print('surface bounds',low,high,'fixed',len(known),'core',len(core),'root',root,flush=True)
 n=v=0
 for dims,area,start in states(low,high):
  n+=1
  f,bad=unfold(set(core),root,dims,start)
  if not bad:
   v+=1
   print('surviving cuboid',dims,area,start,flush=True)
   check(m.clone(),z,root,dims,start,area)
 print('checked',n,'possible starts',v)
def check(m,z,root,dims,start,area):
 m.add(sum(z.values())==area)
 s=solver();attempts=0;hits=0
 while True:
  status=s.solve(m)
  if status==cp.INFEASIBLE:break
  assert status in [cp.OPTIMAL,cp.FEASIBLE]
  attempts+=1;valid=True
  for group,adj,v in components(z,s):
   if v and root not in group:
    m.add_bool_or([~z[min(group)]]+[z[p] for p in adj]);valid=False
   elif not v and not any(i in (0,15) or j in (0,15) for i,j in group):
    m.add_bool_or([z[min(group)]]+[~z[p] for p in adj]);valid=False
  if not valid:continue
  cells={p for p,v in z.items() if s.value(v)}
  f,bad=unfold(cells,root,dims,start,True)
  if not bad:
   assert len(f)==area
   hits+=1
   print('O match',all((p in cells)==(orange_grid[p[0]][p[1]]=='#') for p in z),flush=True)
  m.add_bool_or([~z[p] for p in (bad or cells)])
 print('placements',hits,'tested',attempts,flush=True)
if __name__=='__main__':test()

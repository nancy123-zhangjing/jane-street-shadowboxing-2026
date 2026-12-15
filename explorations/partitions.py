"""Exhaustive size-only constraints on two of the local panels."""
from puzzle import *
from itertools import *
from collections import Counter
rooms=[(0,0,6,5),(0,5,5,6),(6,0,5,6),(5,6,6,5)]
def panel(id):
 r,c,h,w=rooms[id]
 s=[GRID_RAW[r+i][c+j] for i in range(h) for j in range(w)]
 adj=[set(p for p in range(h*w) if abs(p//w-j//w)+abs(p%w-j%w)==1) for j in range(h*w)]
 return w,s,adj
def connected(seed,k,adj,allowed):
 def dfs(chosen,options,ban):
  if len(chosen)==k:
   yield chosen;return
  ban=ban.copy();options=options.copy()
  while options:
   t=options.pop()
   yield from dfs(chosen|{t},(options|adj[t]) - (ban|chosen),ban)
   ban.add(t)
 yield from dfs({seed},adj[seed]&allowed,set(range(len(adj)))-allowed)
def around(items,adj):
 return set().union(*(adj[p] for p in items))-items
def reach(loc,universe,adj):
 s={loc}
 while True:
  u=around(s,adj)&universe
  if not u:return s
  s|=u
def enumerate_room(id):
 w,g,adj=panel(id)
 allcells=set(range(30))
 seeds={i:int(s) for i,s in enumerate(g) if s.isdigit()}
 z={v:k for k,v in seeds.items()}
 if id==2:
  for a in connected(z[3],3,adj,allcells-set(seeds)|{z[3]}):
   for b in connected(z[7],7,adj,allcells-set(seeds)-a|{z[7]}):
    c=allcells-b-a
    if len(reach(z[20],c,adj))!=20:continue
    pairs=[bool(around(d,adj)&e) for d,e in [(a,b),(a,c),(b,c)]]
    if sum(pairs)!=2:continue
    yield a if not pairs[2] else b if not pairs[1] else c
 elif id==0:
  for b in connected(z[7],7,adj,allcells-{z[21]}):
   for extra in combinations(allcells-b-{z[21]},2):
    c=allcells-b-set(extra)
    if len(reach(z[21],c,adj))!=21:continue
    if not (around(b,adj)&c):continue
    for e in [set(),set(extra),{extra[0]},{extra[1]}]:
     if (around(b,adj)&e or around(c,adj)&(set(extra)-e)):continue
     yield b|e
if __name__=='__main__':
 for id in [0,2]:
  w,s,adj=panel(id)
  grids=list(enumerate_room(id))
  print('id',id,'grids =',len(grids))
  print(Counter(''.join(str(int(i in g)) for i,t in enumerate(s) if t in SYMBOLS) for g in grids).most_common(10))
  for i,t in enumerate(s):
   if t!='.': print(i//w,i%w,t,sum(i in g for g in grids))
  for g in grids[:2]:
   for i in range(0,30,w):print(''.join('#' if j in g else '.' for j in range(i,i+w)),s[i:i+w])

def tr_room():
 w,s,adj=panel(1);allcells=set(range(30));seeds={int(t):i for i,t in enumerate(s) if t.isdigit()}
 a={seeds[1]}
 for b in connected(seeds[8],8,adj,allcells-a-{seeds[9]}):
  for c in connected(seeds[9],9,adj,allcells-a-b):
   cols=[(a,0),(b,1)]
   for col in [0,1]:
    fixed=[set(),set()]
    for q,m in cols+[(c,col)]:
     fixed[m]|=q;fixed[1-m]|=around(q,adj)
    if fixed[0]&fixed[1]:continue
    free=allcells-fixed[0]-fixed[1]
    for mask in product([0,1],repeat=len(free)):
     yield fixed[1]|{p for p,v in zip(free,mask) if v}

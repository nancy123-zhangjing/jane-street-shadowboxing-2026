from constraints import *
from itertools import product
from collections import Counter, defaultdict
from functools import lru_cache
from decode import INK


def leftover(keep_r=True, keep_new=True):
    for i,r in enumerate(GRID_RAW):
        for j,v in enumerate(r):
            if v not in SYMBOLS:continue
            for d in range(2):
                if d==0 and (i<9 or keep_r) and (i,j) not in INK: continue
                if d and keep_new and j<=6 and (i,j) in INK:continue
                yield (i,j,d,'.-'[v in ('—■','|■')[d]])

def possibilities(pts):
    L=defaultdict(dict)
    for d,t,k in product(range(2),range(2),range(11)):
        bits=[(n,p[3])for n,p in enumerate(pts) if p[t]==k and p[2]==d]
        for l in range(1,6):
            for q in combinations(bits,l):
                mask=sum(1<<e[0] for e in q)
                code=''.join(e[1]for e in q)
                for rev in [1,-1]:
                    if code[::rev] in marks.values():
                        char=next(c for c,v in marks.items() if v==code[::rev])
                        L[char].setdefault(mask, ('v' if d else 'h')+'rc'[t]+str(k+1)+('+' if rev==1 else '-'))
    return L

def solve(pts,phrase):
    rem=''.join(t for t in phrase if t in marks)
    if count_signals(rem)!=Counter(a[-1]for a in pts):
        return 'wrong counts'
    L=possibilities(pts)
    @lru_cache(100000)
    def dfs(rem,free):
        if not rem:return []
        if set(rem)<=set('ET'):return [('single',free)]
        active=sorted(set(rem)-set('ET'))
        vals={x:[mask for mask in L[x] if mask&free==mask] for x in active}
        u=min(active,key=lambda x:(len(vals[x])/rem.count(x),-len(marks[x])))
        if len(vals[u])<rem.count(u):return
        for m in vals[u]:
            s=dfs(rem.replace(u,'',1),free^m)
            if s is not None:return [(u,L[u][m],m)]+s
    return dfs(rem,(1<<len(pts))-1)

if __name__=='__main__':
    for r in [True,False]:
        pts=list(leftover(r))
        L=possibilities(pts)
        print('bits',len(pts),'impossible',''.join(c for c in marks if not L[c]))
        for v in ['TWENTYSIXHELLOTO','2026ANDINWITH','OLDYEARSTARTOFF','CALENDARTIMETOSTART','MORSESAYHELLOTO','PUZZLESNOWFOR','OLDWORLDANDENTER']:
            print(v, solve(pts,v+('YEA' if r else 'YEAR')))

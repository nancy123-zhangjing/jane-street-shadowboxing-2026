"""Search for follow-up Morse fragments along different arrangements of index lines.
A line is allowed to turn at a straight boundary such as the main diagonal.
We keep signal order along the line. Inputs are fixed by the four solved grids.
"""
from reveal import *
from collections import defaultdict
from itertools import product
from pairs import terms
def fragments(pts):
    xs=[(r,c,int(x in '—■'),int(x in '|■')) for r,c,x in pts]
    signals={}
    for trans,yy,xx in product([0,1],[1,-1],[1,-1]):
        a=sorted([(5+yy*((p[trans])-5),5+xx*((p[1-trans])-5),p[2+trans],p[3-trans]) for p in xs])
        for bound in range(7):
            for cut in ([0] if bound==0 else range(-10,11)):
                moved=[]
                for i,j,h,v in a:
                    f=[0,i-j,i+j-10,j-5,i-5,abs(i-5)-abs(j-5),abs(i-5)+abs(j-5)][bound]
                    t=int(f>cut)
                    moved.append((i,j,h,v,t))
                for rot,rev in product(range(8),range(2)):
                    if bound==0 and rot:continue
                    def position(i,j,h,v,t):
                        if t:
                            if rot&1:i,j=j,i
                            if rot&2:i=10-i
                            if rot&4:j=10-j
                        return i, (-j if t and rev else j),h,v,t
                    lines=[[]for _ in range(11)]
                    for i,j,h,v,t in moved:
                        u,w,*y=position(i,j,h,v,t)
                        lines[u].append((w,h,v,t))
                    if max(map(len,lines))>4:continue
                    for first in [-1,0,1]:
                        for x in lines:x.sort(key=lambda p:(first*p[3],p[0]))
                        for key in range(4):
                            w=''.join(decode.get(''.join('.-'[p[1+((key>>p[3])&1)]] for p in l),'_' if not l else '?') for l in lines)
                            if '?' in w:continue
                            signals.setdefault(w,(trans,yy,xx,bound,cut,rot,rev,first,key))
    return signals
def sources():
    for name,cond in [('ink',lambda i,j:R[i,j]),('extra',lambda i,j:R[i,j] or i==10),('white',lambda i,j:not R[i,j])]:
        yield name,[(i,j,x) for (i,j),x in SYM_CELLS.items() if cond(i,j)]
def report(name,signals):
    from phrase import build,score
    build()
    print('SOURCE',name,len(signals))
    for key in terms+['CALENDAR','DECEMBER','OLDYEAR','TWENTYSIX']:
        if len(key)<4:continue
        hit=[s for s in signals if key in s.replace('_','')]
        if hit:print(key,len(hit),sorted(hit,key=lambda t:score(t.replace('_','')),reverse=True)[:3])
    top=sorted([(score(s.replace('_','')),s)for s in signals],reverse=True)
    print(top[:7])
if __name__=='__main__':
    for name,pts in sources():report(name,fragments(pts))

from reveal import *
from sparse import paths
from masksentence import *
import re
def byregion(regs,alt=True):
 for b in range(8):
  for seq in itertools.permutations(range(4)):
   ps=[]
   for n in seq:
    r,c,h,w=regs[n]
    cells=[(r+i,c+j) for i in range(h) for j in range(w)]
    def order(p):
     x,y=p
     if b&4:x,y=y,x
     return ((-1)**(b&1)*x,(-1)**((b&2)//2)*y)
    ps+=sorted(cells,key=order)
   yield 'reg'+str(b)+''.join(map(str,seq)),ps
def reads():
 for n,pts in list(paths())+list(byregion(rooms)):
  for rev in range(8):
   def f(p):
    x,y=p
    if rev&4:x,y=y,x
    if rev&1:x=10-x
    if rev&2:y=10-y
    return x,y
   yield n+':'+str(rev),[f(p) for p in pts]
if __name__=='__main__':
 import collections
 words=['twenty six','twenty seven','father time','the old year','old year','happy new year','end of year','dear friend','twentysix','boxing day','happy','new year','the new year','shadow','twenty','the new','twenty six','fun puzzles','old friend','the old','this year','next year','old pal','twenty twenty six','mister','mr chips','yesterday','world','year','jane street','jane','new','the']
 targets={encode(x,'',''):x for x in words}
 from sparse import wordlist
 d=collections.defaultdict(list)
 for w,s in wordlist(150000):
  if len(w)>3:d[encode(w,'')].append((w,s))
 for s in words:d[encode(s,'','')].append((s,-2))
 a={}
 for name,pts in reads():
  for part in [0,1]:
   v=''.join(T[p] for p in pts if T[p] in SYMBOLS and (R[p] or (part and p[0]==10)))
   for x,b in enumerate(['•|','•—']):
    t=''.join('.' if q in b else '-' for q in v)
    a.setdefault(t,(part,name,x,v))
 for t,g in a.items():
  if t in targets:print('direct',t,g,targets[t])
  if t in d:print('word',t,g,d[t][:2])
 print('patterns',len(a))
 for part in [0,1]:
  for b in ['•|','•—']:
   for f in [0,1]:
    z=sorted((sum(i!=j for i,j in zip(t,encode('twentysix','',''))),t,u) for t,u in a.items() if u[0]==part and u[2]==(['•|','•—'].index(b)) and int('reg' in u[1])==f)
    print(z[:1])

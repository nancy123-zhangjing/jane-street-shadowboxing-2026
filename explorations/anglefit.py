from reveal import *
from collections import defaultdict
from itertools import product
import math
from fractions import Fraction
def sweep(ps):
 angles=set()
 for r,c in ps:
  for u,v in ps:
   if c!=v:angles.add(Fraction(r-u,c-v))
 for a in sorted(angles):
  h,k=a.numerator,a.denominator
  for s in [-1,1]:
   v=sorted(range(len(ps)),key=lambda i:(ps[i][0]*k-ps[i][1]*h,ps[i][1]*s))
   yield v,(h,k,s,0)
   yield v[::-1],(h,k,s,1)
def sources():
 yield 'B',[p for p in SYM_CELLS if R[p]]
 yield 'BR',[p for p in SYM_CELLS if R[p] or p[0]==10]
 yield 'W',[p for p in SYM_CELLS if not R[p]]
 yield 'WH',[p for p in SYM_CELLS if not R[p] and p[0]!=10]
 yield 'F',list(SYM_CELLS)
def keys():
 words='TWENTYSIX OLDYEAR NEWYEAR CALENDAR GOODBYE TOTHENEWYEAR YEAR OLDYEAR THISYEAR FATHERTIME HELLOTOTHENEWYEAR MORSE NEWYEAR DECEMBER FRIEND HELLO STARTTHENEW THEOLDYEAR THETIMES TIME NEXTYEAR SHADOWBOXING HAPPINESS THESIXTIES THENEW HAPPYYEAR THEOLD DEARFRIEND HAPPYNEWYEAR TWENTYSEVEN JANESTREET NEXTYEAR YEARS PUZZLES INTO THENEWYEA LIGHTUPYEAR TIMEFOR WORLDS ENDOFYEAR SOLVER LASTYEAR CALENDA FRIENDS OLDYEAR CALENDAR RINGINTHENEWYEAR HELLONEWYEAR STARTTHENEWYEAR GOODBYETWENTYSIX'.split()
 return {encode(s,''):s for s in words}
def test():
 goals=keys()
 for name,p in sources():
  patterns={}
  for o,t in sweep(p):
   for f in range(4):
    h=''.join('.-'[T[p[j]] in ('—■' if not (f>>R[p[j]])&1 else '|■')]for j in o)
    patterns.setdefault(h,(t,f))
  hits=[]
  for s in goals:
   if len(s)!=len(p): continue
   q=min((sum(x!=y for x,y in zip(s,v)),v)for v in patterns)
   if q[0]<=2:hits.append((q[0],goals[s],q[1],patterns[q[1]]))
  print(name,len(patterns),sorted(hits)[:8])
if __name__=='__main__':test()

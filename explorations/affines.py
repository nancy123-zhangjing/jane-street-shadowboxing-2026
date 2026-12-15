"""Morse projections on equally spaced lines, optionally wrapping around 11x11."""
from phrase import *
from math import gcd
def dirs(n):
 for x,y in product(range(-n,n+1),repeat=2):
  if gcd(x,y)==1:yield (x,y)
def prep(sub,extent=5):
 data=np.array([(i,j,int(x in '—■'),int(x in '|■')) for i,j,x in sub])
 y,x,b,c=data.T
 norm={}
 for name,ax in [('h',b),('v',c),('b',b^c),('either',b|c),('both',b&c)]:
  for i,j in dirs(extent):
   s=i*(y-5)+j*(x-5)
   t=j*(y-5)-i*(x-5)
   for m in [s,(s+5)%11]:
    if len(set(m))!=11 and np.ptp(m)>12:continue
    if max(Counter(m).values())>5:continue
    for t1 in [t,y,x,(t+5)%11]:
     for sign in [1,-1]:
      idx=np.lexsort((sign*t1,m))
      idxs=np.split(idx,np.where(np.diff(m[idx]))[0]+1)
      v=''.join(decode.get(''.join('.-'[a] for a in ax[z]),'?') for z in idxs)
      if '?' in v:continue
      norm.setdefault(v,(name,i,j,sign))
 return norm
def sets():
 yield 'concealed', [(i,j,s) for (i,j),s in SYM_CELLS.items() if R[i,j]]
 yield 'remaining', [(i,j,s) for (i,j),s in SYM_CELLS.items() if R[i,j] or i>8]
 yield 'unassigned',[(i,j,s) for (i,j),s in SYM_CELLS.items() if (R[i,j] and j>6) or (not R[i,j] and i>8)]
def main():
 build()
 for label,sub in sets():
  d=prep(sub)
  hits={}
  for w,t in d.items():
   for a in range(len(w)):
    u=w[a:]+w[:a];sc=score(u)
    hits.setdefault(u,(sc[0],sc[1],u,t,a))
  print(label,len(d),len(hits))
  print(*sorted(hits.values(),reverse=True)[:6],sep='\n')
  print('theme',[(u,s[3])for u,s in hits.items() if any(p in u for p in ['TWENT','BOXING','HAPPY','HELLO','HELLO','WORLD','THENEW','YEAR','BYE','CALEN','STREET','DEAR','OLD','TIME','RING','MISTER','TWOTH','SOLV','MR','GREET','YESTE'])][:8])
if __name__=='__main__':main()

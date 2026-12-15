from phrase import *
from pairs import terms
def pick(a,vertical=0,rev=0,pu=1):
 rows=[]
 for x,y in zip(T.T if vertical else T,a.T if vertical else a):
  l=[z for z,m in zip(x,y) if m==0 and (z in SYMBOLS or( pu and z in PUNCT))]
  if rev:l=l[::-1]
  w=''.join('.-'[s in ('|■' if vertical else '—■')]for s in l)
  rows.append(decode.get(w,'?' if w else '_'))
 return ''.join(rows)
def candidates():
 for a,desc in mosaics():
  for x in [a,1-a]:
   for v in [0,1]:
    for r in [0,1]:
     t=pick(x,v,r)
     if any(c in t for c in '0123456789?'):continue
     yield t,(desc,v,r)
     yield t[::-1],(desc,v,r)
if __name__=='__main__':
 build();dd={}
 for u,t in candidates():dd.setdefault(u,t)
 for s in terms+['LEADER','BOARD','LEADERBOARD','SCORE','NAMES','AGAIN','GONE','THANK','LIST']:
  if len(s)<4:continue
  L=[w for w in dd if s in w.replace('_','')]
  if L:print(s,len(L),sorted(L,key=lambda u:score(u.replace('_','')),reverse=True)[:6])
 print(sorted([(score(w.replace('_','')),w,t)for w,t in dd.items() if len(w.replace('_',''))>=9],reverse=True)[:10])

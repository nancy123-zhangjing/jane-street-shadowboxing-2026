from sparse import *
from morse import decode
def decode1(text,tab,before=False):
 ws=[];w='';q=''
 for c in text:
  if c not in tab:
   if q:w+=decode.get(q,'?');q=''
   ws.append(w.lower());w='';continue
  k=tab[c]
  if before and k>1 and q:w+=decode.get(q,'?');q=''
  q+='.-'[k%2]
  if not before and k>1:w+=decode.get(q,'?');q=''
 return ws
def variants(t):
 for p in itertools.permutations(range(4)):
  for before in [0,1]:
   yield ''.join(map(str,p))+str(before),decode1(t,dict(zip(abc,p)),before)
if __name__=='__main__':
 from strips import sequences
 d=dict(wordlist(250000));pool=[]
 for name,t in [(n,seq(a)) for n,a in paths()]+list(sequences()):
  for k,r in variants(t):
   if len(r)!=3 or '?' in ''.join(r) or '' in r:continue
   cost=sum(d.get(w,-15-len(w)) for w in r)
   pool.append((cost,str(name),k,' '.join(r)))
   if name=='row' and max(len(w) for w in r)<9:print(name,k,r)
 print(*sorted(pool,reverse=True)[:5],sep='\n')

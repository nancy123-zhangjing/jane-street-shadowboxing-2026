from pairs import *
from itertools import product
def ways(M):
  u=M.cumsum(axis=1)
  v=M[:,::-1].cumsum(axis=1)[:,::-1]
  x=np.zeros_like(u);y=np.zeros_like(u)
  for j in range(1,M.shape[1]):
   x[:,j]=(x[:,j-1]+1)*M[:,j]
   y[:,-1-j]=(y[:,-j]+1)*M[:,-1-j]
  return (u,v,x,y,x+y,u+v,u-v,x-y)
def signals(M):
 a=[]
 for b,f in product(range(2),repeat=2):
  m=np.where(M>=0,M==b,False).astype(int)
  for z in ways(m.T if f else m):
   a.append(z.T if f else z)
 return a
def moves():
 for mode in range(3):
  if mode==0:L=signals(R)
  if mode==1:
   L=[np.zeros_like(R) for _ in range(32)]
   for r,c,h,w in rooms:
    I=np.s_[r:r+h,c:c+w]
    for z,t in zip(L,signals(R[I])):z[I]=t
  if mode==2:
   L=[np.zeros_like(R) for _ in range(32)]
   for k,(r,c,h,w) in zip('GBPO',rooms):
    I=np.s_[r:r+h,c:c+w]
    for z,t in zip(L,signals(get(k))):
     z[I]=(t[:h] if r else t[-h:])[:,:w] if c else (t[:h] if r else t[-h:])[:,-w:]
  for t,dx in enumerate(L):
   yield mode,t,dx
def sweep():
 from phrase import build,score
 build()
 seen={}
 for mode,t,dx in moves():
  for pol in range(5):
   pts=[(i,j,s) for (i,j),s in SYM_CELLS.items() if (pol==0 and R[i,j]) or (pol==1 and (R[i,j] or i==10)) or (pol==2 and not R[i,j]) or pol>=3]
   for axis in range(2):
    for flip,dr,op,mod,rev in product(range(2),[-1,1],[0,1,-1],(0,11),[1,-1]):
     d=defaultdict(list)
     for i,j,s in pts:
      n=dx[i,j] if pol!=3 or R[i,j] else 0
      idx=(i if not axis else j)*op+dr*n
      if mod:idx%=11
      d[idx].append((rev*(j if not axis else i),i,j,'.' if s in ('•—' if flip else '•|') else '-'))
     if len(d)<4:continue
     start,end=min(d),max(d)
     if end-start>18:continue
     q=''.join(decode.get(''.join(t[-1] for t in sorted(d.get(i,[]))),'?' if i in d else '_') for i in range(start,end+1))
     if '?' in q or any(s.isdigit() for s in q):continue
     for v in [q,q[::-1]]:
      seen.setdefault(v,(mode,t,pol,axis,flip,dr,op,mod,rev))
 print(len(seen))
 for s in terms:
  if len(s)<4:continue
  q=[a for a in seen if s in a.replace('_','')]
  if q:print(s,len(q),q[:4])
 print(*sorted([(score(x.replace('_','')),x,v) for x,v in seen.items() if len(x.replace('_',''))>=6],reverse=True)[:5],sep='\n')
if __name__=='__main__':sweep()

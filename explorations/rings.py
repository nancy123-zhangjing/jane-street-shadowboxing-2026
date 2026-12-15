from stencilreads import *
def ring(n):
 k=5-n;m=5+n
 return ([(k,x) for x in range(k,m)]+[(x,m) for x in range(k,m)]+[(m,x) for x in range(m,k,-1)]+[(x,k) for x in range(m,k,-1)])
def turn(a,d):
 z=a.copy()
 for k,s in enumerate(d,1):
  p=tuple(np.array(ring(k)).T)
  z[p]=np.roll(a[p],s)
 return z
def mechanisms():
 seen=set()
 for q,t in enumerate(views(R)):
  for a in range(8):
   for b in range(-10,11):
    d=[a*j+b for j in range(1,6)]
    v=turn(t,d)
    if v.tobytes() not in seen:yield ('eq',q,a,b),v;seen.add(v.tobytes())
  for j in range(240):
   v=turn(t,[j]*5)
   if v.tobytes() not in seen:yield ('one',q,j),v;seen.add(v.tobytes())
  for j in range(120):
   v=turn(t,[round(j*k/15) for k in range(1,6)])
   if v.tobytes() not in seen:yield ('rad',q,j),v;seen.add(v.tobytes())
if __name__=='__main__':
 build()
 ans=search(mechanisms())
 with open('work/rings.txt','w') as f:
  for a in ans:print(*a,file=f)
 print(*ans[:3],sep='\n')

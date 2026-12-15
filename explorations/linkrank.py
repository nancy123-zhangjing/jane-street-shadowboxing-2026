from ranking import *
from collections import defaultdict
def ci(n):
 if n<0:return 0
 return n.bit_count()
def mat(x):
 return np.array([list(r) for r in grids[x]])=='#'
def rank_check(A,B):
 # all two-way Boolean properties
 def boolean(U):
  for col in U[0].keys():
   z=np.array([u[col] for u in U])
   for k in range(2,6):
    for l in range(k):
     yield f'{col}%{k}={l}',z%k==l
   for p in np.unique(z):
    yield f'{col}={p}',z==p
    yield f'{col}>{p}',z>p
 def mask(bits):
  return sum(int(q)<<j for j,q in enumerate(bits))
 M=(1<<42)-1
 target={}
 for name,seq in target_orders():
  for g,m in info(seq):
   b=mask(m)
   for sign,bits in [('+',b),('-',M^b)]:
    target.setdefault(bits,name+sign+g)
 best=50;report=''
 for method,values in A:
  table={}
  for col,bits in boolean(values):
   q=mask(bits)
   if 4<=ci(q)<=38:table.setdefault(q,col)
  for t,name in target.items():
   for q,key in table.items():
    d=ci(t^q)
    if d<best:best=d;report=(method,key,name,d)
 return report
def greens():
 x=mat('G');x[:,0]=1
 def feats(x):
  coords=list(map(tuple,np.argwhere(~x).tolist()))
  ids,_=label(~x)
  records=[]
  for y,z in coords:
   v=shape(set(map(tuple,np.argwhere(ids==ids[y,z]).tolist())),x)
   v.update(row=y,col=z,total=y+z,dif=y-z,rmax=max(y,z),rmin=min(y,z),radius=abs(y-6)+abs(z-6),distance=(y-6)**2+(z-6)**2)
   for nm,(i,j) in dict(H=(0,1),V=(1,0),D=(1,1),A=(1,-1)).items():
    a,b=[next(t-1 for t in range(1,15) if not (0<=y+t*h*i<13 and 0<=z+t*h*j<13 and not x[y+t*h*i,z+t*h*j])) for h in [-1,1]]
    v[nm+'a']=a;v[nm+'b']=b;v[nm+'sum']=a+b;v[nm+'max']=max(a,b)
   records.append(v)
  return records
 for i,v in enumerate(views(x)):
  yield 'G'+str(i),feats(v)
def comp():
 for mode in range(6):
  for rot in range(8):
   us={k:components(list(views(mat(k)))[rot],mode) for k in grids}
   for order in ['BGPO','YOPGB'[1:],'PGOB','BOGP']:
    yield f'{mode}{rot}'+order,sum((us[k] for k in order),[])
if __name__=='__main__':
 print('G',rank_check(greens(),None),flush=True)
 print('all',rank_check(comp(),None))

from puzzle import *
from relation import views
import numpy as np, itertools
from partitions import rooms
def boards():
 for k,v in grids.items():
  a=np.array([list(s) for s in v])=='#'
  for i,x in enumerate(views(a)):yield k+str(i),x
def tri(n,maxi=5):
 J=[]
 for m,d in itertools.product([2,3],[1,2,3]):
  for left in range(-2,n-m*4-d+3):
   il=np.arange(5)*m+left
   ir=il+d-1
   if ir[0]<0 or il[-1]>=n:continue
   J.append(((left,m,d),(np.arange(n)[None,:]>=il[:,None])&(np.arange(n)[None,:]<=ir[:,None])))
 return J
def bands(n,h):
 for m,d in itertools.product([2,3],[1,2,3]):
  for left in range(-d+1,n-m*(h-1)):
   idr=np.arange(h)*m+left
   t=np.arange(n)[None,:]-idr[:,None]
   yield (left,m,d),(t>=0)&(t<d)
 for m in range(n):
  idr=(np.arange(h)*n+m)//h
  if idr[-1]>=n:continue
  yield (m,0,0),np.eye(n,dtype=bool)[idr]
def features(x):
 # contiguous run lengths and coordinates
 r,c=np.mgrid[:len(x),:len(x)]
 def runs(a):
  v=[];n=np.zeros(len(x),int)
  for b in a:
   n=np.where(b,n+1,0);v.append(n)
  return np.array(v)
 for i,a in enumerate([x,~x]):
  h=runs(a.T).T;v=runs(a);s=runs(a[:,::-1].T).T[:,::-1];t=runs(a[::-1])[::-1]
  for f,u in [('axial',h+s-a),('neighbor',h+s-2*a),('sum',a.sum(1)[:,None]+0*r),('dist',np.maximum(h,s)),('back',h),('fwd',s),('min',np.minimum(h,s)),('sided',h-s)]:
   if f=='axial':z=v+t-a
   if f=='neighbor':z=v+t-2*a
   if f=='sum':z=a.sum(0)[None,:]+0*r
   if f=='dist':z=np.maximum(v,t)
   if f=='back':z=v
   if f=='fwd':z=t
   if f=='min':z=np.minimum(v,t)
   if f=='sided':z=v-t
   yield (i,f+'cmp0'),np.sign(u-z)+1+2*((u==0)&(z==0))
   yield (i,f+'cmp1'),np.sign(u-z)+1+2*((u==1)&(z==1))
   yield (i,f+'mod2'),u%2+2*(z%2)
   for d in range(0,4):
    yield (i,f+'gt'+str(d)),(u>d)+2*(z>d)
  for d in (1,2,3,4):
   q=np.pad(a.astype(int),d)
   areas=np.lib.stride_tricks.sliding_window_view(q,(d+1,d+1))[:len(x),:len(x)]
   m=areas.sum((-2,-1))
   yield (i,'sum'+str(d)),m%4
   for l,aa in [('direct',areas),('corners',areas[:,:,[0,-1],:][:,:,:,[0,-1]])]:
    U=aa.max(-2).sum(-1);V=aa.max(-1).sum(-1)
    for j in range(1,aa.shape[2]):
     yield (i,l+'dims'+str(d)+'.'+str(j)),(U>j)+2*(V>j)
    U=aa.sum(-1).max(-1);V=aa.sum(-2).max(-1)
    for j in range(1,aa.shape[2]):
     yield (i,l+'max'+str(d)+'.'+str(j)),(U>j)+2*(V>j)
   b=areas[:,:,0,0];p=areas[:,:,0,-1];q=areas[:,:,-1,0];v=areas[:,:,-1,-1]
   for tag,y in [('nw',p+2*q),('nx',p+2*b),('nc',(b^p)+2*(b^q)),('xo',(b^v)+2*(p^q)),('ns',(p|q)+2*(b|v)),('half',((p+b)>(q+v))+2*((p+v)>(b+q)))]:yield (i,tag+str(d)),y
def strides(n,w):
 indices={}
 for step in [1,2,3]:
  for start in range(n-(w-1)*step):indices[tuple(start+step*np.arange(w))]=(start,step)
 for d in range(w):
  jj=(n*np.arange(w)+d)//w
  if jj[-1]<n:indices[tuple(jj)]=('m',d)
 return np.array(list(indices)),list(indices.values())
def search():
 import collections
 valid=collections.defaultdict(dict)
 for name,x in boards():
  tags,arr=zip(*features(x)); f=np.stack(arr)
  for p,(r,c,h,w) in enumerate(rooms):
   g=np.array(GRID_RAW)[r:r+h,c:c+w]
   t=np.array([['•—|■'.find(y) for y in a] for a in g])
   ii,jj=np.where(t>=0);labels=t[ii,jj]
   A,yi=strides(len(x),h);B,xi=strides(len(x),w)
   rows=A[:,None,ii];cols=B[None,:,jj]
   a=f[:,rows,cols]
   present=sorted(set(labels));h0=[list(labels).index(v) for v in present]
   b=a[...,h0]
   m=((a==b[...,np.searchsorted(present,labels)]).all(-1))&(~(np.diff(np.sort(b,axis=-1),axis=-1)==0).any(-1))
   for i,j,k in zip(*np.where(m)):
    q=list(map(int,b[i,j,k])); key=(tags[i],tuple(({0,1,2,3}-set(q)) if False else sorted(set(range(4))-set(q))+q))
    valid[key].setdefault((p,name[0]),[]).append((name,yi[j],xi[k]))
 print('exact full matches')
 C=collections.Counter()
 for tag,items in valid.items():
  for S in itertools.permutations("BGPO"):
   z=sum((p,k) in items for p,k in enumerate(S))
   if z>=3: C[z]+=1
   if z>=4:print(tag,S,items)
 print(C,len(valid))
if __name__=='__main__':search()

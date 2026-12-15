from reveal import *
from itertools import *
from collections import defaultdict
def subsets():
 yield 'whole',[(i,j,R) for i,j in SYM_CELLS]
 for whole in [0,1,2]:
  A={}
  for k,(r,c,h,w) in zip('GBPO',rooms):
   if whole==0:a=R[r:r+h,c:c+w]
   if whole==1:a=get(k).astype(int)
   if whole==2:
    b=tableau(pad=20,default=2)
   for i,j in SYM_CELLS:
    if r<=i<r+h and c<=j<c+w:
     if whole<2:
      A[i,j]=(i-r+(len(a)-h if not r else 0),j-c+(a.shape[1]-w if not c else 0),a)
     else:A[i,j]=(i+20,j+20,b)
  yield ['room','original','full'][whole],[A.get((i,j),(5,5,R)) for i,j in SYM_CELLS]
def feature(i,j,a):
 target=int(a[i,j]);box={}
 def side(dr,dc,q):
  v=[];r=i+dr;c=j+dc
  while r>=0 and c>=0 and r<len(a) and c<a.shape[1] and a[r,c]!=2:
   v.append(int(a[r,c]==q));r+=dr;c+=dc
  return v
 for d,(dr,dc) in enumerate([(0,1),(1,0),(1,1),(1,-1)]):
  for key,q in zip('01sn',[0,1,target,1-target]):
   L=side(dr,dc,q);B=side(-dr,-dc,q)
   for k,f in [('num',sum),('last',lambda x:x[-1] if x else 0),('run',lambda x:len(list(takewhile(bool,x)))),('dist',lambda x:len(list(takewhile(lambda c:not c,x)))),('ran',lambda x:len(list(groupby(x)))),('blocks',lambda x:sum(k for k,g in groupby(x))),('adj',lambda x:x[0] if x else 0),('end',all),('empty',any)]:
    u,v=f(L),f(B)
    for o,z in zip(['plus','minus','dif','abs','sum','max','min','prod'],[u,v,u-v,abs(u-v),u+v,max(u,v),min(u,v),u*v]):box[d,key,k,o]=z
 return box
def ranks():
 targets=defaultdict(list)
 for (i,j),s in SYM_CELLS.items():
  x,y=int(s in '—■'),int(s in '|■')
  for k,v in dict(main=y if R[i,j] else x,free=x if R[i,j] else y,width=x,height=y,square=int(x==y)).items():targets[k].append(v)
 sign=np.array([R[p] for p in SYM_CELLS])
 out=defaultdict(dict)
 def test(A,b):
  for m,x in targets.items():
   t=np.array(x)
   val=(A==t).sum()
   val=min(val,len(t)-val)
   out[m].setdefault(A.tobytes(),(val,b))
 for name,A in subsets():
  db=[feature(*pt) for pt in A]
  for d,a,b,c in db[0]:
   if d%2:continue
   H,V=[np.array([x[dd,a,b,c] for x in db],int) for dd in [d,d+1]]
   for k,w in enumerate([H,V,np.where(sign,H,V),np.where(sign,V,H),H+V,H-V,abs(H-V),H*V]):
    for p in [0,1,2,3,'odd','even']:
     z=w>p if isinstance(p,int) else w%2==(1 if p=='odd' else 0)
     test(z,(name,d,a,b,c,k,p))
 for k,v in out.items():print(k,len(v),sorted(v.values(),key=lambda g:g[0])[:7])
if __name__=='__main__':ranks()

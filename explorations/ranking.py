"""Test rank-preserving associations between the 42 white components and yellow marks."""
import itertools, math, numpy as np
from collections import Counter
from scipy.ndimage import label,find_objects
from sparse import paths
from puzzle import grids,SYM_CELLS
from morse import decode
from relation import views

def shape(cells,x):
 yy,xx=zip(*cells)
 a,b=min(yy),min(xx);r,c=max(yy),max(xx);h,w=r-a+1,c-b+1
 p=len(cells)
 lines=[set(yy),set(xx)]
 perimeter=sum((i+u,j+v) not in cells for i,j in cells for u,v in [(1,0),(0,1),(-1,0),(0,-1)])
 att=sum(i==0 or j==0 or i==len(x)-1 or j==len(x)-1 for i,j in cells)
 obj=x[a:r+1,b:c+1]
 nr=max(Counter(yy).values());nc=max(Counter(xx).values())
 def direct(t):
  return max(len(list(g)) if y else 0 for l in t for y,g in itertools.groupby(l))
 mask=np.zeros((h,w),bool)
 for i,j in cells:mask[i-a,j-b]=1
 mx,my=direct(mask),direct(mask.T)
 H=np.sum(mask[:,1:] & mask[:,:-1]);V=np.sum(mask[1:] & mask[:-1])
 def rnd(m,n):return int(m>n)-int(m<n)
 return dict(width=w,height=h,x=b,y=a,endx=c,endy=r,span=w+h,aspect=w-h,ratio=rnd(w,h),long=max(w,h),short=min(w,h),area=p,bbox=w*h,lost=w*h-p,mix=int(obj.sum()),rect=int(p==w*h),perim=perimeter,bound=att,edge=bool(att),corn=bool((0,0) in cells),dx=b+c,dy=a+r,nr=nr,nc=nc,peak=rnd(nr,nc),mx=mx,my=my,maxrun=rnd(mx,my),adj=H+V,dH=H,dV=V,betw=rnd(H,V),rowruns=p-H,colruns=p-V)
def components(x,mode=0):
 m,n=label(~x)
 a=[]
 for v in range(1,n+1):
  points=set(map(tuple,np.argwhere(m==v).tolist()));b=shape(points,x)
  if mode==0:order=min(points)
  elif mode==1:order=(b['y'],b['x'])
  elif mode==2:order=(b['dy'],b['dx'])
  elif mode==3:order=max(points)
  elif mode==4:order=min((r+c,r) for r,c in points)
  elif mode==5:order=min((max(r,c),r,c) for r,c in points)
  a.append((order,b))
 return [b for p,b in sorted(a,key=lambda q:q[0])]
def target_orders():
 for n,p in paths():
  yield n,[SYM_CELLS[pt] for pt in p if pt in SYM_CELLS]
def info(seq):
 for glyph in '•—|■': yield glyph,np.array([c==glyph for c in seq])
 for glyph in ['—|','—■','|■']: yield glyph,np.array([c in glyph for c in seq])
def evaluate(U,rows):
 idx=range(42);results=[]
 for col in U[0]:
  vals=np.array([u[col] for u in U])
  if len(set(vals))<2:continue
  candidates=[(f'{col}%{int(k)}',vals%k==0) for k in [2,3,5]]+[(f'{col}>{k}',vals>k) for k in np.unique(vals)[:-1]]
  for f,t in candidates:
   a=t.sum()
   if not 4<=a<=38:continue
   for glyph,u in rows:
    b=u.sum();s=(t&u).sum()
    corr=(42*s-a*b)/math.sqrt(a*b*(42-a)*(42-b))
    results.append((round(abs(corr),4),f,glyph,int(a+b-2*s)))
 return max(results)
def main():
 for path in ['row','col','snake','diag0']:
  seq=dict(target_orders())[path]
  print(path,' '.join(''.join(seq[i:j]) for i,j in zip([0,9,26,34],[9,26,34,42])))
  for loc in [0,1,2]:
   u=[k for g in grids.values() for k in components(np.array([list(r) for r in g])=='#',loc)]
   print(' ',loc,evaluate(u,list(info(seq))))
 if True:
  u=[k for g in grids.values() for k in components(np.array([list(r) for r in g])=='#')]
  for col in ['area','width','height','perim','mix','lost','bbox','mx','my','dH','dV']:
   print(col,' '.join(str(v[col]) for v in u))
if __name__=='__main__':main()

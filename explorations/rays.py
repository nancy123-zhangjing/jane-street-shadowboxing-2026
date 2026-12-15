"""Integer-slope projections through four transparent grids over a fifth one."""
import numpy as np,itertools
from relation import views
from puzzle import *
def get(i):
 return np.array([list(r) for r in grids[i]])=='#'
def layer(name,dist,dr,dc,dh,dw):
 a=get(name)
 start=(len(a)-11)//2
 h,w=dh.shape[-2:]
 r,c=np.broadcast_arrays(start+np.arange(h)[:,None]+dist*dr+dh,start+np.arange(w)[None,:]+dist*dc+dw)
 legal=(0<=r)&(r<len(a))&(0<=c)&(c<len(a))
 v=np.stack(list(views(a)))[:,np.clip(r,0,len(a)-1),np.clip(c,0,len(a)-1)]
 return v,legal
def prompts():
 s=np.array(GRID_RAW)
 m=np.isin(s,list(SYMBOLS))
 p=np.isin(s,list(PUNCT))
 n=np.char.isdigit(s)
 return dict(any=m|n|p,marks=m,sig=m|p,ink=m&(s!='•'),h=np.isin(s,list('—■')),v=np.isin(s,list('|■')),bar=np.isin(s,list('—|')),num=n,dot=(s=='•'),box=(s=='■'),period=p)
def aim():
 # Score standardized within-family effects over all rotations
 f=[];t=[];used=[]
 b=prompts()
 for k,x in b.items():
  for kk,mask in [('all',np.ones_like(x)),('syms',b['marks']),('occ',b['any'])]:
   if kk=='syms' and k not in ('h','v','bar','dot','box'):continue
   if kk=='occ' and k not in ('num','period'):continue
   v=(x-x[mask].mean())*mask
   if not np.any(v):continue
   f.append(v.ravel()/np.linalg.norm(v));used.append(mask.ravel());t.append(k+kk)
 return np.array(f).T,np.array(used,dtype=float).T,t
def results(Y,T):
 a=Y.reshape(-1,121).astype(np.float32)
 f,u,t=TEST
 d=a@u
 v=(a*a)@u-d*d/u.sum(0)
 H=(a@f)/np.maximum(np.sqrt(np.maximum(1e-5,v)),.0001)*np.sqrt(u.sum(0)-1)
 H[v<.001]=0
 idx=np.argmax(abs(H),axis=0)
 return [(abs(h),h,t[i],T(j)) for i,(h,j) in enumerate(zip(H[idx,np.arange(len(t))],idx))]
def family(sets,steps,shift,border,mode):
 rows,cols,targets=sets
 p=len(rows)
 dr=rows[:,None,None];dc=cols[:,None,None];d=np.zeros((11,11),int)
 L=[]
 for j,k in enumerate('BGPO'):
  sh=(shift[0] if k=='P' else shift[1] if k=='O' else 0)
  v,leg=layer(k,steps[j],dr,dc,d+sh//2,d+sh%2)
  if k=='B':v=v[:2]
  u=(~v if mode else v)
  u=np.where(leg,u,border);L.append(u)
 A,B,C,D=L
 U=A[:,None]&B[None,:]
 V=C[:,None]&D[None,:]
 q=U.reshape(-1,p,11,11)[:,None]&V.reshape(-1,p,11,11)[None]
 def tag(i):return(steps,shift,border,mode,(int(i)//512,(int(i)//64)%8,(int(i)//8)%8,int(i)%8))
 out=[]
 for name,t in targets.items():
  m=q[:,:,t].sum(2)
  out+=results(m,lambda i:(name,)+tag(i))
  if len(t)>1:
   out+=results(m>0,lambda i:(name+'any',)+tag(i))
 return out
def query():
 z=list(itertools.product([-1,0,1],repeat=2));rows,cols=np.array(z).T
 T={'row':[3,5],'col':[1,7],'rook':[1,3,5,7],'diag':[0,2,6,8],'eight':[0,1,2,3,5,6,7,8],'nine':list(range(9))}
 return rows,cols,T
TEST=aim()
if __name__=='__main__':
 out=[]
 for steps in [(4,3,2,1),(1,2,3,4),(5,3,2,1),(6,2,1,5),(3,1,1,3),(3,1,0,2),(3,1,1,2),(2,1,0,1),(1,1,1,1)]:
  for border,mode in itertools.product(range(2),repeat=2):
   for shift in itertools.product(range(4),repeat=2):
    out.extend(family(query(),steps,shift,border,mode))
  print(steps,sorted(out,reverse=True)[0],flush=True)
 import json
 with open('work/rays.json','w') as f:json.dump([max(x for x in out if x[2]==k) for k in TEST[2]],f)

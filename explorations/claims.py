from puzzle import *
from source.extra import *
from scipy.ndimage import label,convolve
from rays import get
from relation import views
from collections import Counter
import numpy as np,itertools

def make(k,t,kind='orig'):
 u=np.zeros_like(t,int)
 if k=='B':
  if kind=='level':
   a=np.asarray(blue);return np.bincount(a.ravel())[a]
  if kind=='reg':
   a=np.asarray(blue)
   return np.bincount(a.ravel(),weights=(~t).ravel())[a]
  if kind=='orig':t=~t
 if k in 'PB':
  for x in [t,~t] if k=='P' else [t]:
   h,n=label(x);u[x]=np.bincount(h.ravel())[h[x]]
  return u
 if k=='O':return t*convolve(t.astype(int),np.ones((3,3),int),mode='constant')
 if k=='G':
  for i,j in zip(*np.where(t)):
   u[i,j]=1
   for di,dj in [(1,0),(0,1),(-1,0),(0,-1)]:
    x,y=i+di,j+dj;r=0
    while 0<=x<len(t) and 0<=y<len(t) and t[x,y]:
     x+=di;y+=dj;r+=1
    u[i,j]*=max(1,r)
  return u
def generate(k,kind='orig',allshifts=False):
 a=make(k,get(k),kind);n=len(a)
 for i,t in enumerate(views(a)):
  for dx,dy in itertools.product(range(-10,n) if allshifts else range(n-10),repeat=2):
   yield (k,i,dx,dy),sum(1<<j for j,((r,c),q) in enumerate(NUMBERS.items()) if 0<=r+dx<n and 0<=c+dy<n and t[r+dx,c+dy]==q)
def cover(kind='orig',allshifts=False):
 score={0:(1,[])}
 for k in 'BGPO':
  tt=list(generate(k,kind,allshifts));top=max(bin(q).count('1') for t,q in tt)
  print(k,top,[(str(t),bin(q)) for t,q in tt if bin(q).count('1')==top][:2])
  res={}
  for key,(cnt,assign) in score.items():
   for t,q in tt:
    total=key|q;n,b=res.get(total,(0,assign+[(t,bin(q))]));res[total]=(cnt+n,b)
  score=res
 print(kind,allshifts,'full fits',score.get(255))
if __name__=='__main__':
 for k in ['orig','reg','level']:cover(k)
 cover(allshifts=True)

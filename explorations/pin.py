from claims import *
from partitions import rooms
import itertools
from morse import *
from collections import Counter
def place(keys='GBPO',arr=None,dirs='0000'):
 t=np.zeros((11,11),int)
 for k,d,(r,c,h,w) in zip(keys,dirs,rooms):
  a=list(views(get(k) if arr is None else arr[k]))[int(d)]
  z=a[:h] if r else a[-h:]
  t[r:r+h,c:c+w]=z[:,:w] if c else z[:,-w:]
 return t
def pretty(a):
 for l in a:print(' '.join(str(x).rjust(2) for x in l))
R=place()
T=np.array(GRID_RAW)
if __name__=='__main__':
 Z=np.where(R,'#','.')
 pretty(Z)
 for key in [0,1]:
  print('visible',key,Counter(T[R==key]))
  pretty(np.where(R==key,T,' '))
 for q in [T]:
  for i,r in enumerate(q):
   print(''.join(('%s'%s if not a else {'•':'d','—':'H','|':'V','■':'S','.':'#'}.get(s,s)).rjust(2) for s,a in zip(r,R[i])))
def tableau(keys='GBPO',dirs='0000',arr=None,default=0,pad=22):
 A=np.full((2*pad+11,)*2,default,dtype=int)
 for k,d,(r,c,h,w) in zip(keys,dirs,rooms):
  t=list(views(get(k) if arr is None else arr[k]))[int(d)]
  i,j=(r if r else h-len(t))+pad,(c if c else w-len(t))+pad
  A[i:i+len(t),j:j+len(t)]=t
 return A

from reveal import *
from itertools import product
from collections import defaultdict
from pairs import terms
def bits():
 h=np.isin(T,list('—■')).astype(int)
 v=np.isin(T,list('|■')).astype(int)
 m=np.isin(T,list(SYMBOLS))
 return np.where(m,np.where(R,h,v),-1),np.where(m,np.where(R,v,h),-1),np.where(m,h,-1),np.where(m,v,-1)
def conds():
 i,j=np.indices((11,11));a=R
 b=np.zeros_like(R)
 for k,(r,c,h,w) in enumerate(rooms):b[r:r+h,c:c+w]=k+1
 for t in range(16):
  yield ('room',t),((t>>(b-1))&1)
 for k,z in enumerate(list(views(a))+list(views((T!='.').astype(int)))+list(views(np.isin(T,list('—■|•')).astype(int)))):
  yield ('direct',k),z
  for q,y in enumerate([a,*list(views(a))[2::2]]):
   for p,t in enumerate([z&y,z|y,z^y,(1-z)&y,(1-y)&z]):
    yield ('construct',k,q,p),t
 for k,v in enumerate([i,j,i+j,i-j,abs(i-5)+abs(j-5),np.maximum(abs(i-5),abs(j-5)),abs(i-5)-abs(j-5)]):
  for w in list(range(v.min(),v.max()+1))+['odd']:
   z=v%2 if w=='odd' else (v>w).astype(int)
   for p,t in enumerate([z,z&a,(1-z)&a,z^a,z|a,z&(1-a)]):yield ('cut',k,w,p),t
 for x,y in product(range(-4,5),repeat=2):
  z=np.roll(a,(x,y),(0,1))
  for p,t in enumerate([z,z&a,(1-z)&a,z^a,z|a,z&(1-a)]):yield ('shift',x,y,p),t
def charseq(pts,use):
 u=[]
 for line in pts:
  s=''.join('.-'[v] for k,v in line if (1<<k)&use)
  if s and (s not in decode or len(s)>4):return ''
  u.append(decode.get(s,'_'))
 return ''.join(u)
def data(a):
 r,c=np.where(a>=0)
 for t,(x,y) in enumerate([(r,c),(c,r)]):
  for d in [1,-1]:
   u=[[] for i in range(11)]
   for i in range(len(x))[::d]:
    u[x[i]].append((i,int(a[r[i],c[i]])))
   yield (t,d),u
def parses():
 s=bits()
 d=[[x for x in data(a)] for a in s]
 L={};seen=set()
 for tag,m in conds():
  idx=sum(int(x)<<i for i,x in enumerate(m[s[0]>=0]))
  for use in [idx,(1<<42)-1-idx]:
   if use in seen:continue
   seen.add(use)
   if bin(use).count('1')<14:continue
   for k,vals in enumerate(d):
    for (t,h),pts in vals:
     x=charseq(pts,use)
     if not x or len(x.strip('_'))<6:continue
     for w in [x,x[::-1]]:
      L.setdefault(w,(tag,k,t,h,use))
 return L
if __name__=='__main__':
 from phrase import build,score
 build()
 L=parses()
 for k in [0,1,2,3]:
  print('type',k)
  d={s:v for s,v in L.items() if v[1]==k}
  for t in terms+['CALENDAR','DECEMBER','OLDYEAR']:
   if len(t)<4:continue
   g=[w for w in d if t in w.replace('_','')]
   if g:print(t,len(g),g[:3])
  print(sorted([(score(s.replace('_','')),s,v) for s,v in d.items() if len(s.replace('_',''))>=8],reverse=True)[:3])

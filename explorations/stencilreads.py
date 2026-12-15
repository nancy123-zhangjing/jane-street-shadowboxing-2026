from phrase import *
from images import crops
from itertools import *
def search(masks):
 vals={}
 stringScores={}
 for tag,a in masks:
  for tr in [0,1]:
   u,v=(T.T,a.T) if tr else (T,a)
   for pol in range(2):
    for rev in range(2):
     for flip in [tr,1-tr]:
      t=disp(u,v,flip,rev,True,pol)
      if '?' in t or sum(x.isalpha() for x in t)<7:continue
      for z in [t,t[::-1]]:
       if z in vals:continue
       s,w=score(z)
       vals[z]=(s,w,tag,tr,pol,rev,flip)
 print('feasible',len(vals))
 best=sorted([(s,t)+r[1:] for t,r in vals.items() for s in [r[0]]],reverse=True)
 return best
def getsets():
 for k in grids:yield from crops(k)
 for d in range(8):
  for keys in ['GBPO','GOPB','BGPO']:
   z=list(views(place(keys)))[d]
   for t in itertools.product(range(-5,6),repeat=2):
    yield keys+str(d)+'roll'+str(t),np.roll(z,t,(0,1))
   # rotate 6x5 rooms
   ps=[np.rot90(z,i)[:6,:5] for i in range(4)]
   for q in permutations(range(4)):
    for op in [0,1,2,3]:
     w=np.array(z)
     for i,p in enumerate(q):np.rot90(w,i)[:6,:5]=ps[p][::1-2*(op&1),::1-2*(op>>1)]
     yield keys+str(d)+str(q)+str(op),w
if __name__=='__main__':
 build()
 ans=search(getsets())
 with open('work/stencilreads.txt','w') as f:
  for a in ans:print(*a,file=f)
 print(*ans[:5],sep='\n')

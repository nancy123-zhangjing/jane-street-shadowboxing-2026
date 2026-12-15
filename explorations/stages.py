from pairs import *
from tilt import turns
def masks():
 by={}
 for j,(r,c,h,w) in enumerate(rooms):
  mask=R[r:r+h,c:c+w]
  by['GBPO'[j]]=(np.s_[r:r+h,c:c+w],[mask,1-mask,0,1])
 for ms in product(range(4),repeat=4):
  z=R.copy()
  for k,m in zip('BGPO',ms):
   sl,opts=by[k];z[sl]=opts[m]
  yield ms,z
def search():
 out=defaultdict(list)
 for ms,m in masks():
  for a,b,c,v in product(range(4),range(2),range(2),range(2)):
   z=m.copy()
   z[5,5]=b
   s=disp(np.rot90(T,a),np.rot90(z,a),c,v,punc=False)
   if '?' in s:continue
   out[s].append((ms,a,b,c,v))
 for word in terms:
  if len(word)<4:continue
  hits=[q for q in out if word in q.replace('_','')]
  if hits:print(word,len(hits),hits[:6])
if __name__=='__main__':search()

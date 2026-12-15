from reveal import *
from itertools import permutations,product
from phrase import score,build
def apply(layers,base=T):
 hidden=np.ones((11,11),int)
 frames=[]
 for a in layers:
  opensto=hidden&(a==0)
  frames.append(1-opensto)
  hidden=hidden&a
 return frames
def frame(u,i=0):
 return [disp(T,u),disp(T.T,u.T,1)[::-1],disp(T,u,0,1)[::-1],disp(T.T,u.T,1,1)]
def rot(a,angles):return [np.rot90(a,j) for j in angles]
if __name__=='__main__':
 build()
 for angles in [[0,1,2,3],[0,-1,-2,-3],[0,2,1,3],[0,2,3,1]]:
  masks=apply(rot(R,angles))
  print(angles)
  for i,u in enumerate(masks):print(' '.join(frame(u)),Counter(T[u==0]))

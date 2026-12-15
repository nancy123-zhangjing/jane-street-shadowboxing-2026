from puzzle import *
from relation import views
from itertools import product
import numpy as np
def bits(x):
 return sum(1<<i for i,t in enumerate(x.ravel()) if t)
def put(f,x,tag=""):
 c=bits(x); print(c>>64,c&((1<<64)-1),tag,file=f)
def crops(k):
 a=np.array([list(s) for s in grids[k]])=='#'
 d=len(a)-11
 for v,t in enumerate(views(a)):
  for i,j in product(range(d+1),repeat=2):yield f'{k}{v}{i}{j}',t[i:i+11,j:j+11]
def make():
 g=np.array(GRID_RAW)
 dct={'marked':g!='.','marks':np.isin(g,list(SYMBOLS)),'ink':np.isin(g,list('—|■')),'lines':np.isin(g,list('—|')),'h':np.isin(g,list('—■')),'v':np.isin(g,list('|■')),'numbers':np.char.isdigit(g),'punct':np.isin(g,list(PUNCT))}
 for sym,k in zip('•—|■','dhvs'):dct['is'+k]=g==sym
 with open('work/views.txt','w') as f:
  print(len(dct),file=f)
  for tag,x in dct.items():put(f,x,tag)
  for k in grids:
   q={}
   for tag,x in crops(k):q.setdefault(bits(x),(x,tag))
   print(len(q),file=f)
   for x,tag in q.values():put(f,x,tag)
if __name__=='__main__':make()

from reveal import *
from collections import defaultdict
from itertools import product
from pairs import terms
def turns(a,k):
 q=np.rot90(a,k)
 if k%2:q=np.where(q=='|','—',np.where(q=='—','|',q))
 return q
def tilt(q,r,ax,mv,obs,lift):
 q=turns(q,ax)
 r=np.rot90(r,ax)
 y=q.copy()
 for i in range(11):
  old=0;add=0
  for j in range(11):
   k=(i,j)
   if q[k] in SYMBOLS:
    if mv<2 and r[k]!=mv:old=j+1;continue
    if lift:old=max(old,j-lift)
    y[k]='.'
    y[i,old]=q[k];old+=1
   elif (obs&1 and r[k]) or (obs&2 and not r[k]) or (obs&4 and q[k] in PUNCT) or (obs&8 and q[k].isdigit()):old=j+1
   if obs&16 and j==4+int(i>=6):old=j+1
 return turns(y,-ax)
def readers(q):
 for k in range(4):
  y=turns(q,k)
  for z in range(2):
   for m in [np.rot90(R,k),np.zeros_like(R),np.ones_like(R)-np.rot90(R,k)]:
    for rev in [0,1]:
     x=disp(y,m,z,rev,punc=False)
     if '?' not in x:yield k,z,rev,x
def run():
 from phrase import build,score
 build()
 outs={}
 for c in range(5):
  q=T if c==0 else np.where(R==(c-1)%2,T,'.') if c<3 else np.where((R==1)|(np.indices(R.shape)[0]>=9),T,'.') if c==3 else np.where((R==0)&(np.indices(R.shape)[0]<9),T,'.')
  for mv,obs,lift in product(range(3) if c==0 else [2],[0,1,2,4,8,12,13,14,16,17,18,28,29,30],[0,1,2,3,4,5]):
   for ax in range(4):
    s=q
    for it in range(4):
     s=tilt(s,R,(ax+it)%4,mv,obs,lift)
     for k,z,rev,x in readers(s):
      if x not in outs and len(x.replace('_',''))>=5:outs[x]=(c,mv,obs,lift,ax,it,k,z,rev)
 print(len(outs))
 vals={x:score(x) for x in outs}
 for t in terms:
  if len(t)<4:continue
  m=sorted([x for x in outs if t in x.replace('_','')],key=vals.get,reverse=True)
  if m:print(t,len(m),[(x,outs[x]) for x in m[:2]])
 print(*sorted([(vals[x],x,outs[x]) for x in outs if len(x.replace('_',''))>=8],reverse=True)[:10],sep='\n')
if __name__=='__main__':run()

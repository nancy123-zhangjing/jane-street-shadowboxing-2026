from reveal import *
import math
def generate(L=10000):
 rng=np.random.default_rng(1)
 words=np.zeros((L,11,11),bool)
 available=np.isin(T,list(SYMBOLS)+['.'])
 for x,t,e in [(T,R,False),(T.T,R.T,True)]:
  m=words.transpose(0,2,1) if e else words
  for j,(v,y) in enumerate(zip(x,t)):
   active=np.where((y==e)&np.isin(v,['.']+list(SYMBOLS)))[0]
   n=((y==e)&np.isin(v,list(SYMBOLS))).sum()
   q=rng.random((L,len(active))).argsort(axis=1)[:,:n]
   m[np.arange(L)[:,None],j,active[q]]=True
 words[0]=np.isin(T,list(SYMBOLS))
 return words
def stats(a):
 for f in [a,a&(R==1),a&(R==0),a|np.isin(T,list(PUNCT)+list(str(u) for u in NUMBERS.values()))]:
  stats={}
  p=f.transpose(0,2,1)
  for i in range(4):
   k=np.rot90(f,i,axes=(1,2))
   if i>0:stats['rot'+str(i)]=(k&f).sum((1,2))
   stats['ref'+str(i)]=(k&p).sum((1,2))
  stats['diag']=np.trace(f,axis1=1,axis2=2)
  stats['anti']=np.trace(f[:,:,::-1],axis1=1,axis2=2)
  stats['center']=f[:,:,5].sum(1)
  stats['total']=np.stack([f[:,r:r+h,c:c+w].sum((1,2)) for r,c,h,w in rooms]).std(0)
  for k,v in stats.items():
   print(k,v[0],round(v.mean(),3),round(min((v<=v[0]).mean(),(v>=v[0]).mean()),5))
  print()
if __name__=='__main__':stats(generate(100000))

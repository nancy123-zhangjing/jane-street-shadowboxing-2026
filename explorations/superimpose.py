from reveal import *
from tilt import turns
from pairs import terms
from itertools import product
def stencils():
 for dk in range(8):
  x=list(views(T))[dk];y=list(views(R))[dk]
  for fl in [0,1]:
   for h in [0,1,2]:
    if h!=2:z=np.where(y==h,x,'.')
    else:z=x
    z=np.where(z=='—','|',np.where(z=='|','—',z)) if fl else z
    yield (dk,fl,h),z
def main():
 from phrase import score,build
 build();seen={}
 def seq(a):
  return np.isin(a,list(SYMBOLS))
 for g in [0,1,2]:
  a=T if g==2 else np.where(R==g,T,'.')
  for key,b in stencils():
   if key[0]==0:continue
   for i,ma in enumerate([R,list(views(R))[key[0]],np.zeros_like(R)]):
    for v in [0,1]:
     if i==2 and v:continue
     for m in range(8):
      if m==0:s=np.where(seq(a),a,b)
      if m==1:s=np.where(seq(b),b,a)
      if m==2:s=np.where(seq(a)&seq(b),a,'.')
      if m==3:s=np.where(seq(a)&(~seq(b)),a,'.')
      if m==4:s=np.where(seq(a)&seq(b),'.',np.where(seq(a),a,b))
      if m==5:s=np.where(a==b,a,'.')
      if m==6:s=np.where(a!=b,np.where(seq(a),a,b),'.')
      if m==7:s=np.where(a!=b,np.where(seq(b),b,a),'.')
      s=np.where(ma==v,s,'.')
      for k in range(4):
       U=np.rot90(s,k)
       for f,rev in product([0,1],repeat=2):
        w=disp(U,R*0,f,rev,False)
        if w in seen or '?' in w or len(w.replace('_',''))<5:continue
        seen[w]=(g,key,i,v,m,k,f,rev)
 print(len(seen))
 for t in terms:
  if len(t)<4:continue
  vals=[w for w in seen if t in w.replace('_','')]
  if vals:print(t,len(vals),vals[:3])
 print(*sorted([(score(w.replace('_','')),w,seen[w]) for w in seen if len(w.replace('_',''))>=7],reverse=True)[:6],sep='\n')
if __name__=='__main__':main()

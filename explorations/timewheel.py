from rings import *
from pairs import terms

def turns():
 D={}
 for a in range(8):
  for b in range(-10,11):D[tuple((a*j+b)%(8*j) for j in range(1,6))]=('linear',a,b)
 for t in range(240):D[tuple(t%(8*j) for j in range(1,6))]=('one',t)
 for t in range(120):D[tuple(round(j*t/15)%(8*j) for j in range(1,6))]=('clock',t)
 return D
def run():
 build();seen={}
 for cls in range(5):
  z=T if cls in (0,4) else np.where((R==cls-1) if cls<3 else (R==1)|(np.indices(R.shape)[0]==10),T,'.')
  for d,detail in turns().items():
   a=turn(z,d)
   if cls==4:
    q=turn(R,d)
    a=np.where(q,np.where(a=='—','|',np.where(a=='|','—',a)),a)
   for k in range(4):
    u=np.rot90(a,k);w=np.rot90(R,k)
    for t in [w,1-w,np.zeros_like(R)]:
     for fl,rv in product([0,1],repeat=2):
      word=disp(u,t,fl,rv,punc=False)
      if '?' in word or any(i.isdigit() for i in word):continue
      if len(word.replace('_',''))<6:continue
      seen.setdefault(word,(cls,detail,k,int(t.sum()),fl,rv))
 print(len(seen))
 for s in terms:
  if len(s)<4:continue
  vals=sorted([w for w in seen if s in w.replace('_','')],key=score,reverse=True)
  if vals:print(s,len(vals),vals[:5],seen[vals[0]])
 print(*sorted([(score(k),k,v) for k,v in seen.items() if len(k.replace('_',''))>=8],reverse=True)[:10],sep='\n')
if __name__=='__main__':run()

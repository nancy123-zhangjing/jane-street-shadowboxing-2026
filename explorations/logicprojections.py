from reveal import *
import sys
def boolmaps(a):
 s=np.array([a,np.rot90(a),np.rot90(a,2),np.rot90(a,3)])
 f=(s*[8,4,2,1] if False else np.tensordot([8,4,2,1],s,axes=1))
 m=0
 for key in range(65536):
  yield ((key>>f)&1)
def filters():
 for key in ['GBPO']:
  y=place(key)
  for u,t in enumerate(boolmaps(y)):
   yield u,t
def analyze():
 from phrase import build,score
 build()
 ans={}; special={}
 for u,t in filters():
  for a,x in [(0,disp(T,t)),(1,disp(T.T,t.T,1)[::-1]),(2,disp(T.T,t.T,1)),(3,disp(T.T,t.T,1,1)),(4,disp(T,t,0,1)[::-1])]:
   if x in ans or '?' in x or any(t.isdigit() for t in x):continue
   if any(q in x for q in ['THENEW','GOOD-','-BYE,','TWENT','HELLO','WORL','HAPPY','YEAR','WELCO']):special[x]=u,a
   if sum(t.isalpha() for t in x)<7:continue
   ans[x]=(score(x),u,a)
 print(len(ans),len(special))
 for a in range(5):print(a,[x for x,(_,b) in special.items() if b==a][:15])
 print(*sorted([(t,k,v,b) for k,(t,v,b) in ans.items()],reverse=True)[:10],sep='\n')
if __name__=='__main__':analyze()

from freeassign import *
from phrase import build,score
def search():
 sx=bits()
 # superimpose mask stencils, combining horizontal / vertical signals at intersections
 pref={};res={}
 for k in range(1,8):
  y=list(views(R))[k]
  for j,s in enumerate(sx):
   for l,t in enumerate(sx):
    z=list(views(t))[k]
    for a,b in product([0,1,2],repeat=2):
     u=np.where((R==a)|(a==2),s,-1)
     v=np.where((y==b)|(b==2),z,-1)
     for op in range(4):
      q=[u^v,u|v,u&v,1-(u^v)][op]
      q=np.where(u<0,v,np.where(v<0,u,q))
      for n,g in enumerate([q,np.where(R,q,-1),np.where(y,q,-1),np.where(R,-1,q),np.where(y,-1,q),np.where(R==y,-1,q),np.where(R==y,q,-1)]):
       if not 15<=(g>=0).sum()<=34:continue
       key=g.tobytes()
       if key in pref:continue
       pref[key]=None
       for p,m in enumerate([g,g.T]):
        if max((m>=0).sum(1))>4:continue
        for d in [1,-1]:
         text=''.join(decode.get(''.join('.-'[x]for x in line if x>=0),'?' if max(line)>=0 else '_') for line in m[:,::d])
         if '?' in text or len(text.replace('_',''))<6:continue
         for w in [text,text[::-1]]:
          res.setdefault(w,(k,j,l,a,b,op,n,p,d))
 print(len(pref),len(res))
 return res
if __name__=='__main__':
 build();ans=search()
 for t in terms+['CALENDAR','DECEMBER','OLDYEAR']:
  if len(t)<4:continue
  g=[w for w in ans if t in w.replace('_','')]
  if g:print(t,len(g),sorted(g,key=lambda t:score(t.replace('_','')),reverse=True)[:3])
 print(sorted([(score(s.replace('_','')),s,v) for s,v in ans.items() if len(s.replace('_',''))>=8],reverse=True)[:5])

from affines import *
import math
def wheel(sub,n,r,c,phase=0):
 a={}
 for i,j,x in sub:
  theta=math.atan2(j-c,r-i)
  d=((i-r)**2+(j-c)**2)**.5
  idx=int(np.floor(n*(theta/(2*np.pi))+phase))%n
  a.setdefault(idx,[]).append((i,j,x,d,theta))
 return [a.get(j,[]) for j in range(n)]
def go(g):
 for rev in [1,-1]:
  for mode in range(6):
   for q in range(3):
    word=[]
    for i,l in enumerate(g):
     u=sorted(l,key=lambda x:x[3-q],reverse=rev==-1)
     t=''
     for r,c,x,dist,ang in u:
      kind=[0,1,abs(math.sin(ang))>.707106781,abs(math.cos(ang))>.707106781,(i//(len(g)/4))%2,1-((i//(len(g)/4))%2)][mode]
      t+='.' if x in ('•—' if kind else '•|') else '-'
     if t and t not in decode:break
     word.append(decode.get(t,'_'))
    else:yield ''.join(word),rev,mode,q
def main():
 build()
 for name,sub in list(sets())[:2]:
  ans={}
  for i,j in product([4.5,5,5.5],repeat=2):
   angles=[math.atan2(x-j,i-y)/(2*math.pi) for y,x,s in sub]
   for n in [8,9,10,11,12,16]:
    phases={round((-x*n)%1+1e-6,8) for x in angles}
    for p in phases:
     g=wheel(sub,n,i,j,p)
     for term,rev,mode,q in go(g):
      if any(x.isdigit() for x in term):continue
      for z in [term,term[::-1]]:
       r=z.strip('_')
       key=min(z[k:]+z[:k] for k in range(len(z)))
       if key in ans:continue
       hits=[]
       for k in range(len(z)):
        val=z[k:]+z[:k];s,t=score(val)
        hits.append((s,val,t))
       ans[key]=max(hits)+(i,j,p,rev,mode,q)
  print(name,len(ans));print(*sorted(ans.values(),reverse=True)[:5],sep='\n')
  print([v for v in ans.values() if any(x in v[1].replace('_','') for x in ['YEAR','TWEN','HAPPY','JANE','SIX','NEW','GOOD'])][:3])
if __name__=='__main__':main()

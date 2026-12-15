from freeassign import *
import math
def build(src,trans1=(0,1,1),trans2=(0,1,1)):
 D=[]
 for r,c in zip(*np.where(src>=0)):
    p,d1,d2=trans1 if R[r,c] else trans2
    u,v=(c,r) if p else (r,c)
    D.append((int(u if d1==1 else 10-u), int(v if d2==1 else 10-v),'.-'[src[r,c]],int(R[r,c])))
 return D
def edges(D,a=0,b=0):
 m={}
 for j in range(2):
  for i in range(11):
    e=defaultdict(list)
    q=[(n,x) for n,x in enumerate(D) if x[j]==i]
    q.sort(key=lambda x:(x[1][1-j],x[1][3]*b) if not a else (x[1][3]*a,x[1][1-j]))
    k=sum((1<<n)for n,x in q)
    for v in range(min(len(q),5)+1):
     for pts in itertools.combinations(q,v):
      u=''.join(x[2]for n,x in pts)
      if u not in decode and u:continue
      h=sum(1<<n for n,x in pts)
      for d,c in enumerate([u,u[::-1]]):
       if c not in decode and c:continue
       e[d,decode.get(c,'_')].append((h,k^h)if not j else(k^h,h))
    m[j,i]=e
 return m
def arrays_order(allowshift=False):
 for v,d,z,rev in product(range(2),[1,-1],[1,-1],range(4)):
  q=[(v,i,rev&1)for i in range(11)[::d]]+[(1-v,i,rev>>1)for i in range(11)[::z]]
  yield q
def can(A,txt,limit=2):
 answers=[]
 def step(x,i,start,end):
  if len(answers)>=limit:return
  if x==len(A):
   if i==len(txt):answers.append((start,end))
   return
  for new in [0,1]:
   if new and i>=len(txt) or (not new and len(A)-x==len(txt)-i):continue
   for l,r in A[x].get(txt[i] if new else '_',[]):
    if not start&r and not end&l:step(x+1,i+new,start|l,end|r)
 step(0,0,0,0)
 return answers
def search(D,txts,case=0,b=0):
 m=edges(D,case,b)
 for q in arrays_order():
  a=[{t:g for (d,t),g in m[k,i].items()if d==rev} for k,i,rev in q]
  for txt in txts:
   for s,e in can(a,txt):
    yield txt,(q[0],q[1],q[11],q[12]),s,e
def patterns():
 for t in ['2026ANDINWITH','2026LIGHTUP','TWENTYSIXHELLOTO','OLDYEARSTARTOFF','DEAR2026BEGIN','CALENDARTIMETOSTART','PUZZLESNOWFOR','MORSESAYHELLOTO','OLDWORLDANDENTER']:
  code=''.join(marks[x] for x in t)
  assert len(code)==41 and code.count('-')==19
  yield t
def testsets():
 u=bits()[0]
 for name,at in [('YEA',[]),('',[(1,5),(1,6),(1,7)]),('Y',[(1,6),(1,7)]),('EA',[(1,5)])]:
  for j in [0,1,2,3]:
   k=[10,9,8,7][j]
   src=np.where(((R==1)&np.isin(np.indices(R.shape)[1],[c for v,c in at])), -1,u)
   # ext holds the stacked copies of c7..9
   p=[(r,c,'.-'[v in '|■'],1)for (r,c),v in SYM_CELLS.items()if R[r,c] and 7<=c<k]
   pref=['','R','RT','RTA'][j]
   txts=[]
   for t in patterns():
    h=''.join(marks[x]for x in t)
    v=''.join(marks[x]for x in pref)
    if not h.endswith(v):continue
    if v:
     h=h[:-len(v)];s=''
     while t and h.startswith(''.join(marks[x]for x in t))==False:t=t[:-1]
     if h!=''.join(marks[x]for x in t):continue
    for w in (t+name,name+t):
     if len(w)<=22:txts.append(w)
   if txts:yield name,j,src,p,txts
if __name__=='__main__':
 for name,j,src,p,txts in testsets():
  print(name,j,txts)
  for t in product(range(2),[1,-1],[1,-1]):
   D=build(src,t)+p
   for a,b in [(0,1),(0,-1),(1,1),(-1,1)]:
    for res in search(D,txts,a,b):
     print(name,j,t,a,b,res,flush=True)

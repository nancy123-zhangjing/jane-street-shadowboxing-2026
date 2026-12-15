from partitions import *
import json,numpy as np,os
def options(id):
 f='work/room'+str(id)+'.json'
 if not os.path.isfile(f):
  with open(f,'w') as t:json.dump([sum(1<<j for j in q) for q in (tr_room() if id==1 else enumerate_room(id))],t)
 x=np.array(json.load(open(f)))
 x=((x[:,None]>>np.arange(30))%2).astype('int16')
 return np.concatenate([x,1-x])
def features(x,i,w):
 rows=30//w; r,c=divmod(i,w);z=x.reshape(-1,rows,w)
 y=z[:,r,c]; uni=np.ones_like(y)
 def rays(dr,dc):
  a=[];u=r+dr;v=c+dc
  while 0<=u<rows and 0<=v<w:
   a.append(z[:,u,v]);u+=dr;v+=dc
  if a:return np.stack(a,axis=1)
  else:return np.zeros((len(y),0),dtype=x.dtype)
 for p,(dr,dc) in enumerate([(0,1),(1,0),(1,1),(1,-1)]):
  a=rays(dr,dc);b=rays(-dr,-dc)
  for pol,j in [('1',1),('0',0),('=',y[:,None]),('!',1-y[:,None])]:
   T=(a==j).astype('int16');S=(b==j).astype('int16')
   def co(s):return np.cumprod(s,axis=1).sum(1).astype('int16')
   def near(s):return s[:,0] if s.shape[1] else 0*uni
   def far(s):return s[:,-1] if s.shape[1] else 0*uni
   def blocks(s):return near(s)+(np.diff(s,axis=1)>0).sum(1)
   for key,u,v in [('run',co(T),co(S)),('count',T.sum(1),S.sum(1)),('adj',near(T),near(S)),('end',far(T),far(S)),('blocks',blocks(T),blocks(S)),('toend',co(T)==T.shape[1],co(S)==S.shape[1])]:
    u,v=u.astype('int16'),v.astype('int16')
    for f,k in [('sum',u+v),('max',np.maximum(u,v)),('min',np.minimum(u,v)),('prod',(u+1)*(v+1)),('dif',abs(u-v)),('eq',(u==v).astype('int16')),('plus',u),('minus',v),('xor',(u+v)%2)]:
     yield p,pol+key+f,k
def profile(room,do_diag=False):
 w,s,adj=panel(room);x=options(room)
 C=[i for i,z in enumerate(s) if z in SYMBOLS]
 given=np.array(['•—|■'.index(s[i]) for i in C])
 A=x[:,C]
 def match(key,code):
  m=np.ones(len(code),bool)
  for i in set(given):
   y=code[:,given==i]; m&=(y==y[:,0:1]).all(1)
  if not m.any():return
  a=code[m][:,[np.where(given==i)[0][0] for i in range(4)]]
  a=((a[:,0]*16+a[:,1])*16+a[:,2])*16+a[:,3]
  for v,n in zip(*np.unique(a,return_counts=True)):
   codeword='%04x'%int(v)
   if len(set(codeword))==4:out[key+'-'+codeword]=int(n)
 out={}
 for d in range(0,4 if do_diag else 2,2):
  gen=[(t for t in features(x,i,w) if t[0] in [d,d+1]) for i in C]
  prev={}
  for block in zip(*gen):
   o,f=block[0][:2]
   h=np.stack([b[2] for b in block],axis=1)
   if o==d:
    prev[f]=h;continue
   u,v=prev.pop(f),h
   t=str(d)+f
   gt=(u>v).astype('int16')+2*(u<v)
   match(t+'cmp',gt+A*4)
   match(t+'cmp0',gt+4*((u==0)&(v==0)))
   match(t+'cmp1',gt+4*((u==1)&(v==1)))
   for k in [0,1,2]:
    b=(u>k).astype('int16')+2*(v>k)
    match(t+'gt'+str(k),b)
    match(t+'own'+str(k),b+4*A)
 print(room,len(out),flush=True)
 return Counter(out)
if __name__=='__main__':
 out=[profile(i,True) for i in [2,0,1]]
 print('common',out[0]&out[1]&out[2])

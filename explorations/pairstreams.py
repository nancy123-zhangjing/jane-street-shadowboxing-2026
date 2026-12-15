from reveal import *
from collections import defaultdict
from itertools import product
def halves():
 for idx,(i,j,h,w) in enumerate(rooms):
  a=T[i:i+h,j:j+w]
  b=R[i:i+h,j:j+w]
  for k in range(4):
   q,r=np.rot90(a,k),np.rot90(b,k)
   for shade,axis in product(range(2),range(2)):
    data=[''.join('.-'[x in ('—■','|■')[axis]] for x,t in zip(m,n)if x in SYMBOLS and t==shade)for m,n in zip(q,r)]
    for d,t in product([0,1],[0,1]):
     yield ('GBPO'[idx]+str(k)+'wb'[shade]+'hv'[axis]+str(d)+str(t)),tuple(v[::1-2*t]for v in data[::1-2*d])
def candidates():
 D={}
 for s,g in halves():
  D.setdefault(g,s)
 print(len(D))
 for q,s in D.items():
  for r,t in D.items():
   if s[0]==t[0]:continue
   for n in range(-1,2):
    A=['']*7
    for i,z in enumerate(q):A[i]+=''+z
    for i,z in enumerate(r):A[(i+n)%7]+=z
    text=''.join(decode.get(v,'?'if v else '_')for v in A)
    if '?'not in text:yield text,s,t,n
if __name__=='__main__':
 D=defaultdict(list)
 for text,*k in candidates():D[text].append(k)
 print(len(D))
 for t in ['GOOD','BYE','YEAR','START','TWENTY','TWEN','HELLO','WELCO','HAPPY','THENEW','THEOLD','HE NEW','NEXT','AGAIN','INWITH','WITH','CALEN','CHIPS','SOLVE','MORSE','IGHT','THIS','NEWY','WEAR','TIME','RING','LATER','UNTIL','FRIEN','BOXIN','DEAR','FARE','NIGHT','MONTH','OLDY','PUZZ','ANOTH','ONCE','FATHER','YEA','RTA','RING','BACK','FORE','LAST','FIRST','WHEN','CRUEL','WORLD','DAYS','COME','DECE','SOON','EARS','HERE','GONE','JANE','EVER']:
  u=[(s,D[s][0]) for s in D if t in s.replace('_','')]
  if u:print(t,len(u),u[:3])

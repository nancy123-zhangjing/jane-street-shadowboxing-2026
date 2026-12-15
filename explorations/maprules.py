from pairs import *
chars='•|—■'
def analyze():
 L=[]
 for ax in [0,1]:
  rows=[]
  for i in range(11):
   r=[]
   for j in range(11):
    p=(j,i) if ax else (i,j)
    if T[p] in SYMBOLS:r.append(chars.index(T[p])+int(R[p])*4)
   rows.append(r)
  for key in product(('','.','-'),repeat=8):
   if not ('.' in key and '-' in key):continue
   for d in [1,-1]:
    s=''.join(decode.get(u,'?' if u else '_') for u in (''.join(key[j] for j in r[::d]) for r in rows))
    if '?' in s or any(x.isdigit() for x in s):continue
    for x in [s,s[::-1]]:
     L.append((x,ax, d, ''.join(x or '_' for x in key)))
 return L
if __name__=='__main__':
 from phrase import build,score
 build()
 L=analyze()
 w={}
 for q,ax,d,key in L:
  if q in w:continue
  w[q]=(ax,d,key)
 for t in terms:
  if len(t)<4:continue
  ans=[(q,u) for q,u in w.items() if t in q]
  if ans:print(t,len(ans),ans[:6])
 best=sorted([(score(q),q,u) for q,u in w.items() if len(q.replace('_',''))>=8],reverse=True)
 print(*best[:10],sep='\n')

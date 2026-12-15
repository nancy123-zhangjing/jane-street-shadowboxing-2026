from pack import *
import re
from morse import *
from collections import Counter
def analyze(n):
 m=R.copy()
 if n==21:m[10]=1
 words=[]
 for l in open('work/words.txt'):
  w,s=l.split(); w=w.upper()
  if not re.fullmatch('[A-Z]+',w):continue
  if len(encode(w,''))==n:
   words.append((w,float(s)))
  if n==18 and w[-1]=='R' and len(encode(w,''))==21:
   words.append((w[:-1],float(s)))
 words=sorted(words,key=lambda x:-x[1])
 print(n,len(words),flush=True)
 hits=[]
 for w,s in words[:25000]:
  t=encode(w,'')
  if t.count('-')!=9+int(n==21) and t.count('-')!=7+int(n==21):continue
  # test hardest first
  if any(not parts(u,[marks[c] for c in w]) for u in list(pieces(m))[2:3]):continue
  fits=fits2(w,m)
  if fits:hits.append((w,len(fits),fits[0],s))
 print(n,len(hits),flush=True)
 for q in hits[:20]:print(q,flush=True)
if __name__=='__main__':analyze(18);analyze(21)

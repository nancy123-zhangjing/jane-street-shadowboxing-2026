"""Look for unambiguous Morse in the four panels read as a band."""
import numpy as np, itertools, re
from puzzle import *
from morse import *
from collections import Counter, defaultdict
from sparse import wordlist
def bands():
 a=np.array(GRID_RAW)
 for transpose in [0,1]:
  for orient in [0,1]:
   b=[np.rot90(a,i)[:6,:5].copy() for i in range(4)]
   if orient:
    for j in [1,3]:
     b[j]=np.where(b[j]=='—','|',np.where(b[j]=='|','—',b[j]))
   for t in range(4):
    if transpose:s=[p.T for p in b]
    else:s=b
    for direct in [1,-1]:
     v=np.hstack([s[(direct*i+t)%4] for i in range(4)])
     for fl in [0,1]:
      for ud in [0,1]:
       x=(v[:,::-1] if fl else v)
       if ud:x=x[::-1]
       yield (transpose,orient,t,direct,fl,ud),x
def sequences():
 seen=set()
 for name,v in bands():
  for m,y in enumerate([v,v.T]):
   for snake in [0,1]:
    z=y.copy()
    if snake:z[1::2]=z[1::2,::-1]
    c=''.join(t for t in z.ravel() if t in SYMBOLS or t in PUNCT)
    if c in seen:continue
    seen.add(c)
    if not c.endswith('P'):continue
    yield name+(m,snake),c
def get_decoders():
 for p in itertools.permutations('ab /'):
  yield ''.join(p),str.maketrans('•—|■',''.join(p))
def read(data,tab,strict=True):
 raw=data.translate(tab);ans=''
 for segment in re.split('([-,P])',raw):
  if segment in ['-',',','P']:
   ans+=segment;continue
  if not segment: continue
  if strict and (segment.strip(' /')!=segment or re.search('[ /]{2}',segment)):return
  words=[]
  for w in segment.strip(' /').split('/'):
   if not w:continue
   letters=[decode.get(t.replace('a','.').replace('b','-'),'') for t in w.split()]
   if '' in letters:return
   words.append(''.join(letters))
  if not words:return
  ans+=' '.join(words)
 return ans[:-1].lower()+'.'
if __name__=='__main__':
 words=dict(wordlist(180000));scores=[]
 for name,seq in sequences():
  for m,t in get_decoders():
   x=read(seq,t,False)
   if x:
    score=sum(words.get(w,-17) for w in re.split('[ ,-]',x[:-1]))
    scores.append((score,name,m,x,read(seq,t,True)!=None))
 print('soft matches',len(scores),'strict matches',sum(q[-1] for q in scores))
 print(*sorted(scores,reverse=True)[:5],sep='\n')

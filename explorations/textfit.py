"""Which common words agree with the four distinct printed states in a one-dimensional reading?"""
import itertools, re
from collections import defaultdict
import numpy as np
from morse import encode,timing
from sparse import paths,abc,wordlist
from puzzle import *
def seqs():
 for name,path in paths():
  s=''.join(SYM_CELLS[p] if p in SYM_CELLS else PUNCT_CELLS.get(p,'_') for p in path)
  if s[-1]!='P':continue
  yield name,re.split('[,-]',s[:-1])
def table(lex,kind='timing',depth=80):
 words=defaultdict(list)
 for w,score in lex:
  if kind=='timing':v=timing(w)
  elif kind=='compact':v=encode(w,'')
  elif kind=='morse':v=encode(w,'_')
  elif kind=='units':v=encode(w,'_').replace('-','ddd').replace('.','d')
  elif kind=='wide':v=encode(w,'__').replace('-','11').replace('.','1')
  elif kind=='2-1':v=encode(w,'_').replace('-','11').replace('.','1')
  elif kind=='2-1-2':v=timing(w).replace('111','11').replace('000','00')
  elif kind=='split':v=encode(w,'__').replace('-','- ').replace('.','. ').replace(' __','__').rstrip()
  if len(v)<=depth:words[len(v)].append((score,w,v))
 return words
def rels(segments,words,before,after):
 choices=defaultdict(list)
 for seg in segments:
  k=len(seg);ans=defaultdict(list)
  for j in before:
   for l in after:
    known=[(i-j,v) for i,v in enumerate(seg) if v in abc and j<=i<k-l]
    for score,w,t in words.get(k-j-l,[]):
     key={}
     for i,v in known:
      if key.setdefault(v,t[i])!=t[i]:break
     else:
      q=tuple(key.get(h,'?') for h in abc)
      ans[q].append((score,w,j,l))
  choices[seg]=ans
 return choices
def fits(mapping,results):
 fs=[]
 for pairs in results.values():
  opt=[x for q,choices in pairs.items() if all(b=='?' or b==v for b,v in zip(q,mapping)) for x in choices]
  if not opt:return
  fs.append(sorted(opt,reverse=True))
 return fs
if __name__=='__main__':
 lex=list(wordlist(180000))
 for kind,alphabet in [('timing','01'),('compact','.-'),('morse','.-_'),('units','d_'),('2-1','01'),('2-1-2','01'),('wide','01'),('split','.- _')]:
  words=table(lex,kind)
  for name,segs in seqs():
   if name not in ['row','col','snake','csnake']:continue
   data=rels(segs,words,range(5),range(5))
   for code in itertools.product(alphabet,repeat=4):
    if len(set(code))!=len(alphabet):continue
    hit=fits(code,data)
    if hit and sum(t[0][0] for t in hit)>-22:print(kind,name,''.join(code),[t[:1] for t in hit])

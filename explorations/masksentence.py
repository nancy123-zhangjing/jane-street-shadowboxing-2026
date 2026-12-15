from morse import *
from sparse import wordlist
from collections import defaultdict
from itertools import product
def pattern(w):
 return ''.join(str(len(marks[c])) for c in w.upper() if c.isalnum())
def fits(pat,lex,phrases=3):
 from functools import lru_cache
 @lru_cache(None)
 def f(t,x):
  if not t:return [(0,'')]
  if x==0:return []
  vals=[]
  for i in range(len(t),0,-1):
   ws=lex.get(t[:i],[])
   if not ws:continue
   for a,w in ws[:25]:
    for b,v in f(t[i:],x-1)[:70]:vals.append((a+b,w+' '+v))
  return sorted(vals,reverse=True)[:150]
 return f(pat,phrases)
if __name__=='__main__':
 lex=defaultdict(list)
 for w,s in wordlist(250000):
  lex[pattern(w)].append((s,w))
 for t in ['312141213','3121412133','1312141213','311141213','3121412131','3121412133','3121412133'[::-1],'312142213','312141323']:
  print(t,lex[t][:4],fits(t,lex)[:4])

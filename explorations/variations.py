from masksentence import *
from reveal import *
import itertools
def signals(T=T,vertical=True,rev=False):
 q=T.T if vertical else T
 for l in q:
  yield ''.join('.' if s in ('•—' if vertical else '•|') else '-' for s in (l[::-1] if rev else l) if s in SYMBOLS)
def allcodes(s):
 return {decode.get(''.join(x),'') for r in range(1,min(len(s),5)+1) for x in itertools.combinations(s,r)}-{''}
def search():
 lex=list(wordlist(150000))
 for rev in [0,1]:
  for start in [1,-1]:
   codes=list(map(allcodes,signals(rev=rev)))[::start]
   print('reverse',rev,start)
   for i in range(5):
    best=[w for w,s in lex if 6<=len(w)<=11-i and all(q.upper() in b for q,b in zip(w,codes[i:]))]
    print(i,best[:12])
if __name__=='__main__':search()

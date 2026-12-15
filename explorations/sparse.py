"""Can marks be read as Morse if only the letter boundaries require a key?"""
import itertools,re
from puzzle import *
from morse import encode
from wordfreq import top_n_list,zipf_frequency
from functools import lru_cache
abc='•—|■'
def wordlist(top=80000):
 for w in top_n_list('en',top):
  if re.fullmatch('[a-z]+',w) and (len(w)>1 or w in ['i','a']):
   yield w,zipf_frequency(w,'en')-9
def make_index(top=80000):
 ix={}
 for w,s in wordlist(top):
  key=encode(w,'')
  if key not in ix or ix[key][0]<s:ix[key]=(s,w)
 return ix
def word_score(t):
 if not t:return 0,''
 s,w=ix.get(t,(-2000,''))
 return s,w
@lru_cache(None)
def bestsplit(t):
 s,w=word_score(t)
 for i in range(1,len(t)):
  if t[i:] in ix:
   z,u=bestsplit(t[:i]);e,f=ix[t[i:]]
   if z+e>s:s,w=z+e,u+' '+f
 return s,w
def paths():
 rc=list(itertools.product(range(11),repeat=2))
 yield 'row',rc
 yield 'col',[(j,i) for i,j in rc]
 yield 'snake',[(i,j if i%2==0 else 10-j) for i,j in rc]
 yield 'csnake',[(j if i%2==0 else 10-j,i) for i,j in rc]
 yield 'diag0',sorted(rc,key=lambda p:(sum(p),p[0]))
 yield 'diag1',sorted(rc,key=lambda p:(sum(p),-p[0]))
 yield 'zig0',sorted(rc,key=lambda p:(sum(p),(-1)**sum(p)*p[0]))
 yield 'zig1',sorted(rc,key=lambda p:(sum(p),(-1)**sum(p)*p[1]))
 for a,b in [(0,1),(1,0)]:
  path=[];i=j=0
  for _ in range(121):
   path.append((i,j))
   if not (0<=i+a<11 and 0<=j+b<11) or (i+a,j+b) in path:
    if path[1]==(0,1):a,b=b,-a
    else:a,b=-b,a
   i+=a;j+=b
  yield 'out'+str(a),[(10-i,10-j) for i,j in path[::-1]] if False else [(10-i,10-j) for i,j in path][::-1]
def seq(path):
 return ''.join(GRID_RAW[i][j] for i,j in path if (i,j) in SYM_CELLS or (i,j) in PUNCT_CELLS)
def table(data):
 from itertools import product
 answers=[]
 for d1 in product('.-',repeat=4):
  if len(set(d1))<2:continue
  trans=str.maketrans(abc,''.join(d1))
  score=0;words=''
  for t in re.split('([P,-])',data):
   if t in ['-',',','P']:words+={'P':'.',',':', ','-':'-'}[t]
   else:
    z,u=bestsplit(t.translate(trans))
    score+=z
    words+=u
  answers.append((score,''.join(d1),words))
 return sorted(answers,reverse=True)
if __name__=='__main__':
 ix=make_index(120000)
 for name,path in paths():
  text=seq(path)
  print(name,text)
  print(*table(text)[:4])

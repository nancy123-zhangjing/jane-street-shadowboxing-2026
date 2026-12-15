from pin import *
from sparse import paths,abc,wordlist
from pathlib import Path
def variants():
 for keys in ['GBPO','GOPB']:
  for orient in ['0000','0400','0002','0004','0006','4000','0402','0404','0406','1000','0100','0101','0102','0103','0104','0105','0106','0107']:
   yield keys+orient,place(keys,dirs=orient)
def modes():
 yield from paths()
def make():
 with open('work/words.txt','w') as f:
  for w,score in wordlist(200000):print(w,score,file=f)
 with open('work/reads.txt','w') as f:
  for name,b in variants():
   for j,path in modes():
    chars=[]
    for p in path:
     q=T[p]
     if q in PUNCT:chars.append('.' if q=='P' else q)
     elif q.isdigit():chars.append('K')
     else:chars.append(chr(65+5*b[p]+(abc+'.').index(q)))
    print(name,j,''.join(chars),file=f)
if __name__=='__main__':make()

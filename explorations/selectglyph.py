from strips import *
from sparse import seq,paths
from early import variants
def run():
 d=dict(wordlist(250000));pool=[];n=0
 scr={}
 for line in open("work/filtered.txt"):
  m,kind,tag=line.strip().split()
  syms={k:v for i,(k,v) in enumerate(SYM_CELLS.items()) if int(m)>>i&1}
  vals=set(syms.values())
  for name,path in moves:
   data=''.join(syms.get(p,PUNCT_CELLS.get(p,'')) for p in path)
   if data in scr:continue
   scr[data]=tag
   for h,tab in dec:
    if any(c not in vals for c in "•—|■" if chr(tab[ord(c)]) in "ab"):continue
    if any(c in vals for c in "•—|■" if chr(tab[ord(c)])=="/"):continue
    z=read(data,tab,True)
    if not z: continue
    words=re.split('[-,]',z[:-1])
    if len(words)!=3 or any(len(w)<2 for w in words):continue
    n+=1
    score=sum(d.get(w,-13-len(w)) for w in words)
    pool.append((score,name,h,z,kind,tag,data))
 print(len(scr),n)
 print(*sorted(pool,reverse=True)[:8],sep='\n')
moves=list(paths());dec=list(get_decoders())
if __name__=='__main__':run()

from pin import *
def disp(T,R,flip=False,reverse=False,punc=True,pol=0,literal=True):
 vals=[];words=[]
 for a,b in zip(T,R):
  cur='';w=''
  def read(q):return decode.get(q,'?') if q else ''
  for s,t in zip(a[::-1] if reverse else a,b[::-1] if reverse else b):
   if t!=pol:continue
   if s in SYMBOLS:
    cur+='.' if s in ('•—' if flip else '•|') else '-'
   elif s in PUNCT and punc:
    if literal:w+=read(cur);cur=''
    w+='.' if s=='P' else s
  w+=read(cur)
  words.append(w or '_')
  vals.append(cur)
 return ''.join(words)
def xy(r):
 return ' '.join(disp(q,z,f,v) for q,z,f in [(T,r,0),(T.T,r.T,1)] for v in [0,1])
if __name__=='__main__':
 for k in ['GBPO','GOPB']:
  for d in range(8):
   y=place(k,dirs='000'+str(d))
   print(k,d,xy(y))
 print('rotation')
 for f in range(2):
  for d,t in enumerate(views(R)):print(f,d,xy(t^f))

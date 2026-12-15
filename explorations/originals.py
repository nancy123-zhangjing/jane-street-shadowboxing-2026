from reveal import *
from PIL import Image
def extract(path,w,h,margin):
 a=np.asarray(Image.open('work/'+path+'.png').convert('RGB')).astype(float)
 yy,xx,ch=a.shape
 def coords(b,n):
  return [slice(int(margin+(i+.15)*(b-2*margin)/n),int(margin+(i+.85)*(b-2*margin)/n)) for i in range(n)]
 def cls(s):return int(np.mean(np.min(s,axis=2)<242)>.50)
 return np.asarray([[cls(a[i,j]) for j in coords(xx,w)] for i in coords(yy,h)])
old=dict(B=extract('20181001_spiral_ans',14,14,4),G=extract('2021-07-01-its-symmetric-2-solution',13,13,5),P=extract('choco-banana-solutionsmall',20,12,3),O=extract('shut-the-box-solsmall',20,20,10))
if __name__=='__main__':
 for k,m in old.items():
  print(k,m.sum(),m.shape[1]-m.sum(1))
  for r in m:print(''.join('#' if x else '.' for x in r))
 A=place(arr=old)
 print('old masks')
 pretty(np.where(A,'#','.'))
 for a in [A,A^R,A*R,A|R,(1-A)*R,A*(1-R),R]:
  for b in [a,1-a]:print(xy(b))

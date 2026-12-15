"""Verify and show the two orthogonal readings of the central frame."""
from pin import *
from reveal import disp
def audit():
 green_values=make("G",get("G"))
 pink_values=make("P",get("P"))
 for p,v in NUMBERS.items():
  r,c=p
  if r<6 and c<5:assert green_values[7+r,8+c]==v
  if r>=6 and c<6:assert pink_values[r-6,c+6]==v
 assert all(R[p]==1 for p in NUMBERS)
 assert all(R[p]==0 for p in PUNCT_CELLS)
 assert disp(T,R)=='GOOD-BYE,_R.'
 assert disp(T.T,R.T,1,pol=1)[::-1]=='_RTATHENEW_'
def read(vertical=False):
 for i in range(11):
  coord=[(j,i) if vertical else (i,j) for j in range(11)]
  xy=[p for p in coord if bool(R[p])==vertical and T[p] in SYMBOLS|PUNCT]
  glyphs=''.join(T[p] for p in xy if T[p] in SYMBOLS)
  code=''.join('.' if x in ('•—' if vertical else '•|') else '-' for x in glyphs)
  punct=''.join('.' if T[p]=='P' else T[p] for p in xy if T[p] in PUNCT)
  yield i,glyphs,code,decode.get(code,'')+punct,xy
def visual(path='notes/projections.png'):
 from draw import draw,Image,ImageDraw,ImageFont
 S=60
 img=Image.new('RGB',(1010,1030),'#f8f7f3')
 z=draw(size=S,subset=True).crop((S,S,12*S+3,12*S+3))
 x,y=56,118
 img.paste(z,(x,y));d=ImageDraw.Draw(img)
 def put(a,b,s,n=22,fill='#111827',font='Arial',align='lm'):
  fn=ImageFont.truetype('/System/Library/Fonts/Supplemental/'+font+'.ttf',n)
  d.text((a,b),s,fill=fill,font=fn,anchor=align)
 put(x,46,'SHADOWBOXING',27,font='Arial Bold')
 put(x,85,'Yellow frame over the four solved corners',20)
 put(755,83,'White cells',20,'#0c6053','Arial Bold')
 for i,gs,s,txt,p in read(False):
  b=y+i*S+32
  put(752,b,s,29,'#0c6053','Courier New Bold')
  put(880,b,txt or '_',30,'#0c6053','Arial Bold')
 put(752,826,'Shaded cells',20,'#904220','Arial Bold')
 for i,gs,s,txt,p in read(True):
  a=x+i*S+31
  for j,k in enumerate(s):put(a,801+j*19,k,29,'#904220','Courier New Bold','mm')
  put(a,908,txt or '_',30,'#904220','Arial Bold','mm')
 put(x,970,'Read the white cells across each row and the shaded cells down each column.',19)
 put(x,999,'A long projection is a dash. A short projection is a dot. Numbers are omitted.',19)
 img.save(path)
if __name__=='__main__':
 audit()
 for dr in [False,True]:
  for i,g,c,t,p in read(dr):print(i+1,g,c,t)
 visual()

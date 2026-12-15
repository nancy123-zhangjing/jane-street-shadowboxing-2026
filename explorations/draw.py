from pin import *
from PIL import Image,ImageDraw,ImageFont
import os
def draw(keys='GBPO',size=30,mark=True,subset=False):
 origin={}
 for k,(r,c,h,w) in zip(keys,rooms):
  origin[k]=(r if r else r+h-len(get(k)),c if c else c+w-len(get(k)))
 i0=min(r for r,c in origin.values());j0=min(c for r,c in origin.values())
 i1=max(r+len(get(k)) for k,(r,c) in origin.items());j1=max(c+len(get(k)) for k,(r,c) in origin.items())
 if subset:i0=j0=-1;i1=j1=12
 img=Image.new('RGB',(size*(j1-j0)+3,size*(i1-i0)+3),'#fff7e4')
 d=ImageDraw.Draw(img)
 font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',int(size*.62))
 def rect(r,c,b=0):
  x=(c-j0)*size+1;y=(r-i0)*size+1
  return x+b,y+b,x+size-b,y+size-b
 for k,(r,c) in origin.items():
  col=dict(B='#668cda',G='#4cb991',P='#ec8992',O='#ed994a')[k]
  for (i,j),v in np.ndenumerate(get(k)):
   d.rectangle(rect(i+r,j+c),fill=col if v else 'white',outline='#aaaaaa',width=1)
  d.rectangle((*rect(r,c)[:2],*rect(r+len(get(k))-1,c+len(get(k))-1)[2:]),outline='#333333',width=2)
 if mark:
  d.rectangle((*rect(0,0)[:2],*rect(10,10)[2:]),outline='#d89300',width=3)
  for (i,j),s in np.ndenumerate(T):
   if s=='.':continue
   x,y,_,_=rect(i,j,size//2);l=size*.32
   co='black'
   if s=='■':d.rectangle((x-l,y-l,x+l,y+l),co)
   elif s=='—':d.rectangle((x-l,y-size*.045,x+l,y+size*.045),co)
   elif s=='|':d.rectangle((x-size*.045,y-l,x+size*.045,y+l),co)
   elif s=='•':d.ellipse(rect(i,j,size*.43),co)
   else:d.text((x,y),s if s!='P' else '.',font=font,fill=co,anchor='mm')
 return img
if __name__=='__main__':
 for keys in ['GBPO','GOPB']:
  draw(keys,26).save('work/tiled'+keys+'.png')

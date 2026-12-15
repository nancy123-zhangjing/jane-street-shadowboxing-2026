"""Draw the white-cell reading with both projections in the same diagram."""
from pathlib import Path
import sys
base = Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base))
from decode import INK, ROOMS, GRID_RAW, verify_white
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache
rows, cols, raw = verify_white()
sc=2
W,H=1110,1100
im=Image.new('RGB',(W*sc,H*sc),'#FAF9F6')
d=ImageDraw.Draw(im)
fg='#192632'; pale='#596978'; across='#06695A'; down='#185399'; hot='#B34012'
fonts={'zh':'Hiragino Sans GB.ttc','bold':'Supplemental/Arial Bold.ttf','mono':'Menlo.ttc','eng':'Supplemental/Arial.ttf'}
@lru_cache(None)
def font(n,style):
 return ImageFont.truetype('/System/Library/Fonts/'+fonts[style],size=n*sc)
def txt(x,y,t,n,col=fg,style='zh',how='lm'):
 d.text((x*sc,y*sc),t,fill=col,font=font(n,style),anchor=how)
def box(x,y,w,h,co):
 d.rectangle((round(x*sc),round(y*sc),round((x+w)*sc)-1,round((y+h)*sc)-1),fill=co)
def ln(x,y,X,Y,color,w=1):
 d.line((x*sc,y*sc,X*sc,Y*sc),fill=color,width=w*sc)
def mark(x,y,u,color):
 if u=='—':box(x-19,y-2.25,38,4.5,color)
 if u=='|':box(x-2.25,y-19,4.5,38,color)
 if u=='■':box(x-15,y-15,30,30,color)
 if u=='•':d.ellipse(((x-3.5)*sc,(y-3.5)*sc,(x+3.5)*sc,(y+3.5)*sc),fill=color)
 if u=='-':box(x-6,y+2,12,4,color)
 if u=='P':box(x-2.5,y+9,5,5,color)
 if u==',':txt(x,y+2,',',37,color,'bold','mm')
txt(48,42,'SHADOWBOXING',22,fg,'bold')
txt(1062,42,'JANE STREET    /    DEC 2026',16,pale,'bold','rm')
ln(48,68,1062,68,'#CBD2D6')
txt(48,110,'GOOD-BYE,',37,across,'bold')
txt(277,110,'LEADERBOARD',37,down,'bold')
txt(1062,111,'同一组白格，先读行，再读列',22,fg,'zh','rm')
x0=48;y0=210;s=60
txt(48,166,'每行从左到右，按宽度分点划',20,across)
txt(742,166,'电码',18,across)
txt(891,166,'字符',18,across,'zh','mm')
txt(987,166,'行号',16,pale,'zh','mm')
for i in range(11):
 for j in range(11):
  x,y=x0+s*j,y0+s*i
  if (i,j)in INK:
   k=next(k for k,r,c,h,w in ROOMS if r<=i<r+h and c<=j<c+w)
   box(x,y,s,s,dict(B='#ACC4E5',G='#A1D7C5',P='#EDB2B7',O='#F5C691')[k])
  else:
   u=GRID_RAW[i][j]
   box(x,y,s,s,'#FFF0E2' if u in '-,P' or (i,j)==(7,10) else 'white')
   mark(x+s/2,y+s/2,u,hot if u in '-,P' or (i,j)==(7,10) else fg)
for j in range(12):
 ln(x0+j*s,y0,x0+j*s,y0+11*s,'#C1CBD1')
 ln(x0,y0+j*s,x0+11*s,y0+j*s,'#C1CBD1')
for _,r,c,h,w in ROOMS+[('',5,5,1,1)]:
 x,y=x0+c*s,y0+r*s
 d.rectangle((x*sc,y*sc,(x+w*s)*sc,(y+h*s)*sc),outline=fg,width=2*sc)
for n,g,code,char,pts in rows:
 y=y0+s*n-s/2
 txt(987,y,str(n),16,pale,'mono','mm')
 if code:txt(740,y,code,27,across,'mono')
 else:txt(742,y,'空行' if char==' ' else '标点',18,pale)
 if char==' ':txt(891,y,'空格',18,across,'zh','mm')
 else:txt(891,y,char,31,across,'bold','mm')
for n,g,code,char,pts in cols:
 x=x0+s*n-s/2
 for k,bit in enumerate(code):
  a=y0+11*s+28+k*19
  ink=down if n<11 else hot
  if bit=='-':box(x-9,a-1.7,18,3.4,ink)
  else:d.ellipse(((x-2.5)*sc,(a-2.5)*sc,(x+2.5)*sc,(a+2.5)*sc),fill=ink)
 txt(x,976,char,30,down if n<11 else hot,'bold','mm')
 txt(x,1012,str(n),15,pale,'mono','mm')
txt(738,907,'每列从上到下',18,down)
txt(738,939,'按高度分点划',18,down)
txt(738,977,'末列按电码是 N，外形像 !',19,hot)
ln(48,1037,1062,1037,'#CBD2D6')
txt(48,1066,'第 11 行的句点补全 L。第 3 列的逗号和第 10 列的短横各补全一个 D。',19,fg)
im.resize((W,H), Image.Resampling.LANCZOS).save(base/'notes'/'message.png')

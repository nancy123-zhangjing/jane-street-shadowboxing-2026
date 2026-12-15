"""Measure the punctuation in the original yellow-page raster. Requires Pillow."""
from pathlib import Path
from PIL import Image

page = Path(__file__).resolve().parent.parent / 'source' / 'p5_img-000.png'
im = Image.open(page).convert('L')
assert im.size == (1140,1140)
# Gridlines run from coordinate 48 to 1094. Stay 8 px inside each cell.
def measure(r,c):
    cx = 96+(c-1)*95
    cy = 96+(r-1)*95
    pts = [(x,y) for x in range(cx-39,cx+40) for y in range(cy-39,cy+40)
           if im.getpixel((x,y)) < 128]
    if not pts: return (0,0,cx,0)
    xs,ys = zip(*pts)
    return (max(xs)-min(xs)+1, max(ys)-min(ys)+1,
            (max(xs)+min(xs))/2, (max(ys)+min(ys))/2 - cy)

if __name__=='__main__':
    print('Position  width height  x-center  y-offset (pixels)')
    for p in [(3,3),(6,6),(5,10),(9,3),(8,11),(11,11)]:
        print(p,measure(*p))
    _,_,x,y = measure(11,11)
    assert y > 10 and abs(x-measure(8,11)[2]) <= 1
    assert abs(measure(6,6)[3])<2

    import sys
    sys.path.insert(0,str(page.parent.parent))
    from decode import GRID_RAW, INK
    # Infer shapes from the raster alone once the colored cells have been masked.
    observed = {}
    for r in range(11):
        for c in range(11):
            if (r,c) in INK:continue
            w,h,_,off = measure(r+1,c+1)
            if w==0: symbol='.'
            elif w>30 and h>30: symbol='■'
            elif w>30: symbol='—'
            elif h>30: symbol='|'
            elif w>12: symbol='-'
            elif h>12: symbol=','
            elif off>10: symbol='P'
            else: symbol='•'
            assert symbol == GRID_RAW[r][c], ((r+1,c+1),symbol,GRID_RAW[r][c])
            observed[r,c] = symbol
    assert sum(s!='.' for s in observed.values())==27
    print('All',len(observed),'unshaded cells agree with the transcription, including all 27 marks.')

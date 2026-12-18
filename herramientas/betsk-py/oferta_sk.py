from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys
B='~/cerebro/_staging/oferta-pesebre-crochet/'
im=Image.open('~/cerebro/_staging/oferta-replica-pesebre-de-navidad-a-crochet-sk/ebook/portada.png').convert('RGBA')
W,H=im.size
# mask: book region = non-cream; flood from corners
rgb=im.convert('RGB')
mask=Image.new('L',(W,H),255)
from collections import deque
px=rgb.load(); m=mask.load()
def bg(c): r,g,b=c; return r>225 and g>205 and b>180 and abs(r-g)<30
q=deque([(0,0),(W-1,0),(0,H-1),(W-1,H-1)])
seen=set(q)
while q:
    x,y=q.popleft()
    if not bg(px[x,y]): continue
    m[x,y]=0
    for nx,ny in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
        if 0<=nx<W and 0<=ny<H and (nx,ny) not in seen:
            seen.add((nx,ny)); q.append((nx,ny))
bbox=mask.getbbox()
book=im.copy(); book.putalpha(mask.filter(ImageFilter.MinFilter(3)))
book=book.crop(bbox)
# add soft shadow
bw,bh=book.size; pad=60
cover=book
F='C:/Windows/Fonts/'
def font(n,s): return ImageFont.truetype(F+n,s)
b1=Image.open('~/cerebro/_staging/oferta-replica-pesebre-de-navidad-a-crochet-sk/extras/portadas/b1.png').convert('RGBA')
b2=Image.open('~/cerebro/_staging/oferta-replica-pesebre-de-navidad-a-crochet-sk/extras/portadas/b2.png').convert('RGBA')
b3=Image.open('~/cerebro/_staging/oferta-replica-pesebre-de-navidad-a-crochet-sk/extras/portadas/b3.png').convert('RGBA')

OW,OH=1200,1060
o=Image.new('RGBA',(OW,OH),(0,0,0,0))
def book3(c,hgt):
    c=c.resize((c.width*hgt//c.height,hgt),Image.LANCZOS)
    s=Image.new('RGBA',(c.width+60,c.height+60),(0,0,0,0)); ImageDraw.Draw(s).rectangle([30,40,c.width+30,c.height+40],fill=(60,20,10,110))
    s=s.filter(ImageFilter.GaussianBlur(14)); s.alpha_composite(c,(20,20)); return s
main=book3(cover,640); o.alpha_composite(main,((OW-main.width)//2,10))
for bc,x in [(b1,50),(b2,430),(b3,810)]:
    bb=book3(bc,420); o.alpha_composite(bb,(x,560))
d=ImageDraw.Draw(o)
cx,cy,r=1050,150,120
d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=(200,30,40,255),outline=(255,255,255,255),width=8)
f=font('arialbd.ttf',78); t='-75%'; tw=d.textlength(t,font=f); d.text((cx-tw/2,cy-48),t,font=f,fill='white')
o.save('~/cerebro/_staging/oferta-replica-pesebre-de-navidad-a-crochet-sk/extras/oferta/oferta-sk.png',optimize=True)
print('ok')

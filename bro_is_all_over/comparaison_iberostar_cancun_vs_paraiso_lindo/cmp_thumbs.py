from PIL import Image,ImageDraw,ImageFont,ImageFilter
import os
F='/home/claude/work/ibc/assets/Anton.ttf'
def f(sz): return ImageFont.truetype(F,sz)
def ph(n): return ('/home/claude/work/ip/all/p%03d.jpg'%(n-1000)) if n>=1000 else ('/home/claude/work/ibc/all/p%03d.jpg'%n)
def cover(im,W,H,fx=0.5,fy=0.5):
    r=max(W/im.width,H/im.height);im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    x=int((im.width-W)*fx);y=int((im.height-H)*fy);return im.crop((x,y,x+W,y+H))
def flag(w):
    im=Image.open('/home/claude/work/ibc/assets/flag_mx.png').convert('RGBA');im=im.resize((w,int(w*0.75)),Image.LANCZOS)
    bg=Image.new('RGBA',(w+12,im.height+12),(255,255,255,255));bg.paste(im,(6,6),im);return bg
def txt(d,xy,s,sz,fill,anchor='lt',stroke=6):
    d.text(xy,s,font=f(sz),fill=fill,anchor=anchor,stroke_width=stroke,stroke_fill=(0,0,0))
def long(a,b,out,fa=(0.5,0.5),fb=(0.5,0.5),la='NIGHTLY SHOWS',lb='7 WATER SLIDES'):
    W,H=1280,720
    A=cover(Image.open(ph(a)).convert('RGB'),W,H,*fa);B=cover(Image.open(ph(b)).convert('RGB'),W,H,*fb)
    m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon([(0,0),(700,0),(580,H),(0,H)],fill=255)
    im=Image.composite(A,B,m).convert('RGB');d=ImageDraw.Draw(im)
    d.line([(700,0),(580,H)],fill=(255,255,255),width=10)
    # dark gradient bottom
    g=Image.new('L',(1,H),0)
    for y in range(H): g.putpixel((0,y),int(max(0,(y-H*0.45)/(H*0.55))**1.3*190))
    g=g.resize((W,H));im.paste(Image.new('RGB',(W,H),(0,0,0)),(0,0),g);d=ImageDraw.Draw(im)
    txt(d,(40,60),la,86,(255,246,60));txt(d,(W-40,60),lb,86,(0,240,255),anchor='rt')
    txt(d,(40,H-40),'CANCÚN',120,(255,255,255),anchor='ls');txt(d,(W-40,H-40),'PARAÍSO LINDO',104,(255,255,255),anchor='rs')
    fl=flag(150);im.paste(fl,(440,H-40-150),fl)
    # VS badge
    d.ellipse((W//2+10-70,H//2-70,W//2+10+70,H//2+70),fill=(217,30,30),outline=(255,255,255),width=8);txt(d,(W//2+10,H//2+4),'VS',84,(255,255,255),anchor='mm',stroke=0)
    im.save(out,quality=92)
def short(a,b,out,fa=0.5,fb=0.5):
    W,H=1080,1920
    A=cover(Image.open(ph(a)).convert('RGB'),W,H,fa,0.5);B=cover(Image.open(ph(b)).convert('RGB'),W,H,fb,0.5)
    m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon([(0,0),(W,0),(W,880),(0,1040)],fill=255)
    im=Image.composite(A,B,m).convert('RGB');d=ImageDraw.Draw(im)
    d.line([(0,1040),(W,880)],fill=(255,255,255),width=12)
    txt(d,(W//2,150),'CANCÚN',170,(255,246,60),anchor='mm');txt(d,(W//2,330),'NIGHTLY SHOW',92,(255,255,255),anchor='mm')
    txt(d,(W//2,1590),'PARAÍSO LINDO',150,(0,240,255),anchor='mm');txt(d,(W//2,1760),'7 WATER SLIDES',92,(255,255,255),anchor='mm')
    d.ellipse((W//2-90,960-90,W//2+90,960+90),fill=(217,30,30),outline=(255,255,255),width=8);txt(d,(W//2,964),'VS',110,(255,255,255),anchor='mm',stroke=0)
    fl=flag(170);im.paste(fl,(W-fl.width-40,40),fl)
    im.save(out,quality=92)
long(44,1068,'thumbs/long_A.jpg')
long(42,1072,'thumbs/long_B.jpg',la='NIGHTLY SHOWS',lb='7 WATER SLIDES')
long(87,1069,'thumbs/long_C.jpg',fa=(0.35,0.5))
short(87,1068,'thumbs/short_A.jpg',fa=0.5)
short(42,1072,'thumbs/short_B.jpg',fa=0.3)

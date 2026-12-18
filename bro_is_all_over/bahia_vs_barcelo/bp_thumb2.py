import glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter
A='/home/claude/work/bp/'
FONT='/usr/share/fonts/opentype/inter/Inter-Black.otf'
ORG=(255,100,0)
def F(sz): return ImageFont.truetype(FONT,sz)
def photo(n): return Image.open(glob.glob(A+'all/g%03d_*.jpg'%n)[0]).convert('RGB')
def cover(im,W,H,fx=.5,fy=.5):
    s=max(W/im.width,H/im.height);im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS)
    x=int((im.width-W)*fx);y=int((im.height-H)*fy);return im.crop((x,y,x+W,y+H))
def flagbox(fh,pad=5):
    fw=int(fh*4/3)+2*pad
    fi=Image.open(A+'assets/flag_do.png').convert('RGBA').resize((fw-2*pad,fh-2*pad),Image.LANCZOS)
    fb=Image.new('RGBA',(fw,fh),(255,255,255,255));fb.paste(fi,(pad,pad),fi);return fb
def vs_badge(im,cx,cy,r):
    d=ImageDraw.Draw(im)
    d.ellipse([cx-r-8,cy-r-8,cx+r+8,cy+r+8],fill=(255,255,255))
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=(217,30,30))
    f=F(int(r*1.0));t='VS';bb=d.textbbox((0,0),t,font=f)
    d.text((cx-(bb[2]-bb[0])/2-bb[0],cy-(bb[3]-bb[1])/2-bb[1]),t,font=f,fill=(255,255,255),stroke_width=int(r*0.07),stroke_fill=(15,15,20))
def neon_line(im,p1,p2,w):
    g=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(g)
    d.line([p1,p2],fill=ORG+(255,),width=w*4);g=g.filter(ImageFilter.GaussianBlur(w*2))
    im.alpha_composite(g);d=ImageDraw.Draw(im)
    d.line([p1,p2],fill=ORG+(255,),width=w);d.line([p1,p2],fill=(255,200,140,255),width=max(2,w//3))
def name(im,lines,cx,y,fs,flag=True):
    d=ImageDraw.Draw(im);f=F(fs);gap=int(fs*0.14);yy=y
    for i,t in enumerate(lines):
        bb=d.textbbox((0,0),t,font=f);tw=bb[2]-bb[0];th=bb[3]-bb[1]
        extra=0;fb=None
        if flag and i==len(lines)-1:
            fb=flagbox(th);extra=fb.width+18
        x=cx-(tw+extra)/2
        d.text((x-bb[0],yy-bb[1]),t,font=f,fill=(255,255,255),stroke_width=max(5,fs//11),stroke_fill=(15,15,20))
        if fb: im.alpha_composite(fb,(int(x+tw+18),int(yy)))
        yy+=th+gap
def long_thumb(out,a=0,b=105):
    W,H=1280,720;s=130  # slant
    A_=cover(photo(a),W,H,.35).convert('RGBA');B_=cover(photo(b),W,H,.5).convert('RGBA')
    m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon([(W//2+s//2,0),(W,0),(W,H),(W//2-s//2,H)],fill=255)
    A_.paste(B_,(0,0),m);im=A_
    neon_line(im,(W//2+s//2,0),(W//2-s//2,H),13)
    name(im,['BAHIA PRINCIPE','EXPLORE'],W//4+10,34,62)
    name(im,['BARCELÓ BÁVARO','PALACE'],3*W//4-10,H-150,62)
    vs_badge(im,W//2,H//2,100)
    im.convert('RGB').save(out,quality=94)
def short_thumb(out,a=59,b=117):
    W,H=1080,1920;y1,y2=1010,890   # line from left y1 to right y2
    A_=cover(photo(a),W,H,.5,0).convert('RGBA');B_=cover(photo(b),W,H,.5,0).convert('RGBA')
    m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon([(0,y1),(W,y2),(W,H),(0,H)],fill=255)
    A_.paste(B_,(0,0),m);im=A_
    neon_line(im,(0,y1),(W,y2),18)
    name(im,['BAHIA PRINCIPE','EXPLORE'],W//2,60,110)
    name(im,['BARCELÓ BÁVARO','PALACE'],W//2,H-300,110)
    vs_badge(im,W//2,950,150)
    im.convert('RGB').save(out,quality=94)
if __name__=='__main__':
    long_thumb(A+'thumb_long_v2.jpg');short_thumb(A+'thumb_short_v2.jpg')

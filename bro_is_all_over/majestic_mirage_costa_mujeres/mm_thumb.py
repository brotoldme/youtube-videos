from PIL import Image,ImageDraw,ImageFont,ImageFilter
import sys
A='/home/claude/work/mm/'
FONT='/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf';COL=(255,240,0)  # lime fluo
NAME='MAJESTIC MIRAGE COSTA MUJERES'
def flag(h):
    f=Image.open(A+'assets/flag_mx.png').convert('RGBA');w=int(h*f.width/f.height);return f.resize((w,h),Image.LANCZOS)
def make(photo,W,H,out,fs,y,crop=None):
    im=Image.open(photo).convert('RGB')
    r=max(W/im.width,H/im.height);im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    cx=crop if crop is not None else 0.5
    x0=int((im.width-W)*cx);y0=(im.height-H)//2;im=im.crop((x0,y0,x0+W,y0+H))
    # soft dark band behind text
    band=Image.new('RGBA',(W,H),(0,0,0,0));bd=ImageDraw.Draw(band)
    for i in range(int(fs*2.4)):
        a=int(150*(1-abs(i-fs*1.2)/(fs*1.2))) if abs(i-fs*1.2)<fs*1.2 else 0
        bd.line((0,y-int(fs*0.6)+i,W,y-int(fs*0.6)+i),fill=(0,0,0,max(a,0)))
    im=Image.alpha_composite(im.convert('RGBA'),band)
    d=ImageDraw.Draw(im);f=ImageFont.truetype(FONT,fs);tw=d.textlength(NAME,font=f)
    fl=flag(int(fs*0.85));gap=int(fs*0.35);tot=tw+gap+fl.width;x=(W-tot)/2
    d.text((x,y),NAME,font=f,fill=COL,stroke_width=max(3,fs//16),stroke_fill=(0,0,0))
    asc,desc=f.getmetrics();im.alpha_composite(fl,(int(x+tw+gap),y+int(asc*0.25)))
    im.convert('RGB').save(out,quality=93)
make(A+'all/p085.jpg',1280,720,A+'thumb_long.jpg',50,610)
make(A+'all/p003.jpg',1080,1920,A+'thumb_short.jpg',44,130,crop=0.5)

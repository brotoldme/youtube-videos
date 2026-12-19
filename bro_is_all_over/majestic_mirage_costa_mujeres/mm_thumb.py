from PIL import Image,ImageDraw,ImageFont
A='/home/claude/work/mm/'
FONT=A+'assets/Anton.ttf'
def flag(h):
    f=Image.open(A+'assets/flag_mx.png').convert('RGBA');w=int(h*f.width/f.height);return f.resize((w,h),Image.LANCZOS)
def make(photo,W,H,out,fs,y,crop=0.5,fk=0.9,corner=False):
    im=Image.open(photo).convert('RGB')
    r=max(W/im.width,H/im.height);im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    x0=int((im.width-W)*crop);y0=(im.height-H)//2;im=im.crop((x0,y0,x0+W,y0+H)).convert('RGBA')
    ov=Image.new('RGBA',(W,H),(0,0,0,0));od=ImageDraw.Draw(ov);bh=y+int(fs*2.6)
    for i in range(bh): od.line((0,i,W,i),fill=(0,0,0,int(130*(1-i/bh))))
    im=Image.alpha_composite(im,ov);d=ImageDraw.Draw(im);f=ImageFont.truetype(FONT,fs)
    lines=['MAJESTIC MIRAGE','COSTA MUJERES'];lh=int(fs*1.12);sw=max(5,fs//11)
    for i,l in enumerate(lines):
        tw=d.textlength(l,font=f);x=(W-tw)/2
        d.text((x+4,y+i*lh+6),l,font=f,fill=(0,0,0,160),stroke_width=sw,stroke_fill=(0,0,0,160))
        d.text((x,y+i*lh),l,font=f,fill=(255,255,255) if i==0 else (255,138,0),stroke_width=sw,stroke_fill=(0,0,0))
    fl=flag(int(fs*fk));tw=d.textlength(lines[1],font=f)
    if corner:
        fl=flag(150);im.alpha_composite(fl,(W-fl.width-45,H-fl.height-45))
    else: im.alpha_composite(fl,(int((W+tw)/2+fs*0.3),y+lh+int(fs*0.2)))
    im.convert('RGB').save(out,quality=93)
make(A+'all/p003.jpg',1280,720,A+'thumb_long.jpg',92,28,fk=0.65)
make(A+'all/p096.jpg',1080,1920,A+'thumb_short.jpg',118,110,crop=0.55,corner=True)

def make1(photo,W,H,out,fs,y,crop=0.5):
    im=Image.open(photo).convert('RGB')
    r=max(W/im.width,H/im.height);im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    x0=int((im.width-W)*crop);y0=(im.height-H)//2;im=im.crop((x0,y0,x0+W,y0+H)).convert('RGBA')
    ov=Image.new('RGBA',(W,H),(0,0,0,0));od=ImageDraw.Draw(ov);bh=y+int(fs*2.0)
    for i in range(bh): od.line((0,i,W,i),fill=(0,0,0,int(130*(1-i/bh))))
    im=Image.alpha_composite(im,ov);d=ImageDraw.Draw(im);f=ImageFont.truetype(FONT,fs)
    name='MAJESTIC MIRAGE COSTA MUJERES';sw=max(4,fs//11)
    bb=d.textbbox((0,0),'M',font=f);ch=bb[3]-bb[1]
    fl=flag(ch);gap=int(fs*0.3);tw=d.textlength(name,font=f);x=(W-tw-gap-fl.width)/2
    d.text((x+3,y+4),name,font=f,fill=(0,0,0,160),stroke_width=sw,stroke_fill=(0,0,0,160))
    d.text((x,y),name,font=f,fill=(255,255,255),stroke_width=sw,stroke_fill=(0,0,0))
    # orange for COSTA MUJERES
    pre=d.textlength('MAJESTIC MIRAGE ',font=f);rest='COSTA MUJERES'
    d.text((x+pre,y),rest,font=f,fill=(255,138,0),stroke_width=sw,stroke_fill=(0,0,0))
    im.alpha_composite(fl,(int(x+tw+gap),y+bb[1]))
    im.convert('RGB').save(out,quality=93)
make1(A+'all/p003.jpg',1280,720,A+'thumb_long.jpg',78,45)

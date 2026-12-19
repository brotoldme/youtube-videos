from PIL import Image,ImageDraw,ImageFont
A='/home/claude/work/sn/'
NAME='SENATOR PUERTO PLATA'
def flag(h):
    f=Image.open(A+'assets/flag_do.png').convert('RGBA');w=int(h*f.width/f.height);f=f.resize((w,h),Image.LANCZOS)
    b=Image.new('RGBA',(w+6,h+6),(255,255,255,255));b.paste(f,(3,3),f);return b
def make(photo,W,H,out,fontp,color,top,total_w,left,y,sw,crop=0.5,cy=0.5,gap=24):
    im=Image.open(photo).convert('RGB')
    r=max(W/im.width,H/im.height);im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    x0=int((im.width-W)*crop);y0=int((im.height-H)*cy);im=im.crop((x0,y0,x0+W,y0+H)).convert('RGBA')
    d=ImageDraw.Draw(im)
    fs=20
    while True:
        f=ImageFont.truetype(fontp,fs);bb=d.textbbox((0,0),NAME,font=f);tw=bb[2]-bb[0];ch=d.textbbox((0,0),'H',font=f);chh=ch[3]-ch[1]
        fw=int(chh*1.5)+6
        if tw+gap+fw>total_w: break
        fs+=1
    fs-=1;f=ImageFont.truetype(fontp,fs);bb=d.textbbox((0,0),NAME,font=f);tw=bb[2]-bb[0];ch=d.textbbox((0,0),'H',font=f);chh=ch[3]-ch[1]
    yy=y if top else H-y-chh
    d.text((left-bb[0],yy-ch[1]),NAME,font=f,fill=color,stroke_width=sw,stroke_fill=(0,0,0))
    fl=flag(chh);im.alpha_composite(fl,(left+tw+gap,yy-3))
    print(out,'fs',fs,'total',tw+gap+fl.width)
    im.convert('RGB').save(out,quality=93)
FIRA='/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-Black.ttf'
ARCH='/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'
if __name__=='__main__':
    make(A+'all/p000.jpg',1280,720,A+'thumb_long.jpg',FIRA,(0,240,255),True,1024,40,40,7)
    make(A+'all/p060.jpg',1080,1920,A+'thumb_short.jpg',ARCH,(245,255,0),False,980,50,70,8,crop=0.5,cy=0.5)

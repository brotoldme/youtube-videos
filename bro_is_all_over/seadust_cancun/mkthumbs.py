from PIL import Image, ImageDraw, ImageFont
FONT='assets/Anton.ttf'
COL={'A':(190,255,0),'B':(255,235,0),'C':(0,240,255)}
def long_thumb(photo,color,out,fy=0.5):
    im=Image.open(photo).convert('RGB');W,H=1280,720
    r=max(W/im.width,H/im.height);im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    x=(im.width-W)//2;y=int((im.height-H)*fy);im=im.crop((x,y,x+W,y+H))
    g=Image.new('L',(1,H))
    for yy in range(H): g.putpixel((0,yy),int(150*max(0,1-yy/260)))
    im=Image.composite(Image.new('RGB',(W,H),(0,0,0)),im,g.resize((W,H)))
    d=ImageDraw.Draw(im);t='SEADUST CANCÚN';sz=150
    f=ImageFont.truetype(FONT,sz)
    while d.textlength(t,font=f)>1000: sz-=4;f=ImageFont.truetype(FONT,sz)
    w=d.textlength(t,font=f);d.text(((W-w)/2-40,22),t,font=f,fill=color,stroke_width=9,stroke_fill=(0,0,0))
    fl=Image.open('assets/flag_mx.png').convert('RGB').resize((120,90));pl=Image.new('RGB',(132,102),(255,255,255));pl.paste(fl,(6,6))
    im.paste(pl,(W-132-18,H-102-18));im.save(out,quality=95)
def short_thumb(photo,color,out,cx=None):
    W,H=1080,1920;im=Image.open(photo).convert('RGB');s=H/im.height
    im=im.resize((int(im.width*s),H),Image.LANCZOS)
    x=cx if cx is not None else (im.width-W)//2;im=im.crop((x,0,x+W,H))
    f=ImageFont.truetype(FONT,130);l1,l2,l3='SEADUST','CANCÚN',''
    d0=ImageDraw.Draw(im);bw=max(d0.textlength(l,font=f) for l in (l1,l2,l3));pad=40;lh=170
    bx,by=40,40;bwid=int(bw+2*pad);bh=2*lh+2*pad-20
    ov=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(ov).rounded_rectangle((bx,by,bx+bwid,by+bh),radius=40,fill=(0,0,0,195))
    im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB');d=ImageDraw.Draw(im)
    for i,(t,c) in enumerate(((l1,color),(l2,(255,255,255)))):
        w=d.textlength(t,font=f);d.text((bx+(bwid-w)/2,by+pad-18+i*lh),t,font=f,fill=c,stroke_width=6,stroke_fill=(0,0,0))
    fl=Image.open('assets/flag_mx.png').convert('RGB').resize((200,150));im.paste(fl,(W-200-40,40))
    im.save(out,quality=95)
for k,p in (('A',1),('B',53),('C',30)): long_thumb('all/p%03d.jpg'%p,COL[k],f'thumbs/long_{k}.jpg',0.5)
for k,p in (('A',30),('B',48),('C',123)): short_thumb('all/p%03d.jpg'%p,COL[k],f'thumbs/short_{k}.jpg')
from PIL import Image as I
L=[I.open(f'thumbs/long_{k}.jpg').resize((640,360)) for k in 'ABC'];S=[I.open(f'thumbs/short_{k}.jpg').resize((203,360)) for k in 'ABC']
sh=I.new('RGB',(1920,720));[sh.paste(im,(i*640,0)) for i,im in enumerate(L)];[sh.paste(im,(i*640,360)) for i,im in enumerate(S)];sh.save('thumbs/sheet.jpg')

from PIL import Image, ImageDraw, ImageFont
FONT='assets/Anton.ttf'
COL={'A':(190,255,0),'B':(255,235,0),'C':(0,240,255)}
def fit(photo,W,H):
    im=Image.open(photo).convert('RGB');r=max(W/im.width,H/im.height)
    im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS);x=(im.width-W)//2;y=(im.height-H)//2
    return im.crop((x,y,x+W,y+H))
def long_thumb(photo,color,out,boxed):
    W,H=1280,720;im=fit(photo,W,H)
    f=ImageFont.truetype(FONT,130);t='AVA RESORT CANCÚN'
    if not boxed:
        g=Image.new('L',(1,H))
        for yy in range(H): g.putpixel((0,yy),int(150*max(0,1-yy/260)))
        im=Image.composite(Image.new('RGB',(W,H),(0,0,0)),im,g.resize((W,H)))
        d=ImageDraw.Draw(im);w=d.textlength(t,font=f);d.text(((W-w)/2,22),t,font=f,fill=color,stroke_width=9,stroke_fill=(0,0,0))
        fl=Image.open('assets/flag_mx.png').convert('RGB').resize((120,90));pl=Image.new('RGB',(132,102),(255,255,255));pl.paste(fl,(6,6));im.paste(pl,(W-150,H-120))
    else:
        f=ImageFont.truetype(FONT,110);d0=ImageDraw.Draw(im);w=d0.textlength(t,font=f);pad=34
        ov=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(ov).rounded_rectangle((30,30,30+w+2*pad,30+190),radius=36,fill=(0,0,0,195))
        im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB');d=ImageDraw.Draw(im);d.text((30+pad,30+14),t,font=f,fill=color,stroke_width=5,stroke_fill=(0,0,0))
        fl=Image.open('assets/flag_mx.png').convert('RGB').resize((180,135));im.paste(fl,(W-180-30,30))
    im.save(out,quality=95)
def short_thumb(photo,color,out):
    W,H=1080,1920;im=Image.open(photo).convert('RGB');s=max(H/im.height,W/im.width)
    im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS);x=(im.width-W)//2;im=im.crop((x,0,x+W,H))
    f=ImageFont.truetype(FONT,120);l1,l2='AVA RESORT','CANCÚN'
    d0=ImageDraw.Draw(im);bw=max(d0.textlength(l1,font=f),d0.textlength(l2,font=f));pad=40;lh=180;bx,by=40,40;bwid=int(bw+2*pad);bh=2*lh+2*pad-20
    ov=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(ov).rounded_rectangle((bx,by,bx+bwid,by+bh),radius=40,fill=(0,0,0,195))
    im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB');d=ImageDraw.Draw(im)
    for i,(t,c) in enumerate(((l1,color),(l2,(255,255,255)))):
        w=d.textlength(t,font=f);d.text((bx+(bwid-w)/2,by+pad-18+i*lh),t,font=f,fill=c,stroke_width=6,stroke_fill=(0,0,0))
    fl=Image.open('assets/flag_mx.png').convert('RGB').resize((200,150));im.paste(fl,(W-240,40));im.save(out,quality=95)
for k,p,b in (('A',135,False),('B',115,True),('C',97,True)): long_thumb('all/p%03d.jpg'%p,COL[k],f'thumbs/long_{k}.jpg',b)
for k,p in (('A',135),('B',152),('C',20)): short_thumb('all/p%03d.jpg'%p,COL[k],f'thumbs/short_{k}.jpg')

from PIL import Image,ImageDraw,ImageFont
F='/home/claude/work/sn/assets/Anton.ttf'
def f(s): return ImageFont.truetype(F,s)
P1='/mnt/user-data/uploads/c6907011-image.jpg'
NEON=(255,86,104)
def ctext(d,box,t,font,fill):
    bb=d.textbbox((0,0),t,font=font)
    d.text(((box[0]+box[2])/2-(bb[0]+bb[2])/2,(box[1]+box[3])/2-(bb[1]+bb[3])/2),t,font=font,fill=fill)
def two(d,box,t1,t2,font,gap,c1,c2,sw):
    b1=d.textbbox((0,0),t1,font=font,stroke_width=sw);b2=d.textbbox((0,0),t2,font=font,stroke_width=sw)
    h1=b1[3]-b1[1];h2=b2[3]-b2[1];top=(box[1]+box[3])/2-(h1+gap+h2)/2
    for t,b,c,y in ((t1,b1,c1,top),(t2,b2,c2,top+h1+gap)):
        d.text(((box[0]+box[2])/2-(b[0]+b[2])/2,y-b[1]),t,font=font,fill=c,stroke_width=sw,stroke_fill=(0,0,0))
im=Image.open(P1).convert('RGB')
c=im.crop((0,560,1790,1567)).resize((1280,720),Image.LANCZOS).point(lambda v:min(255,int(v*1.06))).convert('RGBA')
ov=Image.new('RGBA',(1280,720),(0,0,0,0));od=ImageDraw.Draw(ov);B1=(40,50,680,380);B2=(40,560,900,680)
od.rounded_rectangle(B1,30,fill=(0,0,0,150));od.rounded_rectangle(B2,26,fill=(217,30,30,255))
c=Image.alpha_composite(c,ov).convert('RGB');d=ImageDraw.Draw(c)
two(d,B1,'5 THINGS','NOT TO DO',f(150),14,(255,255,255),NEON,8);ctext(d,B2,'AT AN ALL-INCLUSIVE',f(88),(255,255,255));c.save('thumb_long.jpg',quality=93)
s=Image.new('RGB',(1080,1920));s.paste(im.resize((1536,1920)).crop((228,0,1308,1920)),(0,0))
ov=Image.new('RGBA',(1080,1920),(0,0,0,0));od=ImageDraw.Draw(ov);B1=(60,110,1020,520);B2=(60,1640,1020,1790)
od.rounded_rectangle(B1,34,fill=(0,0,0,165));od.rounded_rectangle(B2,30,fill=(217,30,30,255))
s=Image.alpha_composite(s.convert('RGBA'),ov).convert('RGB');d=ImageDraw.Draw(s)
two(d,B1,'5 THINGS','NOT TO DO',f(180),20,(255,255,255),NEON,9);ctext(d,B2,'AT AN ALL-INCLUSIVE',f(100),(255,255,255));s.save('thumb_short.jpg',quality=93)

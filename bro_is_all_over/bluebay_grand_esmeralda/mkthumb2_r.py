import sys
from PIL import Image, ImageDraw, ImageFont
FONT='/home/claude/work/bbe/assets/Anton.ttf'
FLAG='/home/claude/work/bbe/assets/flag_mx.png'
def fit_font(d,lines,maxw,sz):
    while True:
        f=ImageFont.truetype(FONT,sz)
        if max(d.textlength(l,font=f) for l in lines)<=maxw or sz<40: return f,sz
        sz-=4
def box(im,lines,color,x,y,maxw,sz,pad,radius,flag_r=False):
    d0=ImageDraw.Draw(im);f,sz=fit_font(d0,lines,maxw,sz)
    bw=max(d0.textlength(l,font=f) for l in lines);lh=int(sz*1.18)
    bwid=int(bw+2*pad);bh=int(lh*len(lines)+2*pad-sz*0.12)
    ov=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(ov).rounded_rectangle((x,y,x+bwid,y+bh),radius=radius,fill=(0,0,0,185))
    im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB');d=ImageDraw.Draw(im)
    for i,t in enumerate(lines):
        w=d.textlength(t,font=f);d.text((x+(bwid-w)/2,y+pad-sz*0.12+i*lh),t,font=f,fill=color,stroke_width=3,stroke_fill=(0,0,0))
    if flag_r:
        fl=Image.open(FLAG).convert('RGB');fw=int(sz*0.95);fl=fl.resize((fw,int(fw*fl.height/fl.width)));p=max(4,fw//18);pl=Image.new('RGB',(fl.width+2*p,fl.height+2*p),(255,255,255));pl.paste(fl,(p,p))
        w0=d.textlength(lines[0],font=f);tx=x+(bwid-w0)/2;ty=y+pad-sz*0.12+lh/2
        im.paste(pl,(int(tx+w0+(x+bwid-pad*0.6-(tx+w0)-pl.width)/2),int(ty-pl.height/2+sz*0.1)))
    return im
def flag(im,w,x,y):
    fl=Image.open(FLAG).convert('RGB');fl=fl.resize((w,int(w*fl.height/fl.width)));pad=max(5,w//20)
    pl=Image.new('RGB',(fl.width+2*pad,fl.height+2*pad),(255,255,255));pl.paste(fl,(pad,pad));im.paste(pl,(x,y-pl.height))
def long_thumb(photo,lines,color,out,fy=0.5):
    im=Image.open(photo).convert('RGB');W,H=1280,720
    r=max(W/im.width,H/im.height);im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    x=(im.width-W)//2;y=int((im.height-H)*fy);im=im.crop((x,y,x+W,y+H))
    im=box(im,lines,color,40,40,760,150,34,36,flag_r=True);im.save(out,quality=95)
def short_thumb(photo,lines,color,out,cx=None):
    W,H=1080,1920;im=Image.open(photo).convert('RGB');s=H/im.height
    im=im.resize((int(im.width*s),H),Image.LANCZOS)
    x=cx if cx is not None else (im.width-W)//2;x=max(0,min(x,im.width-W));im=im.crop((x,0,x+W,H))
    im=box(im,lines,color,40,40,820,150,40,40,flag_r=True);im.save(out,quality=95)
if __name__=='__main__':
    kind,photo,l1,l2,col,out=sys.argv[1:7];c=tuple(int(v) for v in col.split(','))
    cx=int(sys.argv[7]) if len(sys.argv)>7 else None
    (long_thumb(photo,[l1,l2],c,out) if kind=='long' else short_thumb(photo,[l1,l2],c,out,cx))

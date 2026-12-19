import glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter
A='/home/claude/work/bp/'
FONT='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
COL=(0,240,255)
def F(sz):
    f=ImageFont.truetype(FONT,sz)
    try: f.set_variation_by_name('Black')
    except Exception as e: print('var',e)
    return f
def photo(n): return Image.open(glob.glob(A+'all/g%03d_*.jpg'%n)[0]).convert('RGB')
def cover(im,W,H,fx=.5,fy=.5):
    s=max(W/im.width,H/im.height);im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS)
    x=int((im.width-W)*fx);y=int((im.height-H)*fy);return im.crop((x,y,x+W,y+H))
def diag(W,H,a,b,fa=.5,fb=.5,slant=0.18):
    ia=cover(photo(a),W,H,fa).convert('RGBA');ib=cover(photo(b),W,H,fb).convert('RGBA')
    m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m);s=int(W*slant)
    d.polygon([(W//2+s//2,0),(W,0),(W,H),(W//2-s//2,H)],fill=255)
    ia.paste(ib,(0,0),m);
    d=ImageDraw.Draw(ia);d.line([(W//2+s//2,0),(W//2-s//2,H)],fill=(255,255,255),width=6)
    return ia
def flagbox(fh,pad=6):
    fw=int(fh*4/3)+2*pad
    fi=Image.open(A+'assets/flag_do.png').convert('RGBA').resize((fw-2*pad,fh-2*pad),Image.LANCZOS)
    fb=Image.new('RGBA',(fw,fh),(255,255,255,255));fb.paste(fi,(pad,pad),fi);return fb
def draw_lines(im,lines,fs,y0,M,sw,flag_line=-1,right_flag=True,center=False):
    d=ImageDraw.Draw(im);W=im.width;f=F(fs);y=y0;gap=int(fs*0.12)
    for i,t in enumerate(lines):
        bb=d.textbbox((0,0),t,font=f);tw=bb[2]-bb[0];th=bb[3]-bb[1]
        d.text((M,y-bb[1]),t,font=f,fill=COL,stroke_width=sw,stroke_fill=(15,15,20))
        if i==flag_line:
            fb=flagbox(th);im.alpha_composite(fb,(M+tw+24,y))
        y+=th+gap
    return y
def fit(lines,maxw,flag_line,start,minsz=30):
    d=ImageDraw.Draw(Image.new('RGB',(10,10)));fs=start
    while fs>minsz:
        f=F(fs);ok=True
        for i,t in enumerate(lines):
            bb=d.textbbox((0,0),t,font=f);w=bb[2]-bb[0]+(24+int((bb[3]-bb[1])*4/3)+12 if i==flag_line else 0)
            if w>maxw: ok=False
        if ok: break
        fs-=2
    return fs
def long_thumb(out,a=0,b=105,top=True):
    W,H=1280,720;im=diag(W,H,a,b)
    lines=['BAHIA PRINCIPE EXPLORE','VS BARCELÓ BÁVARO PALACE']
    fs=fit(lines,W-80,1,70);print('long fs',fs)
    h=int(fs*0.72)*2+40
    draw_lines(im,lines,fs,30 if top else H-h-30,40,6,flag_line=1)
    im.convert('RGB').save(out,quality=94)
def short_thumb(out,n=68,top=True):
    W,H=1080,1920
    im=cover(photo(n),W,H).convert('RGBA')
    lines=['BAHIA PRINCIPE','EXPLORE','VS BARCELÓ','BÁVARO PALACE']
    fs=fit(lines,W-100,3,150);print('short fs',fs)
    draw_lines(im,lines,fs,110 if top else H-int(fs*0.75)*4-220,50,8,flag_line=3)
    im.convert('RGB').save(out,quality=94)
if __name__=='__main__':
    long_thumb(A+'thumb_long_v1.jpg');short_thumb(A+'thumb_short_v1.jpg')

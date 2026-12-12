import sys,glob,random
sys.path.insert(0,'/home/claude/work/rg/tools')
from PIL import Image,ImageFilter
import miniature_styles as M
A='/home/claude/work/rg/'
def photo(n): return glob.glob(A+'gal/g%03d_*.jpg'%n)[0]
def flag_img(w):
    im=Image.open(A+'flag_cr.png').convert('RGBA').resize((w,int(w*0.75)),Image.LANCZOS)
    pad=6;bg=Image.new('RGBA',(w+2*pad,im.height+2*pad),(255,255,255,255));bg.paste(im,(pad,pad),im)
    sh=Image.new('RGBA',(bg.width+30,bg.height+30),(0,0,0,0));sh.paste((0,0,0,140),(15,18,15+bg.width,18+bg.height));sh=sh.filter(ImageFilter.GaussianBlur(7))
    sh.alpha_composite(bg,(10,8));return sh.rotate(3,expand=True,resample=Image.BICUBIC)
def run(kind,n,a,b,out,style,pos=0.5):
    long=(kind=='long')
    st=M.make(style,photo(n),a,b,out,pos,False,(),False,False,long)
    im=Image.open(out).convert('RGBA');W,H=im.size
    fl=flag_img(250 if long else 200);im.alpha_composite(fl,(W-fl.width-30,24 if long else 60));im.convert('RGB').save(out,quality=92)
    print(kind,'style',st,M.NOMS[st],out);return st
if __name__=='__main__':
    run('long',78,'RIU GUANACASTE','FREE WATER PARK',A+'rg_thumb_long.jpg',random.randrange(1,7))
    run('short',62,'RIU GUANACASTE','OWN NIGHTCLUB',A+'rg_thumb_short.jpg',random.randrange(1,7),0.5)

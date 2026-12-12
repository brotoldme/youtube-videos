import sys,glob,random
sys.path.insert(0,'/home/claude/work/mar/tools')
from PIL import Image,ImageFilter
import miniature_styles as M
A='/home/claude/work/mar/'
def photo(n): return glob.glob(A+'gal/g%03d_*.jpg'%n)[0]
def flag_img(w):
    im=Image.open(A+'flag_do.png').convert('RGBA').resize((w,int(w*0.75)),Image.LANCZOS)
    pad=6;bg=Image.new('RGBA',(w+2*pad,im.height+2*pad),(255,255,255,255));bg.paste(im,(pad,pad),im)
    sh=Image.new('RGBA',(bg.width+30,bg.height+30),(0,0,0,0));sh.paste((0,0,0,140),(15,18,15+bg.width,18+bg.height));sh=sh.filter(ImageFilter.GaussianBlur(7))
    sh.alpha_composite(bg,(10,8));return sh.rotate(3,expand=True,resample=Image.BICUBIC)
def run(kind,n,a,b2,out,style,pos=0.5):
    long=(kind=='long')
    b=b2 if style in (2,4,9) else b2.replace('|',' ')
    if style==9: b=b2.title() if False else b2
    st=M.make(style,photo(n),a,b,out,pos,False,(),False,False,long)
    im=Image.open(out).convert('RGBA');W,H=im.size
    fl=flag_img(250 if long else 200);im.alpha_composite(fl,(W-fl.width-30,24 if long else 1500));im.convert('RGB').save(out,quality=92)
    print(kind,'style',st,M.NOMS[st],out);return st
if __name__=='__main__':
    sl=random.choice([1,2,3,4,5,6,9,9]);ss=2
    sty={9:('DOMINICAN REPUBLIC','Marien Puerto Plata|all-inclusive'),}
    def txt(s,l):
        if s==9: return ('MARIEN PUERTO PLATA','Dominican Republic|all-inclusive') if l else ('MARIEN PUERTO PLATA','Dinners included|all-inclusive')
        return ('MARIEN PUERTO PLATA','ALL-INCLUSIVE|HUGE POOL') if l else ('MARIEN|PUERTO PLATA','ALL-INCLUSIVE|3 DINNERS')
    a,b=txt(sl,True);run('long',76,a,b,A+'mar_thumb_long.jpg',sl)
    a,b=txt(ss,False);run('short',89,a,b,A+'mar_thumb_short.jpg',ss,0.5)

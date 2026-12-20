import json,os,sys,subprocess,re
from PIL import Image,ImageDraw,ImageFont
import concurrent.futures as cf
sys.path.insert(0,'/home/claude/work/sn/tools')
from photo_zoom import ZoomShot
D='/home/claude/work/dl/';SNA='/home/claude/work/sn/all/'
FONT='/home/claude/work/sn/assets/Anton.ttf'
YEL=(255,210,63);DARK=(30,26,34);WHITE=(255,255,255);RED=(217,30,30)
def font(s): return ImageFont.truetype(FONT,s)
P1='/mnt/user-data/uploads/c6907011-image.jpg';P2='/mnt/user-data/uploads/7ec2298e-image.jpg'
# ---- crops of the manchineel photo (16:9 windows) ----
def crop(name,src,box):
    o=D+f'crops/{name}.jpg'
    if not os.path.exists(o):
        im=Image.open(src).convert('RGB').crop(box);im.save(o,quality=95)
    return o
CR={'R1':crop('R1',P1,(0,700,1790,1707)),'A':crop('A',P1,(200,120,1790,1014)),'C':crop('C',P1,(600,1560,1790,2229)),
    'B':crop('B',P1,(690,860,1790,1479)),'D':crop('D',P1,(0,1000,1300,1731))}
# ---- scenes: (start, kind, src, ss, caption, chip) ; kind clip|photo ----
def sents(k):
    return json.load(open(D+'sents.json'))
S=json.load(open(D+'sents.json'));B=37.65
def T(k,i):  # start of i-th sentence of file k
    L=[s for s in S if s[0]==k];return L[i][2]+(B if k=='b' else 0)
LONG=[
 (0.0,'photo',SNA+'p023.jpg',0,'THE FIRST DAY OF YOUR ALL-INCLUSIVE',None),
 (3.5,'clip','arrive.mov',1.0,'5 THINGS NOT TO DO AT A RESORT',None),
 (7.0,'photo',SNA+'p060.jpg',0,'THE LAST ONE: ALMOST EVERYBODY DOES IT',None),
 (10.56,'photo',SNA+'p047.jpg',0,'THE FRONT ROW OF THE EVENING SHOW',"DON'T #1"),
 (13.17,'clip','applause.mp4',0.0,'THE TEAM PICKS VOLUNTEERS',"DON'T #1"),
 (17.2,'clip','stage.mp4',0.5,'AND YOU ARE ON STAGE',"DON'T #1"),
 (22.72,'photo',SNA+'p045.jpg',0,'YOUR PHONE AT THE SWIM-UP BAR',"DON'T #2"),
 (24.88,'clip','phone.mov',0.3,'WET HANDS + COCKTAIL = SPLASH',"DON'T #2"),
 (32.0,'photo',SNA+'p068.jpg',0,'THE RICE TRICK? A MYTH',"DON'T #2"),
 (37.65,'clip','dnd.mov',0.5,'THE DO NOT DISTURB SIGN, ALL DAY',"DON'T #3"),
 (44.0,'clip','maid.mp4',2.0,'ABOUT A DAY: STAFF MAY CHECK ON YOU',"DON'T #3"),
 (51.65,'photo',CR['R1'],0,'THE TREE WITH THE RED X',"DON'T #4"),
 (53.97,'photo',P2,0,'RED RING · RED BAND · WARNING SIGN',"DON'T #4"),
 (57.73,'photo',CR['A'],0,'THE MANCHINEEL TREE',"DON'T #4"),
 (63.65,'photo',CR['C'],0,'EVERY PART IS TOXIC',"DON'T #4"),
 (65.73,'clip','rain.mov',4.0,'RAINWATER FROM ITS LEAVES CAN BLISTER SKIN',"DON'T #4"),
 (72.53,'photo',CR['B'],0,'THE MOST DANGEROUS TREE IN THE WORLD',"DON'T #4"),
 (75.49,'photo',CR['D'],0,"DON'T PICK · TASTE · SHELTER",  "DON'T #4"),
 (80.13,'clip','cocktails.mp4',0.0,'TOO MUCH, ON ARRIVAL',"DON'T #5"),
 (86.53,'clip','sun.mp4',1.0,'ALCOHOL DRIES YOU OUT',"DON'T #5"),
 (90.93,'clip','water.mov',2.0,'WATER BETWEEN COCKTAILS',"DON'T #5"),
 (95.17,'photo',SNA+'p001.jpg',0,'THE START OF YOUR VACATION',"DON'T #5"),
 (98.93,'photo',SNA+'p000.jpg',0,'WHICH ONE WOULD HAVE CAUGHT YOU?',None),
]
LONG_END=B+63.634+1.3
def overlay(W,H,cap,chip,mode):
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im);lg=mode=='long'
    if chip:
        sz=44 if lg else 56;f=font(sz);tw=d.textlength(chip,font=f);px=28 if lg else 32
        x0=60 if lg else 50;y0=54 if lg else 90
        d.rounded_rectangle((x0,y0,x0+tw+2*px,y0+sz+30),14,fill=RED+(255,));d.text((x0+px,y0+10),chip,font=f,fill=WHITE)
    if cap:
        if lg:
            sz=84
            while sz>40 and d.textlength(cap,font=font(sz))>1500: sz-=2
            f=font(sz);tw=d.textlength(cap,font=f);y1=H-70;y0=y1-sz-56;x0=60
            d.rounded_rectangle((x0,y0,x0+tw+110,y1),20,fill=DARK+(215,));d.rounded_rectangle((x0,y0,x0+tw+110,y1),20,outline=YEL+(255,),width=3)
            bb=d.textbbox((0,0),cap,font=f);d.text((x0+(tw+110)/2-(bb[0]+bb[2])/2,(y0+y1)/2-(bb[1]+bb[3])/2),cap,font=f,fill=WHITE)
        else:
            sz=90;words=cap.split()
            while True:
                f=font(sz);lines=[cap]
                if d.textlength(cap,font=f)>900:
                    best=None
                    for k in range(1,len(words)):
                        a=' '.join(words[:k]);b=' '.join(words[k:]);m=max(d.textlength(a,font=f),d.textlength(b,font=f))
                        if best is None or m<best[0]: best=(m,[a,b])
                    lines=best[1]
                if max(d.textlength(l,font=f) for l in lines)<=900 or sz<=44: break
                sz-=2
            lh=sz+14;bw=max(d.textlength(l,font=f) for l in lines)+100;bh=lh*len(lines)+50
            x0=(W-bw)/2;y0=190;y1=y0+bh
            d.rounded_rectangle((x0,y0,x0+bw,y1),24,fill=DARK+(215,));d.rounded_rectangle((x0,y0,x0+bw,y1),24,outline=YEL+(255,),width=3)
            for i,l in enumerate(lines):
                bb=d.textbbox((0,0),l,font=f);d.text((x0+bw/2-(bb[0]+bb[2])/2,y0+25+i*lh+lh/2-(bb[1]+bb[3])/2),l,font=f,fill=WHITE)
    return im
def build(tag,scenes,end,mode,W,H):
    jobs=[];lst=[];meta=[]
    fr=lambda t:round(t*30)
    starts=[s[0] for s in scenes]+[end]
    for i,s in enumerate(scenes):
        n=fr(starts[i+1])-fr(starts[i]);dur=n/30
        meta.append(dict(i=i,start=starts[i],dur=round(dur,3),src=os.path.basename(str(s[2])),cap=s[4]))
        ovp=D+f'ov/{tag}{i:02d}.png';overlay(W,H,s[4],s[5],mode).save(ovp)
        out=D+f'seg/{tag}{i:02d}.mp4'
        if s[1]=='clip':
            ve=['-ss',str(s[3]),'-t',f'{dur:.3f}','-i',D+'raw/'+s[2]]
            if mode=='long': vf='scale=1920:1080:flags=lanczos,setsar=1,fps=30'
            else:
                cx=s[6] if len(s)>6 else 0.5
                vf=f'crop=ih*9/16:ih:(iw-ih*9/16)*{cx}:0,scale=1080:1920:flags=lanczos,setsar=1,fps=30'
            fc=f'[0:v]{vf}[v];[v][1:v]overlay=0:0:format=auto,format=yuv420p[o]'
            cmd=['ffmpeg','-loglevel','error','-y']+ve+['-loop','1','-t',f'{dur:.3f}','-i',ovp,'-filter_complex',fc,'-map','[o]','-t',f'{dur:.3f}','-r','30','-c:v','libx264','-preset','veryfast','-crf','18','-an',out]
        else:
            per=dur;d_=min(0.05,0.010*per);zz=(1.0,1.0+d_) if i%2==0 else (1.0+d_,1.0)
            zc=D+f'clips/{mode}_{os.path.basename(s[2])[:-4]}_{per:.2f}_{i}.mp4'
            def mk(p=s[2],per=per,zz=zz,zc=zc):
                if not os.path.exists(zc): ZoomShot(p,per+0.1,mode,zz,(0.5,0.5,0.5,0.5),(0.5,0.5)).render(zc,crf=16)
            mk()
            fc='[0:v]setsar=1[v];[v][1:v]overlay=0:0:format=auto,format=yuv420p[o]'
            cmd=['ffmpeg','-loglevel','error','-y','-i',zc,'-loop','1','-t',f'{dur:.3f}','-i',ovp,'-filter_complex',fc,'-map','[o]','-t',f'{dur:.3f}','-r','30','-c:v','libx264','-preset','veryfast','-crf','18','-an',out]
        jobs.append((cmd,out));lst.append(out)
    def run(j):
        r=subprocess.run(j[0],capture_output=True,text=True);return j[1],r.returncode,r.stderr[-300:]
    with cf.ThreadPoolExecutor(2) as ex:
        for o,rc,e in ex.map(run,jobs):
            if rc: print('FAIL',o,e)
    open(D+f'list_{tag}.txt','w').write(''.join(f"file '{x}'\n" for x in lst))
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',D+f'list_{tag}.txt','-c','copy',D+f'v_{tag}.mp4'],check=True)
    json.dump(meta,open(D+f'plan_{tag}.json','w'),indent=1)
if __name__=='__main__':
    if sys.argv[1]=='long': build('l',LONG,LONG_END,'long',1920,1080)

CR['V1']=crop('V1',P1,(850,640,1750,2240))
SHORT=[
 (0.0,'photo',SNA+'p060.jpg',0,'THE FIRST DAY IS THE BIGGEST MISTAKE',None),
 (4.48,'clip','arrive.mov',1.0,'5 THINGS NOT TO DO',None,0.3),
 (6.72,'clip','stage.mp4',0.5,'THE FRONT ROW OF THE SHOW',"DON'T #1",0.78),
 (10.8,'clip','phone.mov',0.3,'PHONE AT THE SWIM-UP BAR',"DON'T #2",0.62),
 (14.0,'photo',SNA+'p045.jpg',0,'WET HANDS + COCKTAIL = SPLASH',"DON'T #2"),
 (16.56,'clip','dnd.mov',0.5,'THE DO NOT DISTURB SIGN',"DON'T #3",0.6),
 (19.32,'photo',P1,0,'THE TREE WITH THE RED X',"DON'T #4"),
 (23.3,'photo',CR['V1'],0,'THE MANCHINEEL: EVERY PART IS TOXIC',"DON'T #4"),
 (26.08,'clip','cocktails.mp4',0.0,'TOO MUCH, ON ARRIVAL',"DON'T #5",0.5),
 (28.16,'clip','sun.mp4',1.0,'FREE DRINKS + SUN + LONG TRIP',"DON'T #5",0.85),
 (31.36,'photo',SNA+'p000.jpg',0,'SEE ALL FIVE ON MY CHANNEL',None),
]
SHORT_END=32.72+1.3
if __name__=='__main__' and sys.argv[1]=='short': build('s',SHORT,SHORT_END,'short',1080,1920)

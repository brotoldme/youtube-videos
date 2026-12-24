import json,os,sys,subprocess,glob,random,hashlib
import concurrent.futures as cf
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import cmp_scenes as SC
from cmp_texts import LONG,SHORT,CALLS,VFILE
A='/home/claude/work/cmp/';FONT=A+'assets/Anton.ttf'
YEL=(255,210,63);DARK=(30,26,34);WHITE=(255,255,255);RED=(217,30,30);RED2=(255,46,59)
EXC={25,30,33,34,47,84}|{1000+x for x in (38,4,101,25,15,22,9,65,71,74,99,63,49,13,23,6,12,27,48)}
THEMES=dict(
 caer=[42,40,43,1,5,18,28,29,41,87],cpool=[44,87,88,89,77,79,27,90,91,92,86,85],cbeach=[24,9,85,79,4,43,27],
 cfood=[8,46,23,32,49,16,48],cnight=[7,20,16,45,32],cspa=[11,17,90,91,92,45],
 croom=[2,21,31,36,37,38,39,61,62,64,65,66,67,68,69,70,71,72,73,75,76,82,83,93,94,96,97,98,6,12,19,60],
 laer=[1000,1003,1030,1043,1017,1046,1026,1064,1045],lpool=[1068,1069,1070,1072,1079,1076,1086,1085,1075,1087,1081,1078,1084,1077,1044,1029,1082,1088],
 lbeach=[1080,1008,1016,1035,1031,1067,1064,1030],lfood=[1052,1053,1010,1020,1051,1050,1054,1090,1094,1058,1092,1095,1096],
 lnight=[1083,1028,1021,1034,1058,1098,1011,1032,1047],
 lroom=[1001,1039,1040,1057,1036,1002,1041,1059,1042,1060,1100,1102,1061,1062,1082,1019],
 any=[x for x in list(range(1,100))+[1000+y for y in range(0,104)]])
def photo(n):
    return ('/home/claude/work/ip/all/p%03d.jpg'%(n-1000)) if n>=1000 else ('/home/claude/work/ibc/all/p%03d.jpg'%n)
HASH={}
def h(n):
    if n not in HASH: HASH[n]=hashlib.md5(Image.open(photo(n)).convert('L').resize((16,16)).tobytes()).hexdigest()
    return HASH[n]
def font(sz): return ImageFont.truetype(FONT,sz)
def fit(d,text,maxw,sz,minsz=34):
    while sz>minsz and d.textlength(text,font=font(sz))>maxw: sz-=2
    return sz
def rrect(d,xy,r,fill): d.rounded_rectangle(xy,r,fill=fill)
def flag_img(w):
    im=Image.open(A+'assets/flag_mx.png').convert('RGBA').resize((w,int(w*0.75)),Image.LANCZOS)
    pad=6;bg=Image.new('RGBA',(w+2*pad,im.height+2*pad),(255,255,255,255));bg.paste(im,(pad,pad),im)
    sh=Image.new('RGBA',(bg.width+30,bg.height+30),(0,0,0,0));sh.paste((0,0,0,140),(15,18,15+bg.width,18+bg.height));sh=sh.filter(ImageFilter.GaussianBlur(7))
    sh.alpha_composite(bg,(10,8));return sh.rotate(3,expand=True,resample=Image.BICUBIC)
XF=dict(SC.FX);STYLE=None;STRICT=False;SEGS=[]
def overlay(W,Hh,cap,chip=None,big=False,mode='long',title=None,flag=False):
    chip=None
    im=Image.new('RGBA',(W,Hh),(0,0,0,0));d=ImageDraw.Draw(im);s=W/1920 if mode=='long' else W/1080
    if chip:
        sz=int(44*s) if mode=='long' else 52;f=font(sz);tw=d.textlength(chip,font=f);px=int(28*s) if mode=='long' else 30
        x0=int(60*s) if mode=='long' else 50;y0=int(54*s) if mode=='long' else 70
        rrect(d,(x0,y0,x0+tw+2*px,y0+sz+30),14,RED+(255,));d.text((x0+px,y0+10),chip,font=f,fill=WHITE)
    if title:
        f1=font(int(84*s) if mode=='long' else 110);lines=title
        y=int(54*s) if mode=='long' else 160;x=int(60*s) if mode=='long' else 50
        bw=max(d.textlength(l,font=f1) for l in lines);lh=int(98*s) if mode=='long' else 120
        rrect(d,(x-16,y-10,x+bw+40,y+lh*len(lines)+12),18,DARK+(225,))
        for i,l in enumerate(lines): d.text((x+10,y+i*lh),l,font=f1,fill=RED2 if i==0 else WHITE)
    if flag:
        fl=flag_img(250 if mode=='long' else 200);im.alpha_composite(fl,(W-fl.width-40,30))
    if cap:
        if mode=='long':
            maxw=1500;sz=fit(d,cap,maxw,110 if big else 84);f=font(sz);tw=d.textlength(cap,font=f)
            y1=Hh-70;bh=sz+56;y0=y1-bh
            if STYLE=='Y':
                x0=60;rrect(d,(x0,y0,x0+tw+110,y1),20,DARK+(215,));d.rounded_rectangle((x0,y0,x0+tw+110,y1),20,outline=YEL+(255,),width=3);bb=d.textbbox((0,0),cap,font=f);d.text((x0+(tw+110)/2-(bb[0]+bb[2])/2,(y0+y1)/2-(bb[1]+bb[3])/2),cap,font=f,fill=YEL if big else WHITE)
            elif STYLE=='A':
                x0=60;rrect(d,(x0,y0,x0+tw+110,y1),20,DARK+(228,));rrect(d,(x0,y0,x0+16,y1),8,RED+(255,));d.text((x0+50,y0+22),cap,font=f,fill=YEL if big else WHITE)
            elif STYLE=='B':
                d.rectangle((0,y0-10,W,Hh-40),fill=DARK+(215,));d.rectangle((0,y0-10,W,y0-2),fill=RED+(255,));d.text((60,y0+16),cap,font=f,fill=YEL if big else WHITE)
            else:
                x0=(W-tw-120)/2;rrect(d,(x0,y0,x0+tw+120,y1),bh//2,RED+(240,));d.text((x0+60,y0+20),cap,font=f,fill=WHITE)
        else:
            maxw=900;words=cap.split();sz=104 if big else 90
            while True:
                f=font(sz);lines=[cap]
                if d.textlength(cap,font=f)>maxw:
                    best=None;toks=cap.split(' · ')
                    seq=toks if len(toks)>1 else words;j=' · ' if len(toks)>1 else ' '
                    for k in range(1,len(seq)):
                        a=j.join(seq[:k]);b=j.join(seq[k:]);m=max(d.textlength(a,font=f),d.textlength(b,font=f))
                        if best is None or m<best[0]: best=(m,[a,b])
                    lines=best[1] if best else [cap]
                if max(d.textlength(l,font=f) for l in lines)<=maxw or sz<=44: break
                sz-=2
            lh=sz+14;bw=max(d.textlength(l,font=f) for l in lines)+100;bh=lh*len(lines)+50
            x0=(W-bw)/2;y0=((160+120*len(title)+70) if title else 170);y1=y0+bh
            if STYLE=='Y':
                rrect(d,(x0,y0,x0+bw,y1),24,DARK+(215,));d.rounded_rectangle((x0,y0,x0+bw,y1),24,outline=YEL+(255,),width=3)
                for i,l in enumerate(lines):
                    bb=d.textbbox((0,0),l,font=f);d.text((x0+bw/2-(bb[0]+bb[2])/2,y0+(bh-lh*len(lines))/2+i*lh+lh/2-(bb[1]+bb[3])/2),l,font=f,fill=YEL if big else WHITE)
            elif STYLE=='C':
                rrect(d,(x0,y0,x0+bw,y1),50,RED+(240,))
                for i,l in enumerate(lines): d.text((x0+(bw-d.textlength(l,font=f))/2,y0+22+i*lh),l,font=f,fill=WHITE)
            else:
                rrect(d,(x0,y0,x0+bw,y1),24,DARK+(228,));rrect(d,(x0,y0,x0+14,y1),7,RED+(255,))
                for i,l in enumerate(lines): d.text((x0+52,y0+22+i*lh),l,font=f,fill=YEL if big else WHITE)
    return im

def add_tag(im,pn,mode,flag):
    d=ImageDraw.Draw(im);name='CANCÚN' if pn<1000 else 'PARAÍSO LINDO'
    col=(40,200,255) if pn<1000 else (255,150,30)
    long_=mode=='long';sz=40 if long_ else 50;f=font(sz);tw=d.textlength(name,font=f);px=24
    W=im.width;x1=W-(60 if long_ else 40);x0=x1-tw-2*px-16
    y0=(54 if long_ else 70)+((250 if long_ else 190) if flag else 0)
    rrect(d,(x0,y0,x1,y0+sz+26),14,DARK+(232,));rrect(d,(x0,y0,x0+12,y0+sz+26),6,col+(255,))
    d.text((x0+px+6,y0+9),name,font=f,fill=WHITE)
import sys as _s;_s.path.insert(0,'/home/claude/work/cmp/tools')
from photo_zoom import ZoomShot
def mkclip(p,per,mode,k,flip):
    nm=A+'clips/%s_%s_%.2f_%d_%d.mp4'%(mode,os.path.basename(p)[:-4],per,k,flip)
    if not os.path.exists(nm):
        d=min(0.05,0.010*per);zz=(1.0,1.0+d) if (k%2==0)!=flip else (1.0+d,1.0)
        foc=(XF.get(os.path.basename(p),0.5),0.5) if mode!='long' else (0.5,0.5)
        ZoomShot(p,per+0.1,mode,zz,(0.5,0.5,0.5,0.5),foc).render(nm,crf=16)
    return nm
def seg_cmd(photos,T,ovpng,out,W,Hh,mode,nofade=False,flip=False):
    n=len(photos);per=T/n;fc=[];ins=[]
    for i,p in enumerate(photos):
        ins+=['-i',mkclip(p,per,mode,i,flip)]
        fc.append(f"[{i}:v]setsar=1[v{i}]")
    cat=''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0[vv]'
    ins+=['-loop','1','-t',f'{T:.3f}','-i',ovpng]
    ovf="format=rgba" if nofade else "format=rgba,fade=in:st=0.12:d=0.3:alpha=1"
    fc+=[cat,f"[{n}:v]{ovf}[ov]","[vv][ov]overlay=0:0:shortest=1,format=yuv420p[vo]"]
    return ['ffmpeg','-loglevel','error','-y']+ins+['-filter_complex',';'.join(fc),'-map','[vo]','-t',f'{T:.3f}','-r','30','-c:v','libx264','-preset','veryfast','-crf','20','-an',out]
P=json.load(open(A+'pieces.json'))
def take(res,theme,n,used,usedh):
    out=[]
    cand=[p for p in res]+([] if STRICT else [p for p in THEMES[theme] if p not in res])
    for p in cand:
        if p in used or p in EXC or h(p) in usedh: continue
        out.append(p);used.add(p);usedh.add(h(p))
        if len(out)==n: break
    if not out and theme!='any': return take(res,'any',n,used,usedh)
    if not out: raise SystemExit(f'pas de photo pour {res} {theme}')
    return out
def build(tag,mode,W,Hh,padpart,padlast):
    used=set();usedh=set()
    for dd in (f'segB_{tag}',f'ovB_{tag}',f'aud_{tag}'): os.makedirs(A+dd,exist_ok=True)
    plan=[];jobs=[];alist=[];t=0.0;si=0
    if mode=='long':
        parts=[];[parts.append(l[0]) for l in LONG if l[0] not in parts]
        groups=[(p,[i for i,l in enumerate(LONG) if l[0]==p]) for p in parts]
        # map part -> call + piece index
        seq=[]
        for ck,ps in CALLS.items():
            idx=[i for i,l in enumerate(LONG) if l[0] in ps]
            for j,i in enumerate(idx): seq.append((i,ck,j))
        pm={i:(ck,j) for i,ck,j in seq}
    else:
        groups=[('short',list(range(len(SHORT))))];pm={i:('short',i) for i in range(len(SHORT))}
    tm=0
    for gi,(part,ids) in enumerate(groups):
        pad=padlast if gi==len(groups)-1 else padpart
        pieces=[]
        # all ids in one group are in same call
        ck=pm[ids[0]][0]
        fcs=[];wav=A+f'aud_{tag}/{part}.wav'
        for q,i in enumerate(ids):
            c,j=pm[i];assert c==ck
            st,en,gap=P[ck][j];pieces.append((st,en,gap))
            fcs.append(f"[0:a]atrim={st:.3f}:{en:.3f},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.012,afade=t=out:st={max(en-st-0.02,0):.3f}:d=0.02,apad=pad_dur={gap:.3f}[a{q}]")
        fcs.append(''.join(f'[a{q}]' for q in range(len(ids)))+f"concat=n={len(ids)}:v=0:a=1,apad=pad_dur={pad:.3f}[out]")
        subprocess.run(['ffmpeg','-loglevel','error','-y','-i',A+'voice/'+VFILE[ck]+'.mp3','-filter_complex',';'.join(fcs),'-map','[out]','-ar','48000','-ac','2',wav],check=True)
        alist.append(wav)
        for q,i in enumerate(ids):
            if mode=='long': s=SC.L[i];cap,chip,res,theme,ex=s[2],s[3],s[4],s[5],dict(s[6])
            else: s=SC.S[i];cap,res,theme,ex=s[0],s[1],s[2],dict(s[3]);chip=None
            pp=ex.pop('per')
            d=(pieces[q][1]-pieces[q][0])+pieces[q][2]+(pad if q==len(ids)-1 else 0)
            dq=round((t+d)*30)/30-round(t*30)/30;t=round(t*30)/30;d=dq
            n=max(1,round(d/pp))
            
            phs=take(res,theme,(min(n,len(res)) if mode=='short' else min(n,len(res)+4)),used,usedh)
            if mode=='short' and i==len(ids)-1: phs=phs[:1]
            k=f'{tag}{si:02d}';si+=1
            tot=round(d*30);base=tot//len(phs);rem=tot-base*len(phs)
            for q2,pn in enumerate(phs):
                fr2=base+(1 if q2<rem else 0)
                kk=f'{k}_{q2}'
                ovp=A+f'ovB_{tag}/{kk}.png';im2=overlay(W,Hh,cap,chip=chip,mode=mode,**ex);(None if (ex.get('title') and mode!='long') else add_tag(im2,pn,mode,bool(ex.get('flag'))))
                im2.save(ovp)
                out=A+f'segB_{tag}/{kk}.mp4'
                jobs.append((kk,seg_cmd([photo(pn)],fr2/30,ovp,out,W,Hh,mode,nofade=(i==0 or q2>0),flip=(q2%2==1)),out))
                SEGS.append(f'segB_{tag}/{kk}.mp4')
            plan.append(dict(k=k,part=part,idx=i,start=round(t,3),dur=round(d,3),photos=phs,caption=cap));t+=d
    return plan,jobs,alist,t
def run(j):
    k,cmd,out=j
    if os.path.exists(out) and os.path.getsize(out)>1000: return k,0,''
    r=subprocess.run(cmd,capture_output=True,text=True);return k,r.returncode,r.stderr[-300:]
def finish(plan,jobs,alist,tag,name,workers):
    with cf.ThreadPoolExecutor(workers) as ex:
        for k,rc,err in ex.map(run,jobs):
            if rc: print(k,'FAIL',err,flush=True)
    open(A+f'list_{tag}.txt','w').write(''.join(f"file '{s}'\n" for s in SEGS))
    open(A+f'alist_{tag}.txt','w').write(''.join(f"file '{a}'\n" for a in alist))
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',A+f'list_{tag}.txt','-c','copy',A+f'v_{tag}.mp4'],check=True)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',A+f'alist_{tag}.txt','-c:a','pcm_s16le',A+f'araw_{tag}.wav'],check=True)
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',A+f'araw_{tag}.wav','-af','loudnorm=I=-15:TP=-1.6:LRA=7:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    import re as _re;js=json.loads(r[r.rfind('{'):r.rfind('}')+1])
    flt=f"loudnorm=I=-15:TP=-1.6:LRA=7:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true"
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',A+f'araw_{tag}.wav','-af',flt,'-ar','48000','-c:a','pcm_s16le',A+f'a_{tag}.wav'],check=True)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',A+f'v_{tag}.mp4','-i',A+f'a_{tag}.wav','-c:v','copy','-c:a','aac','-b:a','160k','-shortest',A+name],check=True)
    print('DONE',name,flush=True)
if __name__=='__main__':
    which=sys.argv[1]
    if which=='short':
        STYLE='Y';STRICT=True;EXC.clear();EXC.update({25,30,33,34,47})
        plan,jobs,al,t=build('s','short',1080,1920,0,2.3)
        json.dump(plan,open(A+'plan_short.json','w'),indent=1);print('short',round(t,1),flush=True)
        if len(sys.argv)>2 and sys.argv[2]=='plan': sys.exit()
        finish(plan,jobs,al,'s','cmp_short.mp4',2)
    else:
        random.seed(os.environ.get('SEED','1218'));STYLE='Y';print('caption style',STYLE)
        plan,jobs,al,t=build('l','long',1920,1080,0.3,1.3)
        allp=[p for x in plan for p in x['photos']];assert len(allp)==len(set(allp)),'doublon'
        json.dump(plan,open(A+'plan_long.json','w'),indent=1);print('long',round(t,1),len(allp),flush=True)
        if len(sys.argv)>2 and sys.argv[2]=='plan': sys.exit()
        finish(plan,jobs,al,'l','cmp_long.mp4',2)

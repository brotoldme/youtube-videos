import json,os,sys,subprocess,glob
import numpy as np
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont,ImageFilter
A='/home/claude/work/mar/'
sys.path.insert(0,A);sys.path.insert(0,A+'tools')
import mar_scenes as SC
from photo_zoom import ZoomShot
FONT='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
YEL=(255,210,63);DARK=(30,26,34);WHITE=(255,255,255);RED=(217,30,30);RED2=(255,46,59)
def photo(n):
    f=glob.glob(A+'gal/g%03d_*.jpg'%n);assert f,n;return f[0]
def font(sz): return ImageFont.truetype(FONT,sz)
def fit(d,text,maxw,sz,minsz=34):
    while sz>minsz and d.textlength(text,font=font(sz))>maxw: sz-=2
    return sz
def rrect(d,xy,r,fill): d.rounded_rectangle(xy,r,fill=fill)
def flag_img(w):
    im=Image.open(A+'flag_do.png').convert('RGBA').resize((w,int(w*0.75)),Image.LANCZOS)
    pad=6;bg=Image.new('RGBA',(w+2*pad,im.height+2*pad),(255,255,255,255));bg.paste(im,(pad,pad),im)
    sh=Image.new('RGBA',(bg.width+30,bg.height+30),(0,0,0,0));sh.paste((0,0,0,140),(15,18,15+bg.width,18+bg.height));sh=sh.filter(ImageFilter.GaussianBlur(7))
    sh.alpha_composite(bg,(10,8));return sh.rotate(3,expand=True,resample=Image.BICUBIC)
def overlay(W,Hh,cap,chip=None,big=False,mode='long',title=None,flag=False):
    im=Image.new('RGBA',(W,Hh),(0,0,0,0));d=ImageDraw.Draw(im);s=W/1920 if mode=='long' else W/1080
    if chip:
        sz=int(44*s) if mode=='long' else 52;f=font(sz);tw=d.textlength(chip,font=f);px=int(28*s) if mode=='long' else 30
        x0=int(60*s) if mode=='long' else 50;y0=int(54*s) if mode=='long' else 70
        rrect(d,(x0,y0,x0+tw+2*px,y0+sz+30),14,RED+(255,));d.text((x0+px,y0+10),chip,font=f,fill=WHITE)
    if title:
        f1=font(int(84*s) if mode=='long' else 92);lines=title
        y=int(54*s) if mode=='long' else 160;x=int(60*s) if mode=='long' else 50
        bw=max(d.textlength(l,font=f1) for l in lines);lh=int(98*s) if mode=='long' else 104
        rrect(d,(x-16,y-10,x+bw+40,y+lh*len(lines)+12),18,DARK+(225,))
        for i,l in enumerate(lines): d.text((x+10,y+i*lh),l,font=f1,fill=RED2 if i==0 else WHITE)
    if flag:
        fl=flag_img(250 if mode=='long' else 200);im.alpha_composite(fl,(W-fl.width-40,30))
    if cap:
        if mode=='long':
            maxw=1560;sz=fit(d,cap,maxw,110 if big else 84);f=font(sz);tw=d.textlength(cap,font=f)
            x0=60;y1=Hh-70;bh=sz+56;y0=y1-bh
            rrect(d,(x0,y0,x0+tw+110,y1),20,DARK+(228,));rrect(d,(x0,y0,x0+16,y1),8,RED+(255,))
            d.text((x0+50,y0+22),cap,font=f,fill=YEL if big else WHITE)
        else:
            maxw=900;words=cap.split();sz=104 if big else 90;lines=[cap]
            while True:
                f=font(sz);lines=[cap]
                if d.textlength(cap,font=f)>maxw:
                    best=None;toks=cap.split(' · ')
                    if len(toks)>1:
                        for k in range(1,len(toks)):
                            a=' · '.join(toks[:k]);b=' · '.join(toks[k:]);m=max(d.textlength(a,font=f),d.textlength(b,font=f))
                            if best is None or m<best[0]: best=(m,[a,b])
                    else:
                        for k in range(1,len(words)):
                            a=' '.join(words[:k]);b=' '.join(words[k:]);m=max(d.textlength(a,font=f),d.textlength(b,font=f))
                            if best is None or m<best[0]: best=(m,[a,b])
                    lines=best[1] if best else [cap]
                if max(d.textlength(l,font=f) for l in lines)<=maxw or sz<=44: break
                sz-=2
            lh=sz+14;bw=max(d.textlength(l,font=f) for l in lines)+100;bh=lh*len(lines)+50
            x0=(W-bw)/2;y1=Hh-300;y0=y1-bh
            rrect(d,(x0,y0,x0+bw,y1),24,DARK+(228,));rrect(d,(x0,y0,x0+14,y1),7,RED+(255,))
            for i,l in enumerate(lines): d.text((x0+52,y0+22+i*lh),l,font=f,fill=YEL if big else WHITE)
    return im
FPS=30
def seg_job(args):
    k,photos,fx,frames,ovpng,out,W,Hh,mode,nofade=args
    if os.path.exists(out) and os.path.getsize(out)>1000: return k,0,[]
    n=len(photos);base=frames//n;rem=frames%n;fr=[base+(1 if i<rem else 0) for i in range(n)]
    ovf="format=rgba" if nofade else "format=rgba,fade=in:st=0.12:d=0.3:alpha=1"
    cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{Hh}','-r','30','-i','-','-loop','1','-i',ovpng,
         '-filter_complex',f"[1:v]{ovf}[ov];[0:v][ov]overlay=0:0:shortest=1,format=yuv420p[vo]",'-map','[vo]','-frames:v',str(frames),'-r','30',
         '-c:v','libx264','-preset','veryfast','-crf','19','-an',out]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE);metas=[]
    for i,(ph,nf) in enumerate(zip(photos,fr)):
        dz=0.08 if nf>=60 else round(nf*0.0007,4);zm=(1.0,1+dz) if i%2==0 else (1+dz,1.0)
        pan=(0.5,0.5,0.5,0.5)
        if mode=='long' and n==1 and nf>=150:
            zz=1+min(0.2,nf/30*0.024);zm=(1.0,zz) if (int(k[1:])%2==0) else (zz,1.0)
            pan=(0.25,0.5,0.75,0.5) if (int(k[1:])%4<2) else (0.75,0.5,0.25,0.5)
        shot=ZoomShot(photo(ph),nf/FPS,mode,zoom=zm,pan=pan,focus=(fx.get(ph,0.5),0.5) if mode=='short' else (0.5,0.5))
        assert shot.n==nf,(shot.n,nf)
        metas.append(dict(shot.meta,photo=ph))
        for img in shot.frames(workers=1): p.stdin.write(img.tobytes())
        del shot
    p.stdin.close();rc=p.wait()
    return k,rc,metas
AN=json.load(open(A+'ana.json'))
SR_=44100
def envp(path,sr=16000):
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',path,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,dtype=np.float32)
    FR=int(sr*0.005);n=len(x)//FR
    return 20*np.log10(np.sqrt((x[:n*FR].reshape(n,FR)**2).mean(1))+1e-9)
def snap(e,b,win=0.40,thr=-50):
    out=[];info=[]
    for i in range(len(b)-1):
        mid=(b[i][1]+b[i+1][0])/2
        lo=int(max(0,mid-win)/0.005);hi=min(len(e),int((mid+win)/0.005));seg=e[lo:hi];q=seg<thr
        best=None;run=0
        for j,v in enumerate(q):
            if v:
                run+=1
                if best is None or run>best[1]: best=(j-run+1,run)
            else: run=0
        if best and best[1]>=3: c=(lo+best[0]+best[1]/2)*0.005;kind='silence %d ms'%(best[1]*5)
        else: j=int(seg.argmin());c=(lo+j)*0.005;kind='no silence (min %.0f dB)'%seg.min()
        out.append(c);info.append((i,round(c,3),kind))
    return out,info
INFO={}
def build(tag,mode,parts,scenes,W,Hh,padpart,padlast,per):
    used=set()
    for dd in (f'seg_{tag}',f'ov_{tag}',f'aud_{tag}'): os.makedirs(A+dd,exist_ok=True)
    plan=[];jobs=[];alist=[];t=0.0;si=0
    for pi,part in enumerate(parts):
        r=AN[part];e=envp(r['wav']);b=r['b']
        cs,info=snap(e,b);INFO[part]=info
        a0=max(0.0,r['first']-0.05);a1=min(r['dur'],r['last']+0.18)
        T=[a0]+cs+[a1]
        pad=padlast if pi==len(parts)-1 else padpart
        wav=A+f'aud_{tag}/{part}.wav'
        fc=f"[0:a]atrim={a0:.3f}:{a1:.3f},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.02,afade=t=out:st={max(a1-a0-0.05,0):.3f}:d=0.05,loudnorm=I=-21.3:TP=-1.5:LRA=7,alimiter=limit=0.97,apad=pad_dur={pad:.3f}[out]"
        subprocess.run(['ffmpeg','-loglevel','error','-y','-i',r['wav'],'-filter_complex',fc,'-map','[out]','-ar','48000','-ac','2',wav],check=True)
        alist.append(wav)
        sc=[s for s in scenes if (s[0]==part if mode=='long' else True)]
        assert len(sc)==len(b),(part,len(sc),len(b))
        for i,s in enumerate(sc):
            if mode=='long': cap,chip,res,ex=s[2],s[3],s[4],dict(s[5])
            else: cap,res,ex=s[1],s[2],dict(s[3]);chip=None
            pp=ex.pop('per',per)
            d=(T[i+1]-T[i])+(pad if i==len(sc)-1 else 0)
            dq=round((t+d)*30)/30-round(t*30)/30;t=round(t*30)/30;d=dq
            if mode=='short': used=set()
            n=max(1,round(d/pp));n=1 if (mode=='short' and i==len(sc)-1) else n;n=min(n,len(res));phs=res[:n]
            k=f'{tag}{si:02d}';si+=1
            ovp=A+f'ov_{tag}/{k}.png';overlay(W,Hh,cap,chip=chip,mode=mode,**ex).save(ovp)
            out=A+f'seg_{tag}/{k}.mp4'
            jobs.append((k,phs,SC.FX if mode=='short' else {},round(d*30),ovp,out,W,Hh,mode,(i==0 and pi==0)))
            plan.append(dict(k=k,part=part,start=round(t,3),dur=round(d,3),photos=phs,caption=cap,unused=[p for p in res if p not in phs]));t+=d
    return plan,jobs,alist,t
def finish(plan,jobs,alist,tag,name,workers):
    metas=[]
    with Pool(workers) as pool:
        for k,rc,m in pool.imap_unordered(seg_job,jobs):
            if rc: print(k,'FAIL',flush=True)
            metas+=m
    json.dump(metas,open(A+f'zoom_meta_{tag}.json','w'),indent=1)
    open(A+f'list_{tag}.txt','w').write(''.join(f"file 'seg_{tag}/{p['k']}.mp4'\n" for p in plan))
    open(A+f'alist_{tag}.txt','w').write(''.join(f"file '{a}'\n" for a in alist))
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',A+f'list_{tag}.txt','-c','copy',A+f'v_{tag}.mp4'],check=True)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',A+f'alist_{tag}.txt','-c','pcm_s16le',A+f'a_{tag}.wav'],check=True)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',A+f'v_{tag}.mp4','-i',A+f'a_{tag}.wav','-c:v','copy','-c:a','aac','-b:a','160k','-shortest',A+name],check=True)
    print('DONE',name,flush=True)
if __name__=='__main__':
    which=sys.argv[1];L=SC.L;S=SC.S
    if which=='short':
        plan,jobs,al,t=build('s','short',['short'],S,1080,1920,0,1.0,3.2)
        json.dump(plan,open(A+'plan_short.json','w'),indent=1);print('short',round(t,1),flush=True)
        json.dump(INFO,open(A+'cutinfo_short.json','w'))
        if len(sys.argv)>2 and sys.argv[2]=='plan': sys.exit()
        finish(plan,jobs,al,'s','mar_short_raw.mp4',2)
    else:
        plan,jobs,al,t=build('l','long',['a','b','c'],L,1920,1080,0.7,1.3,4.5)
        allp=[p for x in plan for p in x['photos']];assert len(allp)==len(set(allp)),'doublon'
        json.dump(plan,open(A+'plan_long.json','w'),indent=1);print('long',round(t,1),len(allp),flush=True)
        json.dump(INFO,open(A+'cutinfo_long.json','w'))
        if len(sys.argv)>2 and sys.argv[2]=='plan': sys.exit()
        finish(plan,jobs,al,'l','mar_long_raw.mp4',2)

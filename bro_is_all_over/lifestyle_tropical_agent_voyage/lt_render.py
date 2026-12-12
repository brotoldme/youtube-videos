import json,os,sys,subprocess,glob
import concurrent.futures as cf
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,'/home/claude/work/lt')
import lt_scenes as SC
A='/home/claude/work/lt/'
FONT=A+'Anton.ttf'
YEL=(255,210,63);DARK=(30,26,34);WHITE=(255,255,255);RED=(217,30,30)
def photo(n):
    f=glob.glob(A+'gal/g%03d_*.jpg'%n);assert f,n;return f[0]
def font(sz): return ImageFont.truetype(FONT,sz)
def fit(d,text,maxw,sz,minsz=34):
    while sz>minsz and d.textlength(text,font=font(sz))>maxw: sz-=2
    return sz
def rrect(d,xy,r,fill): d.rounded_rectangle(xy,r,fill=fill)
def overlay(W,Hh,cap,chip=None,big=False,mode='long'):
    im=Image.new('RGBA',(W,Hh),(0,0,0,0));d=ImageDraw.Draw(im);s=W/1920 if mode=='long' else W/1080
    if chip:
        sz=int(44*s) if mode=='long' else 52;f=font(sz);tw=d.textlength(chip,font=f);px=int(28*s) if mode=='long' else 30
        x0=int(60*s) if mode=='long' else 50;y0=int(54*s) if mode=='long' else 70
        rrect(d,(x0,y0,x0+tw+2*px,y0+sz+30),14,RED+(255,));d.text((x0+px,y0+10),chip,font=f,fill=WHITE)
    if cap:
        if mode=='long':
            maxw=1500;sz=fit(d,cap,maxw,110 if big else 84);f=font(sz);tw=d.textlength(cap,font=f)
            x0=60;y1=Hh-70;bh=sz+56;y0=y1-bh
            rrect(d,(x0,y0,x0+tw+110,y1),20,DARK+(228,));rrect(d,(x0,y0,x0+16,y1),8,RED+(255,))
            d.text((x0+50,y0+22),cap,font=f,fill=YEL if big else WHITE)
        else:
            maxw=900;words=cap.split();sz=104 if big else 90;lines=[cap]
            while True:
                f=font(sz);lines=[cap]
                if d.textlength(cap,font=f)>maxw:
                    best=None
                    toks=cap.split(' · ')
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
FX=json.load(open(A+'fx.json')) if os.path.exists(A+'fx.json') else {}
def seg_cmd(photos,T,ovpng,out,W,Hh,mode,nofade=False):
    n=len(photos);per=T/n;fc=[];ins=[]
    for i,p in enumerate(photos):
        ins+=['-i',p];fr=max(2,int(per*30)+3)
        if mode=='long': pre="scale=7680:4320:force_original_aspect_ratio=increase,crop=7680:4320"
        else:
            fx=FX.get(os.path.basename(p)[1:4],0.5);pre=f"scale=-2:7680,crop=4320:7680:x=(iw-4320)*{fx}:y=0"
        z="min(1+0.0007*on,1.25)" if i%2==0 else "max(1.18-0.0007*on,1)"
        fc.append(f"[{i}:v]{pre},zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s={W}x{Hh}:fps=30,setsar=1[v{i}]")
    cat=''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0[vv]'
    ins+=['-loop','1','-t',f'{T:.3f}','-i',ovpng]
    ovf="format=rgba" if nofade else "format=rgba,fade=in:st=0.12:d=0.3:alpha=1"
    fc+=[cat,f"[{n}:v]{ovf}[ov]","[vv][ov]overlay=0:0:shortest=1,format=yuv420p[vo]"]
    return ['ffmpeg','-loglevel','error','-y']+ins+['-filter_complex',';'.join(fc),'-map','[vo]','-t',f'{T:.3f}','-r','30','-c:v','libx264','-preset','veryfast','-crf','20','-an',out]
def run(j):
    k,cmd,out=j
    r=subprocess.run(cmd,capture_output=True,text=True);return k,r.returncode,r.stderr[-300:]
def build(tag,mode,scenes,segs,W,Hh,padlast):
    for dd in (f'seg_{tag}',f'ov_{tag}'): os.makedirs(A+dd,exist_ok=True)
    pfx='L' if mode=='long' else 'S'
    durs=[b-a for a,b,_,_ in segs];cum=[0]
    for d in durs: cum.append(cum[-1]+d)
    plan=[];jobs=[];used=set();prev=0
    for si,(idx,cap,phs,big) in enumerate(scenes):
        t0=cum[idx[0]];t1=cum[idx[-1]+1]
        f0=prev;f1=round(t1*30);prev=f1
        d=(f1-f0)/30+(padlast if si==len(scenes)-1 else 0)
        chip=None
        if mode=='long':
            part=SC.PART_OF[idx[0]];chip=None if part=='Intro' else part
        k=f'{tag}{si:02d}';ovp=A+f'ov_{tag}/{k}.png'
        overlay(W,Hh,cap,chip=chip,big=big,mode=mode).save(ovp)
        out=A+f'seg_{tag}/{k}.mp4'
        jobs.append((k,seg_cmd([photo(p) for p in phs],d,ovp,out,W,Hh,mode,nofade=(si==0)),out))
        plan.append(dict(k=k,part=SC.PART_OF[idx[0]] if mode=='long' else 'short',start=round(f0/30,3),dur=round(d,3),photos=phs,caption=cap))
    return plan,jobs,cum[-1]
def finish(plan,jobs,tag,name,workers,audio):
    with cf.ThreadPoolExecutor(workers) as ex:
        for k,rc,err in ex.map(run,jobs):
            if rc: print(k,'FAIL',err,flush=True)
    open(A+f'list_{tag}.txt','w').write(''.join(f"file 'seg_{tag}/{p['k']}.mp4'\n" for p in plan))
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',A+f'list_{tag}.txt','-c','copy',A+f'v_{tag}.mp4'],check=True)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',A+f'v_{tag}.mp4','-i',audio,'-c:v','copy','-c:a','aac','-b:a','160k','-shortest',A+name],check=True)
    print('DONE',name,flush=True)
def audio(prefix,n,pad,out):
    lst=A+f'alist_{prefix}.txt';open(lst,'w').write(''.join(f"file 'seg/{prefix}{i:02d}.wav'\n" for i in range(n)))
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',lst,'-af',f'loudnorm=I=-21.3:TP=-1.5:LRA=7,alimiter=limit=0.97,apad=pad_dur={pad}','-ar','48000','-ac','2',out],check=True)
if __name__=='__main__':
    which=sys.argv[1];sg=json.load(open(A+'segs.json'))
    if which=='short':
        plan,jobs,t=build('s','short',SC.S,sg['short'],1080,1920,1.0)
        audio('S',6,1.0,A+'a_short.wav')
        json.dump(plan,open(A+'plan_short.json','w'),indent=1);print('short',round(t,1),flush=True)
        if len(sys.argv)>2 and sys.argv[2]=='plan': sys.exit()
        finish(plan,jobs,'s','lt_agent_voyage_short.mp4',2,A+'a_short.wav')
    else:
        plan,jobs,t=build('l','long',SC.L,sg['long'],1920,1080,1.3)
        audio('L',29,1.3,A+'a_long.wav')
        allp=[p for x in plan for p in x['photos']];assert len(allp)==len(set(allp))
        json.dump(plan,open(A+'plan_long.json','w'),indent=1);print('long',round(t,1),len(allp),flush=True)
        if len(sys.argv)>2 and sys.argv[2]=='plan': sys.exit()
        finish(plan,jobs,'l','lt_agent_voyage_long.mp4',2,A+'a_long.wav')

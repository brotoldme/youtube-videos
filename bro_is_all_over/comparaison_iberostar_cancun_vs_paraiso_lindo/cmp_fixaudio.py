import json,subprocess,sys,re
from cmp_texts import LONG,SHORT,CALLS,VFILE
P=json.load(open('pieces.json'))
A='/home/claude/work/cmp/'
def vdur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def build(tag,mode,plan,groups,final):
    wavs=[]
    for gi,(part,ids,ck) in enumerate(groups):
        fcs=[]
        for q,i in enumerate(ids):
            x=[p for p in plan if p['idx']==i][0]
            dact=sum(vdur(A+f"segB_{tag}/{x['k']}_{k}.mp4") for k in range(len(x['photos'])))
            j=[ii for ii in (ids if mode=='long' else ids)].index(i)
            st,en,gap=P[ck][j] if mode=='long' else P[ck][i]
            if mode=='long':
                # index of sentence within its call
                jj=[l for l in range(len(LONG)) if LONG[l][0]==ck].index(i);st,en,gap=P[ck][jj]
            g=max(dact-(en-st),0.0)
            fcs.append(f"[0:a]atrim={st:.3f}:{en:.3f},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.012,afade=t=out:st={max(en-st-0.02,0):.3f}:d=0.02,apad=pad_dur={g:.3f}[a{q}]")
        fcs.append(''.join(f'[a{q}]' for q in range(len(ids)))+f"concat=n={len(ids)}:v=0:a=1[out]")
        w=A+f'aud_{tag}/fix_{part}.wav'
        subprocess.run(['ffmpeg','-loglevel','error','-y','-i',A+'voice/'+VFILE[ck]+'.mp3','-filter_complex',';'.join(fcs),'-map','[out]','-ar','48000','-ac','2',w],check=True);wavs.append(w)
    open(A+f'falist_{tag}.txt','w').write(''.join(f"file '{w}'\n" for w in wavs))
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',A+f'falist_{tag}.txt','-c:a','pcm_s16le',A+f'faraw_{tag}.wav'],check=True)
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',A+f'faraw_{tag}.wav','-af','loudnorm=I=-15:TP=-1.6:LRA=7:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    js=json.loads(r[r.rfind('{'):r.rfind('}')+1])
    flt=f"loudnorm=I=-15:TP=-1.6:LRA=7:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true"
    lim='volume=1.0dB,alimiter=limit=0.78:attack=2:release=40:level=disabled' if mode=='long' else 'volume=1.0dB,alimiter=limit=0.75:attack=5:release=60:level=disabled'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',A+f'faraw_{tag}.wav','-af',flt+','+lim,'-ar','48000','-c:a','pcm_s16le',A+f'fa_{tag}.wav'],check=True)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',A+f'v_{tag}.mp4','-i',A+f'fa_{tag}.wav','-c:v','copy','-c:a','aac','-b:a','160k','-shortest',A+final],check=True)
    print(final,vdur(A+f'v_{tag}.mp4'),vdur(A+f'fa_{tag}.wav'))
which=sys.argv[1]
if which=='long':
    plan=json.load(open(A+'plan_long.json'));parts=list(CALLS.keys())
    groups=[(p,[i for i,l in enumerate(LONG) if l[0]==p],p) for p in parts]
    build('l','long',plan,groups,'cmp_long_final.mp4')
else:
    plan=json.load(open(A+'plan_short.json'))
    build('s','short',plan,[('short',list(range(len(SHORT))),'short')],'cmp_short_final.mp4')

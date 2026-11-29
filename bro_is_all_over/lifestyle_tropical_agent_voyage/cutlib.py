import subprocess,json,sys
from texts import *
def cut(mp3,txt,phrases,prefix,outdir):
    st,en=[[float(x) for x in p.split(',')] for p in open(txt).read().split('|')]
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp3]))
    full=' '.join(phrases); assert len(full)==len(st),(len(full),len(st))
    pos=0;starts=[];ends=[]
    for p in phrases:
        starts.append(st[pos]);ends.append(en[pos+len(p)-1]);pos+=len(p)+1
    segs=[]
    for i,p in enumerate(phrases):
        a=0 if i==0 else max(0,starts[i]-0.03)
        b=dur if i==len(phrases)-1 else starts[i+1]-0.03
        segs.append((a,b,starts[i],ends[i]))
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{a:.3f}','-to',f'{b:.3f}','-i',mp3,'-ar','44100','-ac','1',f'{outdir}/{prefix}{i:02d}.wav'],check=True)
    return segs

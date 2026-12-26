import numpy as np,subprocess,json,sys
sys.path.insert(0,'.')
from rbu_texts import LONG,SHORT,CALLS,voice,VFILE
SR=16000
def load(p):
    r=subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True)
    return np.frombuffer(r.stdout,dtype=np.float32)
def env(x,fr=0.005):
    n=int(SR*fr);m=len(x)//n
    r=np.sqrt((x[:m*n].reshape(m,n)**2).mean(1)+1e-12);return 20*np.log10(r+1e-9)
def sil_runs(e,thr=-50,minlen=0.06):
    runs=[];i=0;n=len(e)
    while i<n:
        if e[i]<thr:
            j=i
            while j<n and e[j]<thr:j+=1
            if (j-i)*0.005>=minlen:runs.append((i*0.005,j*0.005))
            i=j
        else:i+=1
    return runs
def process(name,sents):
    x=load(f'voice/{name}.mp3');e=env(x)
    ts=[float(v) for v in open(f'voice/{name}.txt').read().strip().split('|')[0].split(',')]
    full=' '.join(sents)
    assert len(ts)>=len(full),(len(ts),len(full))
    starts=[];c=0
    for s in sents: starts.append(ts[c]);c+=len(s)+1
    runs=sil_runs(e)
    bounds=[]
    for k in range(1,len(sents)):
        # char timestamp of the first letter of next sentence
        t=starts[k]
        cand=[r for r in runs if r[0]<=t+0.15 and r[1]>=t-0.8]
        if not cand:
            cand=[r for r in sil_runs(e,-50,0.03) if r[0]<=t+0.15 and r[1]>=t-0.8]
        assert cand,(name,k,t)
        r=min(cand,key=lambda r:abs((r[0]+r[1])/2-t+0.2))
        bounds.append(r)
    voiced=[j for j,v in enumerate(e) if v>-50];last=voiced[-1]*0.005+0.005
    pieces=[]
    for k in range(len(sents)):
        st=0.0 if k==0 else max(bounds[k-1][0],bounds[k-1][1]-0.08)
        if k<len(sents)-1:
            r=bounds[k];en=min(r[1],r[0]+0.12);nat=r[1]-r[0]
            gap=min(max(nat-0.20,0.0),0.30)+0.10
        else:
            en=min(len(x)/SR,last+0.18);gap=0.0
        pieces.append((round(st,3),round(en,3),round(gap,3)))
    return pieces
out={}
for k,ps in CALLS.items():
    sents=[voice(l[1]) for l in LONG if l[0] in ps]
    out[k]=process(VFILE[k],sents)
out['short']=process(VFILE['short'],[voice(s) for s in SHORT])
json.dump(out,open('pieces.json','w'))
for k,v in out.items():
    print(k,len(v),round(sum(p[1]-p[0]+p[2] for p in v),1))

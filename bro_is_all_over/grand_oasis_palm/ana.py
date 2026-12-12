import subprocess,json,numpy as np
V='voice/'
def phr(k): return [l.strip() for l in open(V+f'{k}_phrases.txt',encoding='utf-8') if l.strip()]
def wav(k,name):
    out=f'raw_{k}.wav'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',V+name+'.mp3','-ac','1','-ar','44100',out],check=True);return out
def env(path,sr=16000):
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',path,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,dtype=np.float32)
    FR=int(sr*0.005);n=len(x)//FR
    return 20*np.log10(np.sqrt((x[:n*FR].reshape(n,FR)**2).mean(1))+1e-9)
def bounds(k,name):
    st,en=[[float(x) for x in p.split(',')] for p in open(V+name+'.txt').read().split('|')]
    ph=phr(k);full=' '.join(ph)
    assert len(full)==len(st),(k,len(full),len(st))
    pos=0;b=[]
    for p in ph:
        b.append((st[pos],en[pos+len(p)-1]));pos+=len(p)+1
    return ph,b
res={}
for k,name in [('a','grandoasis_long_a_will_01'),('b','grandoasis_long_b_will_01'),('c','grandoasis_long_c_will_01'),('short','grandoasis_short_will_01')]:
    w=wav(k,name);e=env(w);ph,b=bounds(k,name)
    voiced=np.where(e>-50)[0];dur=len(e)*0.005
    print(k,'dur',round(dur,2),'first voiced',round(voiced[0]*0.005,3),'last',round(voiced[-1]*0.005,3),'last align end',round(b[-1][1],2))
    # silences inside speech longer than 0.3 s
    q=e<-50;runs=[];s=None
    for i,v in enumerate(q):
        if v and s is None: s=i
        if not v and s is not None:
            if (i-s)*0.005>=0.25: runs.append((round(s*0.005,2),round((i-s)*0.005,2)))
            s=None
    print('  long quiet runs (start,len):',runs)
    res[k]=dict(wav=w,phr=ph,b=b,dur=dur,first=voiced[0]*0.005,last=voiced[-1]*0.005)
json.dump(res,open('ana.json','w'))

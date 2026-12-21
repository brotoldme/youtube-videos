import json,subprocess,numpy as np,sys
R='/home/claude/brotoldme/youtube-videos/je_me_suis_trompe/ep04_mars/'
en=json.load(open('en_sents.json'))
fr=json.load(open('fr_lines.json'))
txt=open('fr_text.txt').read()
raw=open(R+'voix_long_fr.txt').read().strip()
st=[float(x) for x in raw.split('|')[0].split(',')]
assert len(st)==len(txt),(len(st),len(txt))
# offsets de chaque ligne dans txt
offs=[];pos=0
for l in fr:
    a=txt.find(l,pos); assert a>=0,l; offs.append(a); pos=a+len(l)
fs=[st[a] for a in offs]                      # debut de parole FR de chaque phrase
fe=[st[min(a+len(l)-1,len(st)-1)] for a,l in zip(offs,fr)]
anch=[o['s'] for o in en]
SR=48000
subprocess.run(['ffmpeg','-y','-v','error','-i',R+'voix_long_fr.mp3','-ar',str(SR),'-ac','1','fr.wav'])
y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','fr.wav','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,dtype=np.float32)
fr10=SR//100
E=np.array([np.sqrt((y[i:i+fr10]**2).mean()) for i in range(0,len(y)-fr10,fr10)])
def valley(t):
    i0=max(0,int((t-0.25)*100)); i1=min(len(E)-1,int((t+0.05)*100)); return (i0+int(np.argmin(E[i0:i1])))/100
cut=[valley(t) for t in fs]; cut[0]=0.0
D=432.73
out=np.zeros(int((D+2)*SR),dtype=np.float32)
MAXF=float(sys.argv[1]) if len(sys.argv)>1 else 1.06
prev_end=0.0; rep=[]; placed=[]
for k in range(len(fr)):
    a=cut[k]; b=cut[k+1] if k+1<len(fr) else len(y)/SR
    seg=y[int(a*SR):int(b*SR)].copy()
    thr=3e-3; j=len(seg)
    while j>0 and abs(seg[j-1])<thr: j-=1
    seg=seg[:min(len(seg),j+int(0.05*SR))]
    lead=fs[k]-a
    t0=max(anch[k]-lead-0.02, prev_end+0.10)
    L=len(seg)/SR
    nxt=anch[k+1] if k+1<len(fr) else D
    avail=nxt-0.04-t0
    f=1.0
    if L>avail: f=min(MAXF,L/avail)
    if f>1.001:
        seg=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={f}','-f','f32le','-ar',str(SR),'-ac','1','-'],input=seg.tobytes(),capture_output=True).stdout
        seg=np.frombuffer(seg,dtype=np.float32).copy()
    n_=min(len(seg),int(0.008*SR)); seg[:n_]*=np.linspace(0,1,n_); seg[-n_:]*=np.linspace(1,0,n_)
    s0=int(t0*SR); out[s0:s0+len(seg)]+=seg[:len(out)-s0]
    prev_end=t0+len(seg)/SR
    placed.append((k,round(t0+lead/f,2),round(prev_end,2)))
    rep.append((k,round(f,3),round(L,2),round(avail,2),round(t0+lead/f-anch[k],2)))
out=out[:int(D*SR)]
open('mixfr.f32','wb').write(out.tobytes())
bad=[r for r in rep if r[1]>1.06 or r[4]>0.6]
print('lines',len(rep),'max f',max(r[1] for r in rep),'n f>1.04:',sum(r[1]>1.04 for r in rep))
print('max retard',max(r[4] for r in rep),'fin derniere phrase',placed[-1][2])
print('problemes:',bad)
json.dump(dict(placed=placed,rep=rep),open('placed_fr.json','w'))

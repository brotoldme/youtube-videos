import json,subprocess,re,numpy as np,soundfile as sf
SR=44100;LEAD=0.35;GAP=0.45
P=json.load(open('paras.json'));segs=[np.zeros(int(LEAD*SR))];off=LEAD;sents=[]
for i,ph in enumerate(P):
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"claude/sapeurs_p{i}.mp3","-ac","1","-ar",str(SR),f"claude/p{i}.wav"],check=True)
    a,_=sf.read(f"claude/p{i}.wav");st,en=open(f"claude/sapeurs_p{i}.txt").read().split("|")
    st=[float(x) for x in st.split(",")];en=[float(x) for x in en.split(",")]
    txt=" ".join(ph);assert len(st)==len(txt)==len(en),(i,len(st),len(txt))
    # sentences
    for m in re.finditer(r'[^.?!]+(?:[.?!]+|$)\s*',txt):
        s=m.group(0).strip()
        if not s: continue
        a0=m.start()+ (len(m.group(0))-len(m.group(0).lstrip()));b0=a0+len(s)-1
        sents.append([s,round(st[a0]+off,3),round(en[b0]+off,3)])
    segs.append(a);off+=len(a)/SR+GAP;segs.append(np.zeros(int(GAP*SR)))
v=np.concatenate(segs);sf.write("claude/sapeurs_claude.wav",v,SR)
TOT=len(v)/SR
print(len(sents),round(TOT,1))
# group into scenes
sc=[];cur=[]
for s in sents:
    if cur and (s[2]-cur[0][1]>9.2 or (cur[-1][2]-cur[0][1]>=6.0 and s[2]-cur[0][1]>7.6)):
        sc.append(cur);cur=[]
    cur.append(s)
if cur: sc.append(cur)
spec=[]
for k,c in enumerate(sc):
    start=0 if k==0 else round((sc[k-1][-1][2]+c[0][1])/2,2)
    spec.append({'n':k+1,'text':' '.join(x[0] for x in c),'vs':c[0][1],'ve':c[-1][2]})
for k,x in enumerate(spec):
    x['start']=0.0 if k==0 else round((spec[k-1]['ve']+x['vs'])/2,2)
    x['end']=round((x['ve']+spec[k+1]['vs'])/2,2) if k<len(spec)-1 else round(TOT,2)
json.dump(spec,open('spec.json','w'),indent=1,ensure_ascii=False)
for x in spec: print(x['n'],x['start'],x['end'],round(x['end']-x['start'],1),x['text'][:90])

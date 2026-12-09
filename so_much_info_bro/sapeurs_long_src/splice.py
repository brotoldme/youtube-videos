import json,re,subprocess,numpy as np,soundfile as sf
SR=44100
def load(p):
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",p,"-ac","1","-ar",str(SR),"/tmp/_t.wav"],check=True)
    a,_=sf.read("/tmp/_t.wav"); return a
def trim(a,th=0.01):
    idx=np.where(np.abs(a)>th*np.abs(a).max())[0]; return a[idx[0]:idx[-1]+1]
W={}
for k,w in (('w1','sapeur'),('w2','sapeurs'),('w5','sapeuze')):
    a=trim(load(f'fr/{k}.mp3')); W[w]=a; print(w,len(a)/SR)
P=json.load(open('paras_old.json')); newP=[]; xf=int(0.012*SR)
pat=re.compile(r'[Ss]apurr[sz]?')
for i,ph in enumerate(P):
    txt=" ".join(ph); a=load(f"claude_old/sapeurs_p{i}.mp3")
    st,en=open(f"claude_old/sapeurs_p{i}.txt").read().split("|")
    st=[float(x) for x in st.split(",")];en=[float(x) for x in en.split(",")]
    assert len(st)==len(txt)
    out=[];pos=0.0;nst=[];nen=[];ci=0;shift=0.0;last=0;newtxt=''
    ms=list(pat.finditer(txt))
    cur=0 # char index cursor
    for m in ms:
        s,e=m.start(),m.end()-1
        word=m.group(0)
        fw={'sapurr':'sapeur','sapurrs':'sapeurs','sapurrz':'sapeuze'}[word.lower()]
        a0=st[s]-0.01 if s else st[s]; a0=max(a0,en[s-1] if s else 0)  # start of word
        b0=min(en[e]+0.0,st[e+1] if e+1<len(st) else 1e9)
        a0i=int(a0*SR); b0i=int(b0*SR)
        seg=a[last:a0i]
        out.append(seg); 
        # chars before word keep timing shifted
        for c in range(cur,s): nst.append(st[c]+shift); nen.append(en[c]+shift)
        w=W[fw]; wstart=sum(len(x) for x in out)/SR
        # word char timings spread uniformly
        L=len(w)/SR
        for j in range(len(fw)): nst.append(wstart+L*j/len(fw)); nen.append(wstart+L*(j+1)/len(fw))
        out.append(w); last=b0i; cur=e+1
        shift=(sum(len(x) for x in out)/SR)-b0
        newtxt+=txt[len(newtxt)-0:0]
    out.append(a[last:])
    for c in range(cur,len(txt)): nst.append(st[c]+shift); nen.append(en[c]+shift)
    new=pat.sub(lambda m:{'sapurr':'sapeur','sapurrs':'sapeurs','sapurrz':'sapeuze'}[m.group(0).lower()] if m.group(0)[0].islower() else {'sapurr':'Sapeur','sapurrs':'Sapeurs'}[m.group(0).lower()],txt)
    assert len(nst)==len(new),(i,len(nst),len(new))
    y=np.concatenate(out); sf.write(f"claude/sp{i}.wav",y,SR)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"claude/sp{i}.wav","-b:a","128k",f"claude/sapeurs_p{i}.mp3"],check=True)
    open(f"claude/sapeurs_p{i}.txt","w").write(",".join(f"{x:.4f}" for x in nst)+"|"+",".join(f"{x:.4f}" for x in nen))
    newP.append(new); print(i,len(txt),len(new),len(a)/SR,len(y)/SR)
# rebuild paras as per-sentence lists? keep sentences split like original
Q=[]
for ph in P:
    Q.append([pat.sub(lambda m:{'sapurr':'sapeur','sapurrs':'sapeurs','sapurrz':'sapeuze'}[m.group(0).lower()] if m.group(0)[0].islower() else {'sapurr':'Sapeur','sapurrs':'Sapeurs'}[m.group(0).lower()],s) for s in ph])
json.dump(Q,open('paras.json','w'),ensure_ascii=False)

import json,re,subprocess,soundfile as sf
SR=44100;LEAD=0.35;GAP=0.45
P=json.load(open('paras_ipa.json'));off=LEAD;cues=[]
def fix(s):
    s=s.replace('A sa.pœʁ','A sapeur').replace('Grand sa.pœʁ','Grand Sapeur').replace('sa.pœʁ-inspired','sapeur-inspired')
    s=s.replace('sa.pœʁ','sapeurs').replace('sa.pøz','sapeuses').replace('Matswa','Matsoua').replace('Louboutan','Louboutin').replace('abakost','abacost')
    return s
for i,ph in enumerate(P):
    txt=" ".join(ph)
    a,_=sf.read(f"claude/p{i}.wav") if False else sf.read(f"claude/sapeurs_p{i}.mp3")
    dur=len(a)/_
    st,en=open(f"claude/sapeurs_p{i}.txt").read().split("|")
    st=[float(x) for x in st.split(",")];en=[float(x) for x in en.split(",")]
    # sentence ranges (protect IPA dot)
    t2=txt.replace('sa.p','sa·p')
    for m in re.finditer(r'[^.?!]+(?:[.?!]+|$)\s*',t2):
        s0=m.start()+(len(m.group(0))-len(m.group(0).lstrip())); e0=m.start()+len(m.group(0).rstrip())
        # words with char ranges
        words=[(w.group(0),s0+w.start(),s0+w.end()-1) for w in re.finditer(r'\S+',t2[s0:e0])]
        chunk=[];
        def flush():
            global chunk
            if chunk:
                text=fix(" ".join(c[0] for c in chunk).replace('sa·p','sa.p'))
                cues.append([text,st[chunk[0][1]]+off,en[chunk[-1][2]]+off]); chunk=[]
        for w in words:
            cur=len(" ".join(c[0] for c in chunk))
            if chunk and (cur+len(w[0])>78 or (cur>46 and chunk[-1][0].endswith(','))): flush()
            chunk.append(w)
        flush()
    off+=dur+GAP
def ts(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60;return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s-int(s))*1000)):03d}"
def wrap(t):
    if len(t)<=44: return t
    w=t.split(' ');best=min(range(1,len(w)),key=lambda k:abs(len(' '.join(w[:k]))-len(' '.join(w[k:])))); return ' '.join(w[:best])+'\n'+' '.join(w[best:])
out=[]
for k,(t,s,e) in enumerate(cues,1):
    if k<len(cues): e=min(e+0.15,cues[k][1]-0.02)
    out.append(f"{k}\n{ts(s)} --> {ts(e)}\n{wrap(t)}\n")
open('sapeurs_long_en.srt','w').write("\n".join(out)); print(len(cues),cues[0],cues[-1])

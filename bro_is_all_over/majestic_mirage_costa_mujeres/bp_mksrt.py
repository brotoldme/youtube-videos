import json,textwrap
from bp_texts import LONG,SHORT,SHORT_D
P=json.load(open('pieces.json'))
from bp_texts import CALLS
def ts(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60;return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s-int(s))*1000)):03d}"
def cues(plan,texts,keymap):
    out=[]
    for p in plan:
        i=p['idx'];ck,j=keymap[i];st,en,gap=P[ck][j];vd=en-st
        txt=texts[i];words=txt.split()
        # split into chunks of <= 84 chars (2 lines of 42)
        chunks=[];cur=[]
        for w in words:
            if len(' '.join(cur+[w]))>72 and cur: chunks.append(cur);cur=[w]
            else: cur.append(w)
        chunks.append(cur)
        tot=sum(len(' '.join(c)) for c in chunks);t=p['start']
        for c in chunks:
            s=' '.join(c);d=vd*len(s)/tot
            out.append((t,t+d-0.02,'\n'.join(textwrap.wrap(s,42))));t+=d
    return out
def write(path,cs):
    with open(path,'w') as f:
        for n,(a,b,tx) in enumerate(cs,1): f.write(f"{n}\n{ts(a)} --> {ts(b)}\n{tx}\n\n")
pl=json.load(open('plan_long.json'))
km={}
for ck,ps in CALLS.items():
    for j,i in enumerate([i for i,l in enumerate(LONG) if l[0] in ps]): km[i]=(ck,j)
texts=[l[2] or l[1] for l in LONG]
write('bp_long_v1.srt',cues(pl,texts,km))
ps=json.load(open('plan_short.json'))
write('bp_short_v1.srt',cues(ps,SHORT_D,{i:('short',i) for i in range(len(SHORT))}))
import re
for f in ('bp_long_v1.srt','bp_short_v1.srt'):
    t=open(f).read();print(f,t.count('-->'),'expedia' in t.lower())

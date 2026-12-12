import json,re
A='/home/claude/work/rg/'
def ts(t):
    ms=int(round(t*1000));h=ms//3600000;m=ms%3600000//60000;s=ms%60000//1000;x=ms%1000
    return f'{h:02d}:{m:02d}:{s:02d},{x:03d}'
def chunks(t,mx=84):
    if len(t)<=mx: return [t]
    parts=re.split(r'(?<=[,:;.?!]) ',t);out=[];cur=''
    for p in parts:
        if cur and len(cur)+1+len(p)>mx: out.append(cur);cur=p
        else: cur=(cur+' '+p).strip()
    if cur: out.append(cur)
    res=[]
    for c in out:
        if len(c)<=mx: res.append(c)
        else:
            w=c.split();h=len(w)//2;res+=[' '.join(w[:h]),' '.join(w[h:])]
    return res
def wrap(t):
    if len(t)<=42: return t
    w=t.split();best=None
    for k in range(1,len(w)):
        a=' '.join(w[:k]);b=' '.join(w[k:]);m=max(len(a),len(b))
        if best is None or m<best[0]: best=(m,a+'\n'+b)
    return best[1]
def make(plan,ph,out):
    assert len(plan)==len(ph),(len(plan),len(ph))
    cues=[]
    for i,(p,t) in enumerate(zip(plan,ph)):
        st=p['start'];en=p['start']+p['dur']-0.05
        if i<len(plan)-1: en=min(en,plan[i+1]['start']-0.04)
        cs=chunks(t);tot=sum(len(c) for c in cs);x=st
        for c in cs:
            d=(en-st)*len(c)/tot;cues.append((x,x+d-0.03,c));x+=d
    txt='\n'.join(f"{i+1}\n{ts(a)} --> {ts(b)}\n{wrap(c)}\n" for i,(a,b,c) in enumerate(cues))
    assert 'expedia' not in txt.lower()
    open(out,'w').write(txt)
ld=[]
for k in 'abc': ld+=[l.strip() for l in open(A+f'voice/{k}_phrases.txt') if l.strip()]
sd=[l.strip() for l in open(A+'voice/short_phrases.txt') if l.strip()]
make(json.load(open(A+'plan_short.json')),sd,A+'rg_agent_voyage_short.srt')
make(json.load(open(A+'plan_long.json')),ld,A+'rg_agent_voyage_long.srt')
print('srt ok')

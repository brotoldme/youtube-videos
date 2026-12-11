import json,re,sys
sys.path.insert(0,'/home/claude/work/go')
A='/home/claude/work/go/'
exec(open('/home/claude/yv/marien_puerto_plata/mar_srt.py').read().split("def make")[0].replace("/home/claude/work/mar/",A))
def fix(t):
    for a,b in [('Los Ah-gah-vays','Los Agaves'),('Mah-kee-tah-ko','Makitaco'),('Sen-sor-ee-ah','Sensoria'),('Koo-kool-kahn','Kukulkan'),('Nee-choop-tay','Nichupté'),('Lahn-gos-tah','Langosta'),('Tor-too-gahs','Tortugas')]: t=t.replace(a,b)
    return t
def make(plan,ph,out):
    assert len(plan)==len(ph),(len(plan),len(ph))
    cues=[]
    for i,(p,t) in enumerate(zip(plan,ph)):
        t=fix(t);st=p['start'];en=p['start']+p['dur']-0.05
        if i<len(plan)-1: en=min(en,plan[i+1]['start']-0.04)
        cs=chunks(t);tot=sum(len(c) for c in cs);x=st
        for c in cs:
            d=(en-st)*len(c)/tot;cues.append((x,x+d-0.03,c));x+=d
    txt='\n'.join(f"{i+1}\n{ts(a)} --> {ts(b)}\n{wrap(c)}\n" for i,(a,b,c) in enumerate(cues))
    assert 'expedia' not in txt.lower(); open(out,'w',encoding='utf-8').write(txt)
def phr(k): return [l.strip() for l in open(A+f'voice/{k}_phrases.txt',encoding='utf-8') if l.strip()]
try:
    make(json.load(open(A+'plan_long.json')),phr('a')+phr('b')+phr('c'),A+'grand_oasis_palm_long.srt')
except AssertionError as e: print('LONG mismatch',e)
try:
    make(json.load(open(A+'plan_short.json')),phr('short'),A+'grand_oasis_palm_short.srt')
except AssertionError as e: print('SHORT mismatch',e)
print('done')

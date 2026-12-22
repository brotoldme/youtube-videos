import json
from lx_texts import LONG,SHORT
TT=['LUXOR','LAS VEGAS']
C1='THE PYRAMID';C2='THE POOL';C3='FOOD & DRINKS';C4='THE ROOMS';C5='SPA & THE AREA';C6='WHAT GUESTS SAY';C7='GOOD TO KNOW';C8='WHO IT FITS'
POOLS={'aer':[25,26,5,1,31,45,6],'pool':[5,31,45,6,14,4],'food':[28,32,20,29,35,49,17,37,50,13,23,48,11,10],'room':[12,41,43,30,7,47,18,55,61,19,44,58,59,60,62,63,64,65,66,67,68,69,70,71,72,73],'bath':[3,36,51,52,53,54,56],'gym':[21,15,22,33,34,16],'casino':[9,13,57,8,11]}
spec0=[
('A GIANT PYRAMID · A CASINO · A POOL',None,[25],'aer',dict(big=True,title=TT,flag=True)),
('LUXOR · LAS VEGAS',C1,[26],'aer',{}),
('POOL · FOOD · ROOMS · AREA',C1,[5],'aer',{}),
('STAY TO THE END · WHAT GUESTS SAY',C1,[1],'aer',{}),
("LET'S START WITH THE PYRAMID",C1,[9],'casino',{}),
('4,397 ROOMS · PYRAMID AND TOWER',C1,[12],'room',{}),
('CASINO 120,000 SQ FT · 1,100 SLOTS · 62 TABLES',C1,[13,57],'casino',{}),
('A SEASONAL OUTDOOR POOL · SUN LOUNGERS',C2,[31,45],'pool',{}),
('CABANAS (FEE) · 2 HOT TUBS · POOLSIDE BAR',C2,[6,14,4],'pool',{}),
('TIME TO EAT',C3,[28],'food',{}),
('10 RESTAURANTS · 2 COFFEE SHOPS · 4 BARS',C3,[32,20],'food',{}),
("TENDER · DIABLO'S CANTINA",C3,[29,35],'food',{}),
('AURORA · SNACK BAR AND DELI',C3,[49,17],'food',{}),
('BREAKFAST 7 TO 11 AM (FEE)',C3,[37,50],'food',{}),
('SPORTSBOOK · HYPERX ARENA',C3,[48,23],'food',{}),
("WHERE YOU'LL SLEEP",C4,[41],'room',{}),
('PYRAMID ROOMS · TOWER ROOMS',C4,[61,18],'room',{}),
('PYRAMID KING 420 SQ FT · TOWER PREMIER KING 452',C4,[43,30],'room',{}),
('TOWER ONE BEDROOM SUITE · 780 SQ FT',C4,[7,47],'room',{}),
('PREMIUM BEDDING · A/C · SAFE · 50 INCH TV',C4,[55,19],'room',{}),
('DAILY HOUSEKEEPING',C4,[3,36],'bath',{}),
('CLEAN AND QUIET ROOMS',C4,[44,58],'room',{}),
('FULL SERVICE SPA · 24 HOUR GYM',C5,[21,15,22],'gym',{}),
('CLOSE TO ALLEGIANT STADIUM · MICHELOB ULTRA ARENA',C5,[8,16],'casino',{}),
('WHAT DO GUESTS SAY?',C6,[59],'room',{}),
('7.8 / 10 · MORE THAN 42,000 RATINGS',C6,[60],'room',{}),
('BREAKFAST · HELPFUL STAFF · LOCATION',C6,[62,10],'room',{}),
('A FEW TIPS',C7,[63],'room',{}),
('THE OUTDOOR POOL IS SEASONAL · CHECK BEFORE YOU TRAVEL',C7,[],'pool',{}),
('PARKING: $20 SELF · $40 VALET, PER DAY',C7,[],'casino',{}),
('CHECK-IN 3 PM · CHECK-OUT BEFORE 11 AM · AGE 21+',C7,[],'room',{}),
('AN ICONIC LAS VEGAS STAY',C8,[],'aer',{}),
('LINK IN THE DESCRIPTION',C8,[],'aer',{}),
]
EXC={39,40,27,38}
used=set();spec=[]
for cap,chip,ph,th,ex in spec0:
    out=[]
    for p in ph:
        if p not in used: out.append(p);used.add(p)
    if not out:
        for p in POOLS[th]:
            if p not in used and p not in EXC: out.append(p);used.add(p);break
    if not out:
        for p in [q for v in POOLS.values() for q in v]+[x for x in list(range(1,74)) if x not in EXC]:
            if p not in used: out.append(p);used.add(p);break
    spec.append((cap,chip,out,th,ex))
assert len(spec)==len(LONG),(len(spec),len(LONG))
import os
if os.path.exists('/home/claude/work/lx/pieces.json'):
    P=json.load(open('/home/claude/work/lx/pieces.json'))
    from lx_texts import CALLS
    dur=[]
    for ck,ps in CALLS.items():
        for j,l in enumerate([l for l in LONG if l[0] in ps]):
            st,en,gap=P[ck][j];dur.append(en-st+gap)
    L=[]
    for i,sp in enumerate(spec):
        ex=dict(sp[4]);ex['per']=max(2.0,min(6.5,dur[i]/len(sp[2])))
        L.append((LONG[i][0],LONG[i][2],sp[0],sp[1],sp[2],sp[3],ex))
TTS=['LUXOR','LAS VEGAS']
S=[
('A GIANT PYRAMID IN LAS VEGAS',[25],'aer',dict(big=True,title=TTS,flag=True,per=3.5)),
('LUXOR · LAS VEGAS',[26],'aer',dict(per=2.5)),
('10 RESTAURANTS · 1,100 SLOTS · POOL',[9,5],'aer',dict(per=3)),
('GUESTS GIVE IT 7.8 / 10',[43],'room',dict(per=3)),
('FULL TOUR ON MY CHANNEL',[31],'pool',dict(per=3.5)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1])

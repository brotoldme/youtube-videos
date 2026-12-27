import json
from dnt_texts import LONG,SHORT
TT=['DREAMS','NATURA']
spec0=[
('FREE WATER PARK · LAZY RIVER',None,[5],'aer',dict(big=True,title=TT,flag=True)),
('DREAMS NATURA RESORT & SPA · PUERTO MORELOS',None,[8],'aer',{}),
('WATER PARK · POOLS · FOOD · SPA · ROOMS · AREA',None,[3,50],'aer',{}),
('STAY TO THE END · WHAT GUESTS SAY',None,[24],'aer',{}),
('FIRST STOP, THE WATER PARK',None,[36],'pool',{}),
('FREE FOR GUESTS · LAZY RIVER · WATER SLIDES',None,[33,68],'pool',{}),
('THEN COOL OFF AT THE POOLS',None,[23],'pool',{}),
('4 OUTDOOR POOLS · 2 HOT TUBS · SWIM-UP BAR · POOLSIDE BAR',None,[34,52],'pool',{}),
('CABANAS · EXTRA CHARGE',None,[37],'pool',{}),
('WHITE SAND BEACH · KAYAKING · ZIPLINING · YOGA · VOLLEYBALL',None,[49,22,48],'beach',{}),
('HUNGRY AFTER ALL THAT SPLASHING?',None,[25],'food',{}),
('THE RESORT HAS 5 RESTAURANTS',None,[35,61],'food',{}),
('WORLD CAFE · BUFFET · FRENCH · SNACK BAR · DELI',None,[63,64,65,39],'food',{}),
('MEALS · SNACKS · DRINKS INCLUDED · 24 H ROOM SERVICE',None,[66,67],'food',{}),
('THEME PARTIES · WINE TASTING · BARTENDING · ARCADE · BILLIARDS',None,[6,7,17,12],'night',{}),
('BACK IN THE ROOM',None,[1],'room',{}),
('553 ROOMS',None,[18],'food',{}),
('JUNIOR SUITES · ABOUT 560 SQ FT · SMART TV · MINIBAR · WIFI',None,[16,29,26],'room',{}),
('SWIM-OUT SUITES · MASTER SUITES · ABOUT 934 SQ FT',None,[41,43],'room',{}),
('FOR PURE RELAXATION · THE SPA',None,[0],'spa',{}),
('CENOTE-STYLE SPA · 8 TREATMENT ROOMS · STEAM ROOM · SAUNA',None,[11,10,4],'spa',{}),
('GYM · FITNESS CLASSES',None,[14],'spa',{}),
('BEYOND THE RESORT',None,[30],'room',{}),
('REEF NATIONAL PARK · GOLF 15 MIN · AIRPORT 25 MIN',None,[44,32],'room',{}),
('FREE PARKING · SELF OR VALET',None,[42],'room',{}),
('WHAT DO GUESTS SAY?',None,[54],'spa',{}),
('8.4 / 10 · FROM 1,533 REVIEWS',None,[40],'room',{}),
('SERVICE · POOLS · SPA',None,[28],'room',{}),
('LAST, A FEW TIPS',None,[],'any',{}),
('CHECK-IN 3 PM · CHECK-OUT NOON',None,[],'any',{}),
('MINIMUM CHECK-IN AGE 18',None,[],'any',{}),
('WATER PARK ACCESS · CONFIRM WITH YOUR ROOM RATE',None,[],'pool',{}),
('SEAWEED AT TIMES · THE POOLS ARE A GREAT ALTERNATIVE',None,[],'pool',{}),
('FREE WATER PARK · SPA · BEACH · LINK BELOW',None,[],'aer',{}),
]
EXC=set()
THEMES=dict(aer=[5,3,8,50,24],pool=[23,33,34,68,52,36,37,15,45],food=[25,35,61,63,64,65,66,67,39,17,6,7,18,19],night=[6,7,17,12,24],room=[1,16,26,28,29,30,31,32,41,42,43,44,15,37,45,2,40,27],spa=[0,11,10,4,54,14],beach=[49,22,48,52],any=[3, 5, 8, 50, 23, 33, 34, 68, 52, 36, 0, 11, 10, 4, 54, 25, 35, 61, 63, 64, 65, 66, 67, 39, 17, 6, 7, 18, 19, 1, 16, 26, 28, 29, 30, 31, 32, 41, 42, 43, 44, 15, 37, 45, 2, 40, 22, 48, 49, 14, 12, 24, 27])
used=set();spec=[]
ORDER_ANY=[q for v in THEMES.values() for q in v]
used=set(p for x in spec0 for p in x[2]);claimed=set()
for cap,chip,ph,th,ex in spec0:
    out=[]
    for p in ph:
        if p not in claimed: out.append(p);claimed.add(p)
    used=used|claimed
    if not out:
        for p in THEMES[th]+ORDER_ANY:
            if p not in used and p not in EXC: out.append(p);used.add(p);break
    spec.append((cap,chip,out,th,ex))
assert len(spec)==len(LONG),(len(spec),len(LONG))
import os
if os.path.exists('/home/claude/work/dnt/pieces.json'):
    P=json.load(open('/home/claude/work/dnt/pieces.json'))
    from dnt_texts import CALLS
    dur=[]
    for ck,ps in CALLS.items():
        for j,l in enumerate([l for l in LONG if l[0] in ps]):
            st,en,gap=P[ck][j];dur.append(en-st+gap)
    L=[]
    for i,sp in enumerate(spec):
        ex=dict(sp[4]);ex['per']=max(2.0,min(6.5,dur[i]/len(sp[2])))
        L.append((LONG[i][0],LONG[i][2],sp[0],sp[1],sp[2],sp[3],ex))
TTS=TT
S=[
('FREE WATER PARK · LAZY RIVER',[5],'aer',dict(big=True,title=TTS,flag=True,per=4.5)),
('DREAMS NATURA RESORT & SPA',[8],'aer',dict(per=3)),
('FLOAT · SPLASH · CENOTE SPA',[33,0],'pool',dict(per=2.5)),
('INCLUDED · GUESTS GIVE IT 8.4 / 10',[25,34],'food',dict(per=3)),
('FULL TOUR ON MY CHANNEL',[50],'aer',dict(per=3)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1])

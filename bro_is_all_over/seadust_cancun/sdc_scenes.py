import json
from sdc_texts import LONG,SHORT
TT=['SEADUST','CANCÚN']
spec0=[
('FREE WATER PARK · LAZY RIVER · BEACH',None,[1],'aer',dict(big=True,title=TT,flag=True)),
('SEADUST CANCÚN · HOTEL ZONE',None,[48,4],'aer',{}),
('WATER PARK · POOLS · FOOD · ROOMS · AREA',None,[53,102],'aer',{}),
('STAY TO THE END · WHAT GUESTS SAY',None,[112],'night',{}),
('FIRST UP, THE WATER PARK',None,[123],'pool',{}),
('FREE WATER PARK · SLIDES · LAZY RIVER',None,[120,121,124],'pool',{}),
('JUST BEYOND THE SLIDES',None,[9],'beach',{}),
('WHITE SAND BEACH · LOUNGERS · TOWELS',None,[20,116],'beach',{}),
('3 OUTDOOR POOLS · SWIM-UP BAR · BEACH BAR',None,[51,118,102],'pool',{}),
('HUNGRY?',None,[59],'food',{}),
('9 RESTAURANTS',None,[55,57],'food',{}),
('FOOD GALLERY · 7 INTERACTIVE STATIONS',None,[152,56,159],'food',{}),
('FLORENCIA · ITALIAN · SAMURAI · JAPANESE',None,[155,153,162],'food',{}),
('EL MAGUEY · MEXICAN · LIGHTHOUSE · SEAFOOD',None,[86,58,137],'food',{}),
('MANHATTAN DELI · BIG BEN STEAKHOUSE (EXTRA COST)',None,[8,133],'food',{}),
('MEALS · SNACKS · DRINKS · MINIBAR · TIPS INCLUDED',None,[14,62,42],'food',{}),
('CAFFETTINO · BARISTA COFFEE',None,[32,60],'food',{}),
('AS EVENING FALLS',None,[31],'night',{}),
('LIVE SHOWS · 9 BARS & LOUNGES',None,[22,61,83],'night',{}),
('CLUB CARIBE · ADULTS-ONLY LOUNGE',None,[94,166],'night',{}),
('AFTER A FULL DAY',None,[2],'room',{}),
('502 ROOMS · A/C · BALCONY · SAFE · MINIBAR',None,[44,45,73,75],'room',{}),
('SOME SUITES HAVE A HOT TUB',None,[5,66,69],'room',{}),
('FAMILY SUITE · KING + 3 SINGLES · SLEEPS 5',None,[77,93],'room',{}),
('LOOKING FOR MORE TO DO?',None,[172],'act',{}),
('MINI GOLF · TENNIS · VOLLEYBALL · ZIPLINE · GYM',None,[174,176,109,108],'act',{}),
('SPA · MASSAGE · AROMATHERAPY · SAUNA · STEAM ROOM',None,[13,11,98],'spa',{}),
('THE HOTEL ZONE IS CLOSE',None,[106],'loc',{}),
('LA ISLA MALL · 12 MIN WALK · BEACHES · 5 MIN',None,[117,66],'loc',{}),
('AIRPORT · UNDER 30 MIN BY CAR',None,[4],'loc',{}),
('FREE PARKING',None,[49],'loc',{}),
('WHAT GUESTS THINK',None,[113],'night',{}),
('7.4 / 10 · FROM 3,310 REVIEWS',None,[139],'night',{}),
('FAMILY-FRIENDLY AMENITIES · DINING · BEACH',None,[157,160],'beach',{}),
('PRACTICAL TIPS',None,[16],'any',{}),
('CHECK-IN 3 PM · CHECK-OUT NOON',None,[36],'any',{}),
('MINIMUM CHECK-IN AGE 18',None,[23],'any',{}),
('CABANAS · STEAKHOUSE · EXTRA COST',None,[138,140,135],'pool',{}),
('WATER PARK · BEACH · DINING · LINK BELOW',None,[50,111,6],'aer',{}),
]
EXC=set()
THEMES=dict(aer=[1,30,48,53,50,101,102,106,4,49,52],pool=[51,52,110,111,112,114,130,132,141,136,117],food=[59,55,57,152,56,159,155,153,162,86,58,137,8,133,14,32,60,147,164,134,142,156,61,83,87],room=[44,45,46,47,67,68,70,71,72,73,74,75,76,78,80,81,82,88,89,90,91,92,148,151,158,161,173,35,3,63,64],bath=[3,63,64,43],gym=[17,108,109,172],beach=[9,20,116,160,157,146],night=[31,112,130,22,61,83,86,94,166,113,139],spa=[13,11,98,99,100,41],loc=[106,4,117,66,140,141],act=[172,174,176,103,104,105,37,17,108],any=[9,20,106,31,112,130,53,111])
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
if os.path.exists('/home/claude/work/sdc/pieces.json'):
    P=json.load(open('/home/claude/work/sdc/pieces.json'))
    from sdc_texts import CALLS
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
('FREE WATER PARK · LAZY RIVER · BEACH',[30],'aer',dict(big=True,title=TTS,flag=True,per=4.5)),
('SEADUST CANCÚN · HOTEL ZONE',[48],'aer',dict(per=2.5)),
('PIRATE SHIP SLIDES · LAZY RIVER',[123,120],'pool',dict(per=2.5)),
('9 RESTAURANTS · 3 POOLS · MINI GOLF · SPA',[59,51],'food',dict(per=2.5)),
('GUESTS GIVE IT 7.4 / 10',[139],'night',dict(per=3)),
('FULL TOUR ON MY CHANNEL',[9],'beach',dict(per=3)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1]);print([ (i,s[2]) for i,s in enumerate(spec)])

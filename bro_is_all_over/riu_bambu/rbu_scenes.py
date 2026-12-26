import json
from rbu_texts import LONG,SHORT
TT=['RIU','BAMBÚ']
spec0=[
('6 WATER SLIDES · SWIM-UP BARS · BEACH',None,[1],'aer',dict(big=True,title=TT,flag=True)),
('RIU BAMBÚ · ARENA GORDA BEACH',None,[8],'aer',{}),
('WATER PARK · POOLS · FOOD · NIGHTLIFE · ROOMS',None,[30,41],'aer',{}),
('STAY TO THE END · WHAT GUESTS SAY',None,[32],'night',{}),
('START WITH THE SPLASH',None,[97],'wp',{}),
('SPLASH WATER WORLD · FREE · 6 SLIDES',None,[42,43,46],'wp',{}),
('OPEN 6 DAYS A WEEK',None,[94],'wp',{}),
('BETWEEN RIDES · THE POOLS',None,[31],'pool',{}),
('5 OUTDOOR POOLS · 2 SWIM-UP BARS · HOT TUB',None,[48,103,109],'pool',{}),
('BEACH · LOUNGERS · TOWELS · BOATING · SCUBA',None,[78,7,20,83],'beach',{}),
('SLIDES WORK UP AN APPETITE',None,[56],'food',{}),
('MAIN BUFFET · LIVE COOKING · BREAKFAST 7–10',None,[87,88,89,86],'food',{}),
('THEMED RESTAURANTS',None,[114,57],'food',{}),
('SAN ANGELO · HIBACHI · PALM BEACH · OLÉ',None,[33,90,54,55,62],'food',{}),
('MEALS · SNACKS · DRINKS INCLUDED',None,[16,39,10,91],'food',{}),
('AFTER DINNER, THE PARTY BEGINS',None,[60],'night',{}),
('RIU PARTY · DANCERS · STILT WALKERS · DJ',None,[19,64,111,73,82],'night',{}),
('COME BEDTIME',None,[2],'room',{}),
('ABOUT 1,000 ROOMS · 1 OR 2 FLOORS',None,[104,53],'pool',{}),
('BALCONY · MINIBAR · LIQUOR DISPENSER · SAFE · WIFI',None,[27,38,17,3],'room',{}),
('DELUXE · KING OR 2 DOUBLES · FAMILY SOFA BED',None,[28,63,69,92],'room',{}),
('WANT A SLOWER PACE?',None,[50],'pool',{}),
('TRY THE SPA',None,[13],'spa',{}),
('RENOVA SPA · 3 TREATMENT ROOMS · SAUNA · STEAM ROOM',None,[18,11],'spa',{}),
('GYM · FITNESS CLASSES',None,[23,75],'spa',{}),
('VENTURING OUT',None,[9],'any',{}),
('PUNTA BLANCA GOLF · 15 MIN WALK · IBEROSTAR GOLF · 4 MIN',None,[22,100,40],'aer',{}),
('AIRPORT · ABOUT 30 MIN · FREE PARKING',None,[80],'room',{}),
('WHAT GUESTS SAY',None,[52],'pool',{}),
('7.8 / 10 · FROM 2,830 REVIEWS',None,[101],'pool',{}),
('BEACH · POOLS · FOOD · ACTIVITIES',None,[14,49,72],'beach',{}),
('KEEP THESE IN MIND',None,[6],'any',{}),
('CHECK-IN 3 PM · CHECK-OUT NOON',None,[74],'any',{}),
('MINIMUM CHECK-IN AGE 18',None,[12],'any',{}),
('SLIDES MIN. HEIGHT ABOUT 4 FT · NO ELEVATORS',None,[44,113],'any',{}),
('ARRIVE EARLY AT THE STEAKHOUSE',None,[115,71],'food',{}),
('WATER PARK · BEACH · LINK BELOW',None,[51,98,95],'wp',{}),
]
EXC=set()
THEMES=dict(aer=[1,8,22,30,40,41,99,100],wp=[97,42,43,46,94,95,44,96,97,98],pool=[47,48,49,50,51,52,53,101,102,103,104,105,31,32,106],food=[15,33,114,54,55,56,57,62,71,79,86,87,88,89,90,107,108,115],night=[19,25,60,61,64,65,73,82,111,16,32],room=[2,17,27,28,37,38,63,67,68,69,81,84,85,92,93,113,116,117,26,34,35,36],spa=[13,18,109,11,23,75],beach=[7,14,78,20,83,10],any=[9,6,74,80,12,21,72,115,102,105])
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
if os.path.exists('/home/claude/work/rbu/pieces.json'):
    P=json.load(open('/home/claude/work/rbu/pieces.json'))
    from rbu_texts import CALLS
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
('FREE WATER PARK · 6 SLIDES · BEACH',[42],'aer',dict(big=True,title=TTS,flag=True,per=4.5)),
('RIU BAMBÚ · PUNTA CANA',[1],'aer',dict(per=2.5)),
('KAMIKAZE SLIDE · SWIM-UP BAR',[43,48],'wp',dict(per=2.5)),
('BUFFET · THEMED RESTAURANTS · PARTY NIGHT',[87,19],'food',dict(per=2.5)),
('GUESTS GIVE IT 7.8 / 10',[32],'night',dict(per=3)),
('FULL TOUR ON MY CHANNEL',[7],'beach',dict(per=3)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1]);print([ (i,s[2]) for i,s in enumerate(spec)])

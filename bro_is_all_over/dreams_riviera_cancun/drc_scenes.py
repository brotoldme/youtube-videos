import json
from drc_texts import LONG,SHORT
TT=['DREAMS RIVIERA','CANCÚN']
C1='THE BEACH & POOLS';C2='FOOD & DRINKS';C3='NIGHTS & SPA';C4='THE ROOMS';C5='WHAT GUESTS SAY';C6='THE AREA';C7='GOOD TO KNOW'
S0=[
('A SPA · DINNERS BY THE SEA · A REEF PARK NEXT DOOR',None,[6],'aer',dict(big=True,title=TT,flag=True)),
('DREAMS RIVIERA CANCÚN · PUERTO MORELOS',C1,[9],'aer',{}),
('THE BEACH · FOOD · NIGHTS · ROOMS · AREA',C1,[27,85],'aer',{}),
('STAY TO THE END · WHAT GUESTS SAY',C1,[10],'aer',{}),
('486 ROOMS · AAA FOUR DIAMOND',C1,[4],'aer',{}),
("LET'S BEGIN OUTSIDE",C1,[93],'pool',{}),
('ON THE SAND · REEF PARK 3 MIN ON FOOT',C1,[7,18],'beach',{}),
('THREE POOLS · AN INFINITY POOL',C1,[91,89],'pool',{}),
('SWIM-UP BAR · BEACH BARS',C1,[8,102],'pool',{}),
('A SPLASH PARK · FREE BICYCLES',C1,[99,88],'pool',{}),
('KAYAKING · ARCHERY · WINDSURFING · PILATES',C1,[22,97],'gym',{}),
('WHEN APPETITE CALLS · NINE RESTAURANTS',C2,[109],'food',{}),
('WORLD CAFÉ · INTERNATIONAL BUFFET · LATE-NIGHT BITES',C2,[124,110],'food',{}),
('EL PATIO · MEXICAN · HIMITSU · PAN-ASIAN',C2,[11,19],'food',{}),
('PORTOFINO · ITALIAN · PRIVATE WINE CELLAR',C2,[34,108],'food',{}),
('OCEANA · SEAFOOD BY THE SEA · BORDEAUX · FRENCH',C2,[49,48],'food',{}),
('SEASIDE GRILL · BAREFOOT GRILL',C2,[107,94],'food',{}),
('COCO CAFÉ · SIX BARS',C2,[77],'bar',{}),
('ROOM SERVICE 24 HOURS',C2,[53,113],'food',{}),
('COME EVENING',C3,[122],'night',{}),
('NIGHTLY ENTERTAINMENT · THE THEATER',C3,[101,123],'night',{}),
('THE NIGHTCLUB',C3,[32],'night',{}),
('THE ARCADE',C3,[26,37],'night',{}),
('DREAMS SPA BY PEVONIA',C3,[1,15],'spa',{}),
('COUPLES ROOMS · SAUNA · HOT TUB · STEAM ROOM',C3,[84,46],'spa',{}),
('MOON PALACE GOLF · ABOUT 15 MIN BY CAR',C3,[47,103],'beach',{}),
('BACK IN YOUR ROOM',C4,[2],'room',{}),
('BALCONY OR PATIO · JETTED TUB',C4,[40,52,55],'room',{}),
('A/C · CEILING FANS · WORKSPACE',C4,[41,42,43],'room',{}),
('TERRACE HOT TUBS',C4,[58,59,81],'room',{}),
('PRIVATE POOLS AT THE DOOR',C4,[104,60,112],'room',{}),
('FREE WI-FI · FREE PARKING',C4,[14,20],'room',{}),
('WHAT DO GUESTS SAY?',C5,[78],'room',{}),
('8.6 / 10 · FROM 1,503 REVIEWS',C5,[92],'room',{}),
('TOP MARKS: DINING · BEACH · POOL',C5,[86],'pool',{}),
('CLEAN ROOMS',C5,[64,65],'bath',{}),
('THE LOCATION',C6,[44],'aer',{}),
('AIRPORT ABOUT 20 MIN · PLAYA DEL CARMEN ABOUT 40 MIN',C6,[],'aer',{}),
('TWO QUICK TIPS',C7,[3],'room',{}),
('BOOK THE SPA AHEAD',C7,[],'spa',{}),
('PLAN YOUR DINNERS',C7,[51],'food',{}),
('SPA DAYS · DINNERS BY THE SEA · A REEF PARK NEXT DOOR',C7,[],'aer',{}),
]
EXC={16,29,35,38,39,87,98,100,118,12,13,21,25,33,82,105,69,71,117}
POOLS=dict(
 aer=[6,9,27,85,4,44,10,7,18,45,93,91],pool=[93,91,89,86,99,102,47,114,85],
 food=[109,110,124,11,19,34,108,49,48,107,94,53,113,50,51,67],
 room=[2,40,41,42,43,52,55,58,59,60,61,62,63,64,65,66,68,70,72,73,74,75,76,78,79,80,81,92,104,112,115,116,14,20,31],bath=[54,55,56,62,63,64,65,66,36],gym=[22,97,88,103,47],
 beach=[7,18,27,6,91],loc=[44,4,9,10],night=[122,101,123,32,26,37,5,77,8],spa=[1,15,84,46,3,36,57],
 bar=[77,8,102,32],any=[x for x in list(range(1,125)) if x not in EXC])
spec0=S0
EXC={16,29,35,38,39,87,98,100,118,12,13,21,25,33,82,105,69,71,117}
used=set();spec=[]
for cap,chip,ph,th,ex in spec0:
    out=[]
    for p in ph:
        if p not in used: out.append(p);used.add(p)
    if not out:
        for p in POOLS[th]:
            if p not in used and p not in EXC: out.append(p);used.add(p);break
    if not out:
        for p in [q for v in POOLS.values() for q in v]+[x for x in list(range(1,125)) if x not in EXC]:
            if p not in used: out.append(p);used.add(p);break
    spec.append((cap,chip,out,th,ex))
assert len(spec)==len(LONG),(len(spec),len(LONG))
import os
if os.path.exists('/home/claude/work/drc/pieces.json'):
    P=json.load(open('/home/claude/work/drc/pieces.json'))
    from drc_texts import CALLS
    dur=[]
    for ck,ps in CALLS.items():
        for j,l in enumerate([l for l in LONG if l[0] in ps]):
            st,en,gap=P[ck][j];dur.append(en-st+gap)
    L=[]
    for i,sp in enumerate(spec):
        ex=dict(sp[4]);ex['per']=max(2.0,min(6.5,dur[i]/len(sp[2])))
        L.append((LONG[i][0],LONG[i][2],sp[0],sp[1],sp[2],sp[3],ex))
TTS=['DREAMS RIVIERA','CANCÚN']
S=[
('A SPA DAY · DINNERS BY THE SEA',[93],'pool',dict(big=True,title=TTS,flag=True,per=4.0)),
('DREAMS RIVIERA CANCÚN · PUERTO MORELOS',[9],'aer',dict(per=3.5)),
('NINE RESTAURANTS · A SWIM-UP BAR · A NIGHTCLUB',[49,8,32],'food',dict(per=3.0)),
('A REEF NATIONAL PARK · 3 MIN ON FOOT',[7,46],'beach',dict(per=3.5)),
('GUESTS GIVE IT 8.6 / 10',[86],'pool',dict(per=4.0)),
('FULL TOUR ON MY CHANNEL',[27],'aer',dict(per=3.5)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1])

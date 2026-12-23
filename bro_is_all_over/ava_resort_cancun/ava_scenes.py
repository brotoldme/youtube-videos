import json
from ava_texts import LONG,SHORT
TT=['AVA RESORT','CANCÚN']
C1='THE WATER';C2='FOOD & DRINKS';C3='NIGHTS & ACTIVITIES';C4='THE ROOMS';C5='WHAT GUESTS SAY';C6='THE AREA';C7='GOOD TO KNOW'
POOLS={'aer':[6,18,20,49,98,97,32,135,110,115,152,57,9,17,136],'pool':[135,136,110,115,152,57,98,97],'food':[19,22,8,14,58,59,99,137,138,139,140,141,142,143,144,145,146,147,148,149,150,159],'room':[46,47,48,88,89,90,121,122,123,154,155,156,157,160,164,167,168,171,172],'bath':[3,60,61,68,69,70,71],'gym':[112,113,38,111],'beach':[9,97,57,152,115,135],'night':[53,27,36,134,14,16,126,169,104,103,7],'spa':[94,24,93,5,95,96,37,39]}
S0=[
('A GIANT LAGOON · 14 RESTAURANTS · A HOT TUB IN EVERY ROOM',None,[49],'aer',dict(big=True,title=TT,flag=True)),
('AVA RESORT CANCÚN · THE HOTEL ZONE',C1,[18],'aer',{}),
('THE WATER · FOOD · NIGHTS · ROOMS · AREA',C1,[6,20],'aer',{}),
('STAY TO THE END · WHAT GUESTS SAY',C1,[98],'aer',{}),
('1,622 ROOMS · BEACHFRONT',C1,[17],'aer',{}),
('WATER FIRST',C1,[135],'pool',{}),
('AVA BAY · A LAGOON OF ALMOST 3 ACRES',C1,[115,136],'pool',{}),
('SWIM · KAYAK · PADDLEBOARD · FLOATING CABANAS',C1,[10,124],'pool',{}),
('6 OUTDOOR POOLS · 1 ADULTS-ONLY',C1,[97,57],'pool',{}),
('2 SWIM-UP BARS · 2 POOLSIDE BARS',C1,[152],'pool',{}),
('A FREE WATER PARK · THE BEACH STEPS AWAY',C1,[32,9],'aer',{}),
('TIME TO EAT',C2,[19],'food',{}),
('14 RESTAURANTS · FREE BREAKFAST 7 AM TO NOON',C2,[58,141],'food',{}),
('CHEZ MOI · VERANDA · BAO',C2,[143,144,145],'food',{}),
('BLACK IRON · LIVO · COPAL',C2,[137,138,147],'food',{}),
('KITA & MINAMI · TEPPANYAKI',C2,[99],'food',{}),
('FOOD DISTRICT · PLAZA MX · BAKERY · ICE CREAM',C2,[22,59,8],'food',{}),
('ROOM SERVICE 24 HOURS · MINIBAR INCLUDED',C2,[30,148],'food',{}),
('AS THE SUN SETS',C3,[53],'night',{}),
('LIVE MUSIC · THEATRICAL SHOWS',C3,[27,36],'night',{}),
('THE NIGHTCLUB · LOCAL DJS',C3,[134,14],'night',{}),
('A DAY CLUB · ADULTS ONLY',C3,[16,150],'night',{}),
('BOWLING · ESCAPE ROOM · LASER TAG · ARCADE (EXTRA)',C3,[103,104,7,126],'night',{}),
('SPA · HYDROTHERAPY · MASSAGE (BOOK AHEAD)',C3,[94,24,93],'spa',{}),
('GYM · YOGA · PICKLEBALL · GOLF NEARBY',C3,[112,111,42],'gym',{}),
('TIME TO REST',C4,[12],'room',{}),
('A PRIVATE HOT TUB IN EVERY ROOM',C4,[62,63,66],'room',{}),
('OCEANFRONT ROOM · 2 QUEEN BEDS · 463 SQ FT',C4,[46,47,48],'room',{}),
('RAINFALL SHOWERS · 65-INCH TVS · MINIBAR',C4,[3,60,68],'bath',{}),
('SUNDECK SUITE · 635 SQ FT · 6-PERSON HOT TUB',C4,[31,84,65],'room',{}),
('PANORAMIC SUITES · 2 BEDROOMS · ABOUT 1,300 SQ FT',C4,[75,76,21],'room',{}),
('PENTHOUSE SUITE · 1 BEDROOM · 1,356 SQ FT',C4,[11,72],'room',{}),
('FREE WIFI · FREE VALET PARKING · CLEAN ROOMS',C4,[13,34],'room',{}),
('WHAT DO GUESTS THINK?',C5,[45],'room',{}),
('8.6 / 10 · FROM 1,875 REVIEWS',C5,[89],'room',{}),
('FRIENDLY STAFF · DINNER RESTAURANTS · SPOTLESS ROOMS',C5,[140,142],'food',{}),
('TIP: RESERVE A LA CARTE DINNERS EARLY',C5,[146,149,159],'food',{}),
('GETTING HERE IS EASY',C6,[120],'aer',{}),
('CANCÚN AIRPORT · ABOUT 15 TO 25 MIN BY CAR',C6,[161,78],'aer',{}),
('PUERTO MORELOS REEF NATIONAL PARK NEXT DOOR',C6,[133],'beach',{}),
('DELFINES BEACH · ABOUT 15 MIN DRIVE',C6,[173,4],'beach',{}),
('CHECK-IN 3 PM · CHECK-OUT NOON · AGE 18+',C7,[1,55],'room',{}),
('A GIANT LAGOON · GREAT DINING · A HOT TUB ON YOUR TERRACE',C7,[2,83],'room',{}),
]
spec0=S0
EXC={108,110,26,52,109,119,125,127,128,129,130,131,132,162,163,166,178,180,194}
used=set();spec=[]
for cap,chip,ph,th,ex in spec0:
    out=[]
    for p in ph:
        if p not in used: out.append(p);used.add(p)
    if not out:
        for p in POOLS[th]:
            if p not in used and p not in EXC: out.append(p);used.add(p);break
    if not out:
        for p in [q for v in POOLS.values() for q in v]+[x for x in list(range(1,198)) if x not in EXC]:
            if p not in used: out.append(p);used.add(p);break
    spec.append((cap,chip,out,th,ex))
assert len(spec)==len(LONG),(len(spec),len(LONG))
import os
if os.path.exists('/home/claude/work/avl/pieces.json'):
    P=json.load(open('/home/claude/work/avl/pieces.json'))
    from ava_texts import CALLS
    dur=[]
    for ck,ps in CALLS.items():
        for j,l in enumerate([l for l in LONG if l[0] in ps]):
            st,en,gap=P[ck][j];dur.append(en-st+gap)
    L=[]
    for i,sp in enumerate(spec):
        ex=dict(sp[4]);ex['per']=max(2.0,min(6.5,dur[i]/len(sp[2])))
        L.append((LONG[i][0],LONG[i][2],sp[0],sp[1],sp[2],sp[3],ex))
TTS=['AVA RESORT','CANCÚN']
S=[
('A PRIVATE HOT TUB ON EVERY TERRACE',[1],'room',dict(big=True,title=TTS,flag=True,per=4.0)),
('AVA RESORT CANCÚN · THE HOTEL ZONE',[18],'aer',dict(per=3.5)),
('A LAGOON OF ALMOST 3 ACRES',[20,115],'aer',dict(per=4.0)),
('14 RESTAURANTS · A FREE WATER PARK · A NIGHTCLUB',[99,32,36],'food',dict(per=3.0)),
('GUESTS GIVE IT 8.6 / 10',[89],'room',dict(per=4.0)),
('FULL TOUR ON MY CHANNEL',[6],'aer',dict(per=3.5)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={'p001.jpg':0.25}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1])

import json
from jb_texts import LONG,SHORT
TT=['JOLLY BEACH','ANTIGUA']
C1='THE RESORT';C2='POOLS & WATER';C3='THE BEACH';C4='FOOD & DRINKS';C5='EVENINGS';C6='THE ROOMS';C7='SPA & GYM';C8='THE LOCATION';C9='WHAT GUESTS SAY';C10='GOOD TO KNOW';C11='WHO IT FITS'
POOLS={'aer':[2,41,51,58,59,60,75,76,77,78,79,81,83,33],'pool':[91,92,94,97,102,103,107,83,81],'beach':[80,85,86,90,95,96,98,99,93,89],'food':[55,62,65,66,67,72,73,108,111,112,116,44,43],'night':[71,72,73,65,66,67,111],'spa':[39,57,50,38,45],'room':[7,9,10,11,18,19,20,21,23,25,26,30,68,70,115,16,17,13,24,27,31]}
spec0=[
('SWIM-UP BAR · WHITE SAND · TURQUOISE WATER',None,[1,59],'aer',dict(big=True,title=TT,flag=True)),
('JOLLY BEACH ANTIGUA · ALL-INCLUSIVE',C1,[60],'aer',{}),
('POOLS · BEACH · FOOD · ROOMS · AREA',C1,[76],'aer',{}),
('STAY TO THE END · WHAT GUESTS SAY',C1,[78],'aer',{}),
('THE WATER COMES FIRST',C2,[81],'pool',{}),
('2 OUTDOOR POOLS · SUN LOUNGERS',C2,[100,101],'pool',{}),
('SWIM-UP BAR · POOLSIDE BAR',C2,[105,104],'pool',{}),
('THEN HEAD TO THE SAND',C3,[96],'beach',{}),
('WHITE SAND · UMBRELLAS · VOLLEYBALL',C3,[93,47],'beach',{}),
('SNORKELING · KAYAKING · PADDLEBOARDING',C3,[84,88,87],'beach',{}),
('ALL THAT SWIMMING BUILDS AN APPETITE',C4,[54],'food',{}),
('BREAKFAST · LUNCH · DINNER',C4,[109,110],'food',{}),
('COCONUT GRILL · THE PALMS · PIZZA FACTORY',C4,[48,63,69],'food',{}),
('THE COFFEE SHOP',C4,[113,114],'food',{}),
('WHEN THE SUN GOES DOWN',C5,[33],'night',{}),
('A DRINK AT THE POOL BAR · BILLIARDS',C5,[71,38],'night',{}),
('A STROLL THROUGH THE GARDENS',C5,[4,34],'night',{}),
("WHERE YOU'LL SLEEP",C6,[74],'room',{}),
('BALCONY OR PATIO · A/C · CEILING FAN',C6,[8,15],'room',{}),
('KING · QUEEN · TWIN · OCEAN VIEWS',C6,[14,28,42],'room',{}),
('DAILY HOUSEKEEPING',C6,[12],'room',{}),
('ISLAND SPA · MASSAGE · FACIAL · BODY TREATMENT',C7,[50,57],'spa',{}),
('GYM · 2 TENNIS COURTS · BASKETBALL',C7,[39],'spa',{}),
('FREE SELF PARKING · FREE WI-FI IN PUBLIC AREAS',C7,[56,61],'spa',{}),
('JOLLY HARBOUR · VALLEY CHURCH BEACH 2 MIN BY CAR',C8,[79],'aer',{}),
('SUPERMARKET · RESTAURANTS · TAXIS',C8,[46,3],'aer',{}),
('AIRPORT ABOUT 29 MIN BY CAR',C8,[77],'aer',{}),
('WHAT DO GUESTS MAKE OF IT?',C9,[45],'spa',{}),
('7 / 10 · MORE THAN 1,200 RATINGS',C9,[2],'aer',{}),
('BEACH · FRIENDLY STAFF · POOL',C9,[5,36],'spa',{}),
('A FEW TIPS',C10,[37],'aer',{}),
('OLDER ROOMS · LET THE BEACH DO THE WORK',C10,[22],'room',{}),
('NO CASH · BRING A CARD + ID',C10,[],'beach',{}),
('CHECK-OUT BEFORE 11 AM · AGES 12+',C10,[],'pool',{}),
('SOME FEES PAID AT THE PROPERTY',C10,[],'aer',{}),
('BEAUTIFUL BEACH · EASY PACE · SWIM-UP BAR',C11,[83],'pool',{}),
('LINK IN THE DESCRIPTION',C11,[],'aer',{}),
]
EXC={106,35}
used=set();spec=[]
for cap,chip,ph,th,ex in spec0:
    out=[]
    for p in ph:
        if p not in used: out.append(p);used.add(p)
    if not out:
        for p in POOLS[th]:
            if p not in used and p not in EXC: out.append(p);used.add(p);break
    if not out:
        for p in [q for v in POOLS.values() for q in v]+[x for x in range(1,117) if x not in EXC]:
            if p not in used: out.append(p);used.add(p);break
    spec.append((cap,chip,out,th,ex))
assert len(spec)==len(LONG),(len(spec),len(LONG))
import os
if os.path.exists('/home/claude/work/jb/pieces.json'):
    P=json.load(open('/home/claude/work/jb/pieces.json'))
    from jb_texts import CALLS
    dur=[]
    for ck,ps in CALLS.items():
        for j,l in enumerate([l for l in LONG if l[0] in ps]):
            st,en,gap=P[ck][j];dur.append(en-st+gap)
    L=[]
    for i,sp in enumerate(spec):
        ex=dict(sp[4]);ex['per']=max(2.0,min(6.5,dur[i]/len(sp[2])))
        L.append((LONG[i][0],LONG[i][2],sp[0],sp[1],sp[2],sp[3],ex))
TTS=['JOLLY BEACH','ANTIGUA']
S=[
('SWIM-UP BAR · WHITE SAND · TURQUOISE WATER',[1],'aer',dict(big=True,title=TTS,flag=True,per=4)),
('JOLLY HARBOUR · ANTIGUA',[76],'aer',dict(per=4)),
('POOLS · SWIM-UP BAR · POOLSIDE BAR',[105,100],'pool',dict(per=2)),
('SNORKELING · KAYAKING · PADDLEBOARDING',[84,88],'beach',dict(per=2)),
('GUESTS PRAISE THE BEACH, STAFF AND POOL',[36],'spa',dict(per=4)),
('AIRPORT ABOUT 29 MIN AWAY',[77],'aer',dict(per=4)),
('FULL TOUR ON MY CHANNEL',[59],'aer',dict(per=9)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1])

import json
from rrp_texts import LONG,SHORT
TT=['RIU REPÚBLICA','PUNTA CANA']
C1='THE POOLS';C2='FOOD & DRINKS';C3='NIGHTLIFE & ACTIVITIES';C4='THE ROOMS';C5='WHAT GUESTS SAY';C6='THE AREA';C7='GOOD TO KNOW'
POOLS={'aer':[1,4,6,9,29,45,46,47],'pool':[82,83,84,79,81,85,86,80],'food':[8,31,70,69,74,78,62,66,57,59,63,52,54,58,61,64,73,77],'room':[2,32,34,39,42,50,13,23,41,40],'bath':[3,37],'gym':[16,26,36],'beach':[7,33,18,6,1,45],'night':[10,38,48,53,49,51],'bar':[72,75,12,24,35,55,67,71]}
spec0=[
('ADULTS ONLY · A WATER PARK · A NIGHTCLUB',None,[1],'aer',dict(big=True,title=TT,flag=True)),
('RIU REPÚBLICA · PUNTA CANA',C1,[4],'aer',{}),
('POOLS · FOOD · ROOMS · AREA',C1,[29],'aer',{}),
('STAY TO THE END · WHAT GUESTS SAY',C1,[51],'night',{}),
("LET'S START WITH THE BEACH",C1,[6],'beach',{}),
('ARENA GORDA BEACH · DIRECT ACCESS',C1,[7,33],'beach',{}),
('ADULTS ONLY · AGE 18+',C1,[9],'aer',{}),
('ON TO THE POOLS',C1,[45],'aer',{}),
('5 OUTDOOR POOLS · 3 WITH A SWIM-UP BAR',C1,[82,83,84],'pool',{}),
('FREE ACCESS TO SPLASH WATER WORLD',C1,[47,46],'aer',{}),
('A HOT TUB · A STEAM ROOM',C1,[68,76,65],'pool',{}),
('SUN LOUNGERS · A BEACH BAR',C1,[71,79,86],'pool',{}),
('TIME TO EAT',C2,[20],'food',{}),
('9 RESTAURANTS · FREE BREAKFAST BUFFET',C2,[8,31],'food',{}),
('LA ALTAGRACIA · MANGÚ · LIVE COOKING',C2,[70,69,74],'food',{}),
('MANGÚ: BREAKFAST, LUNCH, DINNER',C2,[78],'food',{}),
('TARANTELLA · ITALIAN · KAORI · ASIAN',C2,[62,66,57],'food',{}),
('STEAK HOUSE · À LA CARTE · GRILLS',C2,[59,63],'food',{}),
('SNACKS AND DRINKS ALL DAY',C2,[72,75,12],'bar',{}),
('WHEN THE SUN GOES DOWN',C3,[24],'bar',{}),
('RIU PARTY · THEMED EVENTS · A NIGHTCLUB',C3,[10,38,48],'night',{}),
('DAILY ACTIVITIES AND SHOWS',C3,[53,49,51],'night',{}),
('KAYAKING · BEACH VOLLEYBALL · FITNESS CLASSES',C3,[28,36],'gym',{}),
('BILLIARDS · A FULLY EQUIPPED GYM',C3,[16,26],'gym',{}),
('RENOVA SPA · MASSAGE · MANI-PEDI · BODY TREATMENTS',C3,[5,25],'gym',{}),
('BEACH WEDDINGS HOSTED HERE',C3,[15],'beach',{}),
('WHERE WILL YOU SLEEP?',C4,[2],'room',{}),
('1,382 ROOMS · 44 ROOM OPTIONS',C4,[19,44],'aer',{}),
('DOUBLE ROOM · 377 SQ FT · 2 DOUBLES OR 1 KING',C4,[32,34],'room',{}),
('PARTIAL OCEAN VIEW · OCEAN VIEW',C4,[39,42],'room',{}),
('TRIPLE ROOM · 463 SQ FT',C4,[50,13],'room',{}),
('SUITE WITH A JETTED TUB · OCEAN VIEW',C4,[40,41],'room',{}),
('FAMILY ROOM · 2 BEDROOMS · 850 SQ FT · SLEEPS 6',C4,[23],'room',{}),
('A/C · SAFE · TV · COFFEE MAKER · BALCONY',C4,[3,37],'bath',{}),
('FREE WIFI IN THE ROOM',C4,[],'room',{}),
('CLEAN ROOMS',C4,[],'room',{}),
('WHAT DO GUESTS SAY?',C5,[35],'bar',{}),
('7.2 / 10 · FROM 6,789 REVIEWS',C5,[55],'bar',{}),
('TOP MARKS: THE BEACH · HELPFUL STAFF',C5,[30,56],'beach',{}),
('HERE IS THE AREA',C6,[27],'aer',{}),
('HARD ROCK GOLF CLUB 7 MIN WALK · CANA BAY GOLF CLUB 13 MIN',C6,[],'beach',{}),
('MACAO BEACH 16 MIN DRIVE · AIRPORT 25 TO 40 MIN',C6,[],'beach',{}),
('MANATI PARK · SCUBA · SNORKELING · WINDSURFING',C6,[],'beach',{}),
('24-HOUR FRONT DESK · TOUR DESK',C6,[17,22],'room',{}),
('CHECK-IN 3 PM TO 11 PM · CHECK-OUT NOON',C7,[11],'bar',{}),
('ADULTS ONLY · WATER PARK · NIGHTCLUB · LINK BELOW',C7,[],'aer',{}),
]
EXC=set()
used=set();spec=[]
for cap,chip,ph,th,ex in spec0:
    out=[]
    for p in ph:
        if p not in used: out.append(p);used.add(p)
    if not out:
        for p in POOLS[th]:
            if p not in used and p not in EXC: out.append(p);used.add(p);break
    if not out:
        for p in [q for v in POOLS.values() for q in v]+[x for x in list(range(1,87)) if x not in EXC]:
            if p not in used: out.append(p);used.add(p);break
    spec.append((cap,chip,out,th,ex))
assert len(spec)==len(LONG),(len(spec),len(LONG))
import os
if os.path.exists('/home/claude/work/rrp/pieces.json'):
    P=json.load(open('/home/claude/work/rrp/pieces.json'))
    from rrp_texts import CALLS
    dur=[]
    for ck,ps in CALLS.items():
        for j,l in enumerate([l for l in LONG if l[0] in ps]):
            st,en,gap=P[ck][j];dur.append(en-st+gap)
    L=[]
    for i,sp in enumerate(spec):
        ex=dict(sp[4]);ex['per']=max(2.0,min(6.5,dur[i]/len(sp[2])))
        L.append((LONG[i][0],LONG[i][2],sp[0],sp[1],sp[2],sp[3],ex))
TTS=['RIU REPÚBLICA','PUNTA CANA']
S=[
('ADULTS ONLY · A WATER PARK',[1],'aer',dict(big=True,title=TTS,flag=True,per=3.5)),
('RIU REPÚBLICA · PUNTA CANA',[46],'aer',dict(per=2.5)),
('9 RESTAURANTS · A NIGHTCLUB · 5 POOLS',[69,53],'food',dict(per=3.5)),
('GUESTS GIVE IT 7.2 / 10',[83],'pool',dict(per=3)),
('FULL TOUR ON MY CHANNEL',[6],'beach',dict(per=3.5)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1])

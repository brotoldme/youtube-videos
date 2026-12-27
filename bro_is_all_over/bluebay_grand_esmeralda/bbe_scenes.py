import json
from bbe_texts import LONG,SHORT
TT=['BLUEBAY','GRAND ESMERALDA']
spec0=[
('6 RESTAURANTS · WHITE SAND BEACH',None,[33],'aer',dict(big=True,title=TT,flag=True)),
('BLUEBAY GRAND ESMERALDA · PLAYA DEL CARMEN',None,[3],'aer',{}),
('FOOD · POOLS · BEACH · NIGHTLIFE · ROOMS · AREA',None,[30],'aer',{}),
('STAY TO THE END · WHAT GUESTS SAY',None,[6],'aer',{}),
("LET'S START AT THE TABLE",None,[10],'food',{}),
('THE RESORT HAS 6 RESTAURANTS',None,[21],'food',{}),
('FESTIVAL · INTERNATIONAL BUFFET',None,[36],'food',{}),
('JAAL HA · BUFFET BREAKFAST & LUNCH · À LA CARTE DINNER',None,[37,61],'food',{}),
("L'ATELIER · DON ISI · DI ROSSI",None,[62,63,40],'food',{}),
('SNACK BAR',None,[64],'pool',{}),
('MEALS · SNACKS · DRINKS INCLUDED · 24 H ROOM SERVICE',None,[11,7],'food',{}),
('À LA CARTE DINNERS · RESERVATION REQUIRED',None,[35],'food',{}),
('NEXT, HEAD TO THE WATER',None,[5],'aer',{}),
('3 OUTDOOR POOLS · HOT TUB · POOLSIDE BARS',None,[19,32,38],'pool',{}),
('WHITE SAND BEACH · KAYAKING · SNORKELING · WINDSURFING',None,[13,52],'beach',{}),
('ACTIVE DAYS ARE EASY',None,[55],'pool',{}),
('TENNIS · VOLLEYBALL · AEROBICS · YOGA · GYM',None,[4,58],'pool',{}),
('AS THE SUN SETS',None,[12],'night',{}),
('THEME PARTIES · LIVE PERFORMANCES · LOUNGE',None,[51,49],'pool',{}),
('WHEN IT\'S TIME TO REST',None,[31],'aer',{}),
('ABOUT 979 ROOMS · UP TO 4 FLOORS',None,[16,29],'aer',{}),
('DELUXE ROOMS · ABOUT 376 SQ FT · BALCONY · MINIBAR · WIFI',None,[1,15,23],'room',{}),
('GARDEN VIEW · PARTIAL OCEAN VIEW · OCEAN VIEW',None,[20,47],'room',{}),
('SUITES UP TO ABOUT 700 SQ FT · SOME WITH POOL ACCESS',None,[26,27],'room',{}),
('TO UNWIND, THERE\'S THE SPA',None,[18],'spa',{}),
('BLUEBAY SPA · BODY SCRUBS · HOT STONE · RESERVATIONS REQUIRED',None,[24,41],'spa',{}),
('BEYOND THE GATES',None,[43],'room',{}),
('EL CAMALEÓN GOLF · 7 MIN · TRES RIOS ECOPARK · 9 MIN',None,[44,45],'room',{}),
('PLAYA DEL CARMEN · 15 MIN · AIRPORT · 45 MIN',None,[46,65],'room',{}),
('FREE SELF PARKING',None,[42],'room',{}),
('HOW DO GUESTS RATE IT?',None,[53],'pool',{}),
('6.8 / 10 · FROM 1,244 REVIEWS',None,[56],'pool',{}),
('STAFF · GROUNDS · RESTAURANTS · POOLS · BEACH',None,[2,50],'beach',{}),
('BEFORE YOU GO',None,[],'any',{}),
('CHECK-IN 3 PM · CHECK-OUT NOON',None,[],'any',{}),
('MINIMUM CHECK-IN AGE 18',None,[],'any',{}),
('GRATUITIES ARE INCLUDED',None,[],'any',{}),
('LARGE GROUNDS · ASK FOR A GROUND FLOOR ROOM',None,[],'aer',{}),
('BOOK À LA CARTE DINNERS EARLY',None,[],'food',{}),
('RIVIERA MAYA · LINK BELOW',None,[],'beach',{}),
]
EXC=set()
THEMES=dict(aer=[33,0,3,9,29,30,31,16,6,5],pool=[19,32,34,49,50,51,52,55,58,60,64,53,56,38],food=[10,14,21,36,37,61,62,63,7,35,40],night=[12,35,7,40],room=[1,15,23,25,26,27,28,42,43,44,45,46,65,20,47,48,2,18,24,41,11],spa=[24,41,2,18,4],beach=[13,7,35,40],any=[n for n in range(66) if n not in (8,22,39,54,57,59,17)])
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
if os.path.exists('/home/claude/work/bbe/pieces.json'):
    P=json.load(open('/home/claude/work/bbe/pieces.json'))
    from bbe_texts import CALLS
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
('6 RESTAURANTS · RIVIERA MAYA',[33],'aer',dict(big=True,title=TTS,flag=True,per=4.5)),
('BLUEBAY GRAND ESMERALDA',[3],'aer',dict(per=3)),
('POOLS · WHITE SAND BEACH',[34,13],'pool',dict(per=2.5)),
('MEALS · SNACKS · DRINKS INCLUDED',[37,53],'food',dict(per=3)),
('FULL TOUR ON MY CHANNEL',[0],'aer',dict(per=3)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1])

import json
from ibc_texts import LONG,SHORT
TT=['IBEROSTAR','SELECTION CANCÚN']
C1='THE POOLS';C2='FOOD & DRINKS';C3='NIGHTS & ACTIVITIES';C4='THE ROOMS';C5='WHAT GUESTS SAY';C6='THE AREA';C7='GOOD TO KNOW'
S0=[
('A SHOW EVERY NIGHT · AN INFINITY POOL · OCEAN VIEWS',None,[1],'aer',dict(big=True,title=TT,flag=True)),
('IBEROSTAR SELECTION CANCÚN · THE HOTEL ZONE',C1,[40],'aer',{}),
('THE POOLS · FOOD · NIGHTS · ROOMS · AREA',C1,[5,28],'aer',{}),
('STAY TO THE END · WHAT GUESTS SAY',C1,[18],'aer',{}),
('426 ROOMS · AAA FOUR DIAMOND',C1,[42],'aer',{}),
('THE DAY BEGINS AT THE POOLS',C1,[44],'pool',{}),
('LA PERLA · A SWIM-UP BAR IN THE POOL',C1,[87],'pool',{}),
('ACTIVITY POOL · SPLASH POOL · QUIET POOL',C1,[88,89],'pool',{}),
('A FREE WATER PARK',C1,[84,86],'pool',{}),
('BEACH TOWELS INCLUDED · BALINESE BEDS EXTRA',C1,[27,4],'beach',{}),
('YOGA · VOLLEYBALL · TENNIS',C1,[9,85,99],'gym',{}),
('ONCE YOU ARE HUNGRY',C2,[8],'food',{}),
('FREE BREAKFAST BUFFET · THEMED DINNER NIGHTS',C2,[46],'food',{}),
('TRATTORIA LA HORMA · WOOD-FIRED ITALIAN',C2,[23],'food',{}),
('NAGA HIBACHI · TEPPANYAKI · RESERVATION REQUIRED',C2,[26],'food',{}),
('LA PARRILLA STEAK HOUSE · AL MAR · CARIBBEAN',C2,[78],'food',{}),
('BURGER BOX · TAQUERÍA · STARCAFÉ 24 HOURS',C2,[32,49],'food',{}),
('LA PERLA · LAS OLAS · VERTIGO SPORTS BAR · FREE MINIBAR',C2,[48,16],'bar',{}),
('ROOM SERVICE 11 AM TO 11 PM',C2,[20],'food',{}),
('THEN EVENING ARRIVES',C3,[79],'night',{}),
('A PROFESSIONAL SHOW EVERY NIGHT',C3,[15],'night',{}),
('TEATRO BAR · NEXT TO THE STAGE',C3,[],'night',{}),
('LAS PALMAS LOBBY BAR · PIANO AFTER 7 PM',C3,[7],'night',{}),
('SPORTS & ACTIVITIES ALL DAY',C3,[14],'gym',{}),
('SENSATIONS SPA · HYDROTHERAPY · MASSAGE (BOOK AHEAD)',C3,[11,17,90],'spa',{}),
('18-HOLE GOLF NEARBY · DIVE CENTER',C3,[13,22],'gym',{}),
('UPSTAIRS, THE VIEW TAKES OVER',C4,[6],'room',{}),
('PREMIUM OCEAN VIEW · ALMOST 400 SQ FT · SLEEPS 4',C4,[2,72,71],'room',{}),
('OCEANFRONT VILLA · 624 SQ FT',C4,[37,67],'room',{}),
('SWIM-OUT BEACHFRONT VILLA',C4,[73,80],'room',{}),
('OCEANFRONT SUITE · 958 SQ FT',C4,[21,61],'room',{}),
('TERRACE WITH A JACUZZI · 1,044 SQ FT',C4,[12,19],'room',{}),
('MASTER SUITE · 1,475 SQ FT · PENTHOUSE 3,713',C4,[76,93],'room',{}),
('FREE MINIBAR · SAFE · WI-FI · PARKING',C4,[3,35,50],'bath',{}),
('WHAT DO TRAVELERS SAY?',C5,[39],'room',{}),
('8.4 / 10 · FROM 1,288 REVIEWS',C5,[38],'room',{}),
('FRIENDLY STAFF · CLEAN ROOMS',C5,[66,64],'room',{}),
('GREAT FOOD · NIGHT SHOWS · SWIM-UP BAR',C5,[91],'pool',{}),
('THE LOCATION',C6,[43],'aer',{}),
('LAGOON 1 MIN · MALLS ABOUT 2 MIN ON FOOT',C6,[10,41],'loc',{}),
('CANCÚN AIRPORT · ABOUT 24 MIN BY CAR',C6,[],'aer',{}),
('A FEW TIPS BEFORE YOU BOOK',C7,[45],'room',{}),
('RESERVE THE HIBACHI · BOOK THE SPA',C7,[],'spa',{}),
('CHOOSE AN OCEAN VIEW CATEGORY',C7,[69,74,75],'room',{}),
('AN INFINITY POOL · A SHOW EVERY NIGHT · THE OCEAN AT YOUR WINDOW',C7,[],'aer',{}),
]
POOLS=dict(
 aer=[1,5,18,28,40,42,43,41,4],pool=[44,87,88,89,77,90,91,92,84,86,85,27,79],
 food=[8,46,23,26,78,32,48,49,20,7],
 room=[2,21,31,36,37,38,39,61,62,63,64,65,66,67,68,69,70,71,72,82,83,93,94,96,97,98,6,12,19,76],bath=[3,35,50,51,53,54,55,56,57,58,59,95],gym=[14,99,9,24,13,22],
 beach=[79,9,24,4,43,27],loc=[28,40,42,10,41],night=[79,16,7,20,45,15,32],spa=[11,17,90,91,92],
 bar=[48,49,16,87],any=[x for x in list(range(1,100)) if x not in {25,30,33,34,47}])
spec0=S0
EXC={25,30,33,34,47}
used=set();spec=[]
for cap,chip,ph,th,ex in spec0:
    out=[]
    for p in ph:
        if p not in used: out.append(p);used.add(p)
    if not out:
        for p in POOLS[th]:
            if p not in used and p not in EXC: out.append(p);used.add(p);break
    if not out:
        for p in [q for v in POOLS.values() for q in v]+[x for x in list(range(1,100)) if x not in EXC]:
            if p not in used: out.append(p);used.add(p);break
    spec.append((cap,chip,out,th,ex))
assert len(spec)==len(LONG),(len(spec),len(LONG))
import os
if os.path.exists('/home/claude/work/ibc/pieces.json'):
    P=json.load(open('/home/claude/work/ibc/pieces.json'))
    from ibc_texts import CALLS
    dur=[]
    for ck,ps in CALLS.items():
        for j,l in enumerate([l for l in LONG if l[0] in ps]):
            st,en,gap=P[ck][j];dur.append(en-st+gap)
    L=[]
    for i,sp in enumerate(spec):
        ex=dict(sp[4]);ex['per']=max(2.0,min(6.5,dur[i]/len(sp[2])))
        L.append((LONG[i][0],LONG[i][2],sp[0],sp[1],sp[2],sp[3],ex))
TTS=['IBEROSTAR','SELECTION CANCÚN']
S=[
('A SHOW EVERY NIGHT · AN INFINITY POOL',[44],'pool',dict(big=True,title=TTS,flag=True,per=4.0)),
('IBEROSTAR SELECTION CANCÚN · THE HOTEL ZONE',[40],'aer',dict(per=3.5)),
('A FREE WATER PARK · WOOD-FIRED ITALIAN · TEPPANYAKI',[84,23,26],'food',dict(per=3.0)),
('OCEAN VIEWS · VILLAS WITH A POOL AT THE DOOR',[71,73],'room',dict(per=4.0)),
('GUESTS GIVE IT 8.4 / 10',[89],'pool',dict(per=4.0)),
('FULL TOUR ON MY CHANNEL',[5],'aer',dict(per=3.5)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1])

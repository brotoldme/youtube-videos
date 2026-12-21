import json
from wa_texts import LONG,SHORT
TT=['WYNDHAM ALLTRA','PUNTA CANA']
C1='THE RESORT';C2='POOLS & WATER';C3='THE BEACH';C4='FOOD & DRINKS';C5='NIGHTS OUT';C6='THE ROOMS';C7='SPA & GYM';C8='THE LOCATION';C9='WHAT GUESTS SAY';C10='GOOD TO KNOW';C11='WHO IT FITS'
POOLS={'aer':[4,9,30,31,32,33,1,6,15],'pool':[41,47,49,53,52,37,38,44,12],'beach':[15,21,56,42,34,50,39],'food':[11,17,16,51,23,14,20,35,25],'night':[53,66,39,20,35,25],'spa':[54,55,3,5,8,18],'room':[2,13,19,22,24,26,27,28,29,57,58,59,60,61,62,63,64,65,67]}
spec0=[
('POOL AROUND A PALM ISLAND · LAZY RIVER · SWIM-UP BAR',None,[1,12],'pool',dict(big=True,title=TT,flag=True)),
('WYNDHAM ALLTRA PUNTA CANA',C1,[4],'aer',{}),
('UVERO ALTO · ON THE BEACH',C1,[9],'aer',{}),
('POOLS · BEACH · FOOD · NIGHTS · ROOMS',C1,[30],'aer',{}),
('STAY TO THE END · WHAT GUESTS SAY',C1,[31],'aer',{}),
('THE WATER COMES FIRST',C2,[41],'pool',{}),
('2 OUTDOOR POOLS · LAZY RIVER · WATERSLIDE',C2,[32,47],'pool',{}),
('FREE WATER PARK ACCESS · A SHORT DRIVE',C2,[38,44],'pool',{}),
('SWIM-UP BAR · POOLS OPEN 8 AM – 7 PM',C2,[52],'pool',{}),
('POOL WALK-OUT ROOMS',C2,[37],'pool',{}),
('THEN HEAD TO THE SAND',C3,[15],'beach',{}),
('PALM TREES · SUN LOUNGERS · BEACH TOWELS',C3,[21,42],'beach',{}),
('SNORKELING · KAYAKING',C3,[34],'beach',{}),
('ALL THAT SWIMMING BUILDS AN APPETITE',C4,[16],'food',{}),
('FREE BREAKFAST BUFFET',C4,[51],'food',{}),
('RESTAURANTS · SEAFOOD · LOCAL CUISINE',C4,[11,17],'food',{}),
('A COFFEE SHOP BETWEEN MEALS',C4,[23],'food',{}),
('WHEN THE SUN GOES DOWN',C5,[53],'night',{}),
('SHOWS · BARS & LOUNGES',C5,[66,20],'night',{}),
('A SPORTS BAR',C5,[35],'night',{}),
('FREE STOCKED MINIBAR IN EVERY ROOM',C5,[26],'room',{}),
("WHERE YOU'LL SLEEP",C6,[2],'room',{}),
('620 ROOMS · BALCONY OR PATIO',C6,[13,57],'room',{}),
('SITTING AREA · MINIBAR · 24-HOUR ROOM SERVICE',C6,[59,63],'room',{}),
('TROPICAL VIEW · POOL WALK-OUT',C6,[22,28],'room',{}),
('TURKISH BATH · MASSAGE · REFLEXOLOGY',C7,[54,55],'spa',{}),
('SPA BY RESERVATION',C7,[3],'spa',{}),
('GYM · SNORKELING · KAYAKING',C7,[5],'spa',{}),
('FREE PARKING · SELF + VALET',C7,[18],'spa',{}),
('UVERO ALTO · WATER PARK 7 MIN BY CAR',C8,[8],'spa',{}),
('AIRPORT ABOUT 41 MIN BY CAR',C8,[24],'room',{}),
('WHAT DO GUESTS MAKE OF IT?',C9,[64],'room',{}),
('8.8 / 10 · NEARLY 1,700 RATINGS',C9,[65],'room',{}),
('FRIENDLY STAFF · CLEAN ROOMS · POOL',C9,[67],'room',{}),
('BEACH · SWIM-UP BAR',C9,[25],'night',{}),
('A FEW TIPS',C10,[29],'room',{}),
('BOOK SPA TREATMENTS AHEAD',C10,[61],'room',{}),
('GOVERNMENT ID + CARD · NO CASH',C10,[],'room',{}),
('41 MIN FROM THE AIRPORT',C10,[],'aer',{}),
('TRY EACH RESTAURANT',C10,[],'food',{}),
('LAZY RIVER · SWIM-UP BAR · BEACH',C11,[],'pool',{}),
('LINK IN THE DESCRIPTION',C11,[],'aer',{}),
]
used=set();spec=[]
for cap,chip,ph,th,ex in spec0:
    out=[]
    for p in ph:
        if p not in used: out.append(p);used.add(p)
    if not out:
        for p in POOLS[th]:
            if p not in used: out.append(p);used.add(p);break
    if not out:
        for p in [q for v in POOLS.values() for q in v]+[x for x in range(1,68) if x not in (7,10,36,40,43,45,46,48)]:
            if p not in used: out.append(p);used.add(p);break
    spec.append((cap,chip,out,th,ex))
assert len(spec)==len(LONG),(len(spec),len(LONG))
P=json.load(open('/home/claude/work/wa/pieces.json'))
from wa_texts import CALLS
dur=[]
for ck,ps in CALLS.items():
    for j,l in enumerate([l for l in LONG if l[0] in ps]):
        st,en,gap=P[ck][j];dur.append(en-st+gap)
L=[]
for i,sp in enumerate(spec):
    ex=dict(sp[4]);ex['per']=max(2.0,min(6.5,dur[i]/len(sp[2])))
    L.append((LONG[i][0],LONG[i][2],sp[0],sp[1],sp[2],sp[3],ex))

TTS=['WYNDHAM ALLTRA','PUNTA CANA']
S=[
('POOL AROUND A PALM ISLAND · LAZY RIVER · SWIM-UP BAR',[1],'pool',dict(big=True,title=TTS,flag=True,per=4)),
('PUNTA CANA · DOMINICAN REPUBLIC',[4],'aer',dict(per=4)),
('FREE WATER PARK ACCESS · WATERSLIDE',[38,44],'pool',dict(per=2)),
('SWIM-UP BAR',[12],'pool',dict(per=4)),
('RESTAURANTS · SHOWS · GYM',[16,66,5],'food',dict(per=1.3)),
('GUESTS RATE IT 8.8 / 10',[41],'pool',dict(per=4)),
('AIRPORT ABOUT 41 MIN AWAY',[30],'aer',dict(per=4)),
('FULL TOUR ON MY CHANNEL',[6],'aer',dict(per=9)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1])

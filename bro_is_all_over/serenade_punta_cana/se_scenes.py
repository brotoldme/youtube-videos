import json
from se_texts import LONG,SHORT
TT=['SERENADE','PUNTA CANA']
C1='THE RESORT';C2='POOLS & WATER PARK';C3='THE BEACH';C4='FOOD & DRINKS';C5='NIGHTS OUT';C6='THE ROOMS';C7='SPA & GYM';C8='THE LOCATION';C9='WHAT GUESTS SAY';C10='GOOD TO KNOW';C11='WHO IT FITS'
spec=[
('PRIVATE BEACH · LAGOON POOL · SWIM-UP BARS',None,[6,117,51],'pool',dict(big=True,title=TT,flag=True)),
('SERENADE PUNTA CANA BEACH & SPA',C1,[1],'aer',{}),
('CABEZA DE TORO · BAVARO LAGOON NEARBY',C1,[31],'aer',{}),
('POOLS · BEACH · FOOD · NIGHTS · ROOMS',C1,[18],'aer',{}),
('STAY TO THE END · WHAT GUESTS SAY',C1,[115],'aer',{}),
('THE POOLS COME FIRST',C2,[50],'pool',{}),
('3 OUTDOOR POOLS · WATERSLIDE · FREE WATER PARK',C2,[149,146,147],'pool',{}),
('2 SWIM-UP BARS · 2 POOL BARS',C2,[136,177,160],'pool',{}),
('POOL ACCESS 8 AM – 6:30 PM',C2,[158,174],'pool',{}),
('POOL ACCESS ROOMS · STEP INTO THE WATER',C2,[159,166,162],'pool',{}),
('THEN WALK TO THE BEACH',C3,[9],'beach',{}),
('PRIVATE BEACH · PALM TREES · UMBRELLAS',C3,[142,169,143],'beach',{}),
('BEACH VOLLEYBALL · BEACH UMBRELLAS',C3,[145,181,171],'beach',{}),
('ALL THAT SWIMMING BUILDS AN APPETITE',C4,[185],'food',{}),
('FREE BREAKFAST BUFFET',C4,[214,244],'food',{}),
('7 RESTAURANTS · MAIN BUFFET',C4,[61,23],'food',{}),
('ITALIAN · JAPANESE · MEDITERRANEAN · STEAKHOUSE',C4,[10,126,234,187],'food',{}),
('WHEN THE SUN GOES DOWN',C5,[19],'night',{}),
('LIVE MUSIC & CONCERTS',C5,[230,250],'night',{}),
('NIGHTCLUB',C5,[87,208],'night',{}),
('FREE STOCKED MINIBAR IN EVERY ROOM',C5,[76,97],'room',{}),
("WHERE YOU'LL SLEEP",C6,[37],'room',{}),
('603 ROOMS · 33 ROOM TYPES',C6,[13,78,83],'room',{}),
('A/C · SITTING AREA · MINIBAR · RAIN SHOWER',C6,[98,99,62],'room',{}),
('GARDEN VIEW OR POOL ACCESS',C6,[64,105,107],'room',{}),
('HYDROTHERAPY · BODY TREATMENTS · FACIALS',C7,[54,113,30],'spa',{}),
('SPA BY RESERVATION · ADULTS ONLY',C7,[29,40],'spa',{}),
('FITNESS & YOGA CLASSES',C7,[17,42,27],'spa',{}),
('FREE PARKING · FREE SHUTTLE TO BUS STATION',C7,[53,12],'room',{}),
('CABEZA DE TORO BEACH 3 MIN · BAVARO LAGOON 11 MIN WALK',C8,[32],'aer',{}),
('AIRPORT ABOUT 24 MIN BY CAR',C8,[116],'aer',{}),
('WHAT DO GUESTS MAKE OF IT?',C9,[120],'pool',{}),
('8 / 10 · NEARLY 7,000 RATINGS',C9,[52],'pool',{}),
('FRIENDLY STAFF · CLEAN ROOMS · POOLS',C9,[75,63,138],'room',{}),
('ENTERTAINMENT · SWIM-OUT ROOMS',C9,[236,167],'night',{}),
('A FEW TIPS',C10,[119],'aer',{}),
('SPA & MASSAGE: BOOK ON ARRIVAL',C10,[114,112],'spa',{}),
('CHECK-IN 3 PM · CHECK-OUT BEFORE NOON · ID + CARD',C10,[11,2],'room',{}),
('TIMESHARE OFFERS · POLITELY DECLINE',C10,[55,100],'room',{}),
("ASK ABOUT EACH NIGHT'S RESTAURANTS",C10,[182,183],'food',{}),
('PRIVATE BEACH · WATER PARK · LIVELY POOLS',C11,[123,122],'beach',{}),
('LINK IN THE DESCRIPTION',C11,[121],'aer',{}),
]
assert len(spec)==len(LONG),(len(spec),len(LONG))
P=json.load(open('/home/claude/work/se/pieces.json'))
from se_texts import CALLS
dur=[]
for ck,ps in CALLS.items():
    for j,l in enumerate([l for l in LONG if l[0] in ps]):
        st,en,gap=P[ck][j];dur.append(en-st+gap)
L=[]
for i,sp in enumerate(spec):
    ex=dict(sp[4]);ex['per']=max(2.0,min(6.5,dur[i]/len(sp[2])))
    L.append((LONG[i][0],LONG[i][2],sp[0],sp[1],sp[2],sp[3],ex))

TTS=['SERENADE','PUNTA CANA']
S=[
('PRIVATE BEACH · LAGOON POOL · SWIM-UP BARS',[6],'aer',dict(big=True,title=TTS,flag=True,per=4)),
('PUNTA CANA · DOMINICAN REPUBLIC',[1],'aer',dict(per=4)),
('FREE WATER PARK · 3 POOLS',[149,51],'pool',dict(per=2)),
('2 SWIM-UP BARS',[136],'pool',dict(per=4)),
('7 RESTAURANTS · NIGHTCLUB',[187,87],'food',dict(per=2)),
('GUESTS RATE IT 8 / 10',[52],'pool',dict(per=4)),
('AIRPORT ABOUT 24 MIN AWAY',[116],'aer',dict(per=4)),
('FULL TOUR ON MY CHANNEL',[4],'aer',dict(per=9)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1])

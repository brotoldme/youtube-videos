import json
from sn_texts import LONG,SHORT
TT=['SENATOR','PUERTO PLATA'];TTS=['SENATOR','PUERTO PLATA']
C1='THE RESORT';C2='POOLS';C3='THE BEACH';C4='FOOD & DRINKS';C5='NIGHTS OUT';C6='THE SUITES';C7='SENZIA SPA';C8='THE LOCATION';C9='WHAT GUESTS SAY';C10='GOOD TO KNOW';C11='WHO IT FITS'
spec=[
('STAY AT ONE · USE TWO',None,[0],'pool',dict(big=True,title=TT,flag=True)),
('PUERTO PLATA · DOMINICAN REPUBLIC',C1,[1,40],'aer',{}),
('FULL ACCESS TO PLAYA BACHATA NEXT DOOR',C1,[46,60],'aer',{}),
('POOLS · BEACH · FOOD · SUITES · SPA',C1,[34,49],'any',{}),
('STAY TO THE END · WHAT GUESTS SAY',C1,[41],'aer',{}),
('START WITH THE WATER',C2,[45],'pool',{}),
('2 OUTDOOR POOLS · SWIM-UP BAR · HOT TUBS',C2,[67,68],'pool',{}),
('SWIM-UP SUITES · STEP FROM YOUR TERRACE INTO THE POOL',C2,[16,69],'pool',{}),
('THE SAND BEGINS',C3,[62],'beach',{}),
('A KILOMETER OF GOLDEN SAND',C3,[32],'beach',{}),
('KAYAKING · WINDSURFING · SNORKELING · VOLLEYBALL',C3,[61],'beach',{}),
('ALL THAT SEA AIR BUILDS AN APPETITE',C4,[4],'food',{}),
('LARIMAR BUFFET · BREAKFAST 7 TO 10 AM',C4,[52,51],'food',{}),
('EMBERS · LA GRAPPA · ZAO',C4,[66,64,42],'food',{}),
('SPECIALTY RESTAURANTS: BOOK EARLY',C4,[63],'food',{}),
('PIZZA · GELATO · COFFEE',C4,[65,48],'food',{}),
('RESTAURANTS & BARS AT PLAYA BACHATA, TOO',C4,[53,72],'food',{}),
('WHEN THE SKY TURNS PINK',C5,[47],'night',{}),
('LEGENDS SPORTS BAR · POOL BAR · BEACH CLUB',C5,[29,26],'night',{}),
('SHOWS & PARTIES EVERY EVENING',C5,[30,33],'night',{}),
("WHERE YOU'LL SLEEP",C6,[11],'room',{}),
('567 SUITES · AC · SAFE · FREE MINIBAR · 49" TV',C6,[12,14,18],'room',{}),
('JUNIOR · OCEAN VIEW · SWIM-UP SUITES',C6,[19,20],'room',{}),
('FREE WI-FI',C6,[15],'room',{}),
('TIME TO UNWIND',C7,[35],'spa',{}),
('1,000 M² · HYDROTHERAPY · TURKISH BATH · SAUNA',C7,[38,39,22],'spa',{}),
('OCEAN-FRONT GYM · YOGA · TENNIS',C7,[36,27],'spa',{}),
("HERE'S WHERE IT SITS",C8,[2],'aer',{}),
('MAIMÓN BAY · 5 MIN WALK FROM AMBER COVE',C8,[23],'aer',{}),
('COFRESI BEACH 6 MIN · OCEAN WORLD 7 MIN · AIRPORT ABOUT 48 MIN',C8,[3,21],'any',{}),
('TROPICAL AVENUE · SHOPS · LIVE MUSIC',C8,[24],'night',{}),
('WHAT DO GUESTS MAKE OF IT?',C9,[57],'room',{}),
('8.0 / 10 · MORE THAN 2,200 GUEST RATINGS',C9,[58],'room',{}),
('THE BEACH · HELPFUL STAFF · CLEAN ROOMS',C9,[6,7],'room',{}),
('A FEW TIPS',C10,[55],'room',{}),
('ASK FOR A RENOVATED ROOM AT CHECK-IN',C10,[73],'room',{}),
('TEST YOUR AIR CONDITIONING ON ARRIVAL',C10,[59],'room',{}),
('SPA · DIVING · CIGAR & RUM BAR ARE EXTRAS',C10,[37],'any',{}),
('A LONG BEACH · A SPA · TWO RESORTS OF DINING',C11,[44],'room',{}),
('LINK IN THE DESCRIPTION',C11,[56],'room',{}),
]
assert len(spec)==len(LONG),(len(spec),len(LONG))
P=json.load(open('/home/claude/work/sn/pieces.json'))
from sn_texts import CALLS
dur=[]
for ck,ps in CALLS.items():
    for j,l in enumerate([l for l in LONG if l[0] in ps]):
        st,en,gap=P[ck][j];dur.append(en-st+gap)
L=[]
for i,sp in enumerate(spec):
    ex=dict(sp[4]);ex['per']=max(2.0,min(6.5,dur[i]/len(sp[2])))
    L.append((LONG[i][0],LONG[i][2],sp[0],sp[1],sp[2],sp[3],ex))
S=[
('STEP FROM YOUR TERRACE INTO A POOL',[16],'pool',dict(big=True,title=TTS,flag=True,per=4)),
('PUERTO PLATA · DOMINICAN REPUBLIC',[23],'aer',dict(per=6.0)),
('THE BEACH',[32],'beach',dict(per=4)),
('A KILOMETER OF GOLDEN SAND',[61],'beach',dict(per=4)),
('HUNGRY?',[4],'food',dict(per=4)),
('STEAKHOUSE · ITALIAN · TEPPANYAKI & SUSHI',[42],'food',dict(per=4)),
('A 1,000 M² SPA',[35],'spa',dict(per=4)),
('FULL ACCESS TO PLAYA BACHATA NEXT DOOR',[0],'aer',dict(per=4)),
('GUESTS GIVE IT 8 / 10',[45],'pool',dict(per=4)),
('FULL TOUR ON MY CHANNEL',[60],'aer',dict(per=9)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={'p023.jpg':0.5,'p016.jpg':0.5,'p001.jpg':0.35,'p002.jpg':0.4,'p032.jpg':0.4,'p061.jpg':0.4,'p004.jpg':0.5,'p042.jpg':0.5,'p035.jpg':0.5,'p000.jpg':0.3,'p045.jpg':0.5,'p060.jpg':0.5}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1])

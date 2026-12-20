import json
from sc_texts import LONG,SHORT
TT=['SUNSCAPE COCO','PUNTA CANA']
C1='THE RESORT';C2='WATER PARK & POOLS';C3='THE BEACH';C4='FOOD & DRINKS';C5='NIGHTS OUT';C6='THE ROOMS';C7='SPA & SPORTS';C8='THE LOCATION';C9='WHAT GUESTS SAY';C10='GOOD TO KNOW';C11='WHO IT FITS'
spec=[
('FIRE SHOW · FREE WATER PARK · 12+ RESTAURANTS',None,[38,90,52],'pool',dict(big=True,title=TT,flag=True)),
('ALL IN ONE RESORT IN PUNTA CANA',C1,[1],'aer',{}),
('4-STAR ALL-INCLUSIVE · DOMINICAN REPUBLIC',C1,[30],'aer',{}),
('CABEZA DE TORO · BAVARO LAGOON NEARBY',C1,[77],'aer',{}),
('POOLS · BEACH · FOOD · NIGHTS · ROOMS',C1,[4],'aer',{}),
('STAY TO THE END · WHAT GUESTS SAY',C1,[31],'aer',{}),
('THE WATER PARK COMES FIRST · FREE ENTRY',C2,[93],'pool',{}),
('WATERSLIDES INTO THE POOL',C2,[98,100],'pool',{}),
('7 OUTDOOR POOLS · LOUNGERS · UMBRELLAS',C2,[101,102,45],'pool',{}),
('SWIM-UP BAR · POOLS OPEN 9 AM – 7 PM',C2,[50,104],'pool',{}),
('3 BEACH BARS ON THE SAND',C3,[9,69],'beach',{}),
('PALM TREES · PALAPAS',C3,[19,82],'beach',{}),
('BEACH VOLLEYBALL · WATER SPORTS',C3,[44,26],'beach',{}),
('ALL THAT SPLASHING BUILDS AN APPETITE',C4,[33],'food',{}),
('FREE BREAKFAST BUFFET · MAIN BUFFET',C4,[106,107],'food',{}),
('CHOPSTICKS · DA MARIO · TIERRA · TIKI TAKO',C4,[20,103,22,47],'food',{}),
('A GRILL · A PIZZERIA · A CAFÉ',C4,[118,51,132],'food',{}),
('WHEN THE SUN GOES DOWN',C5,[10],'night',{}),
('FIRE DANCERS · EVENING STAGE',C5,[39,24],'night',{}),
('3 BEACH BARS · POOL BAR · NIGHTCLUB',C5,[16,70,35],'night',{}),
('A CASINO ON SITE',C5,[5,25],'night',{}),
("WHERE YOU'LL SLEEP",C6,[2],'room',{}),
('1,091 ROOMS · 28 ROOM TYPES',C6,[23,34,59],'room',{}),
('BALCONY · WI-FI · SAFE · FREE WATER · MINIBAR',C6,[40,42,43],'room',{}),
('TROPICAL VIEW · POOL VIEW · SUITES',C6,[60,62,121],'room',{}),
('AROMATHERAPY · HOT STONE · BODY TREATMENTS',C7,[3,57,56],'spa',{}),
('SPA BY RESERVATION · ADULTS ONLY',C7,[55,58],'spa',{}),
('GYM · YOGA · TENNIS · BASKETBALL',C7,[29,15],'spa',{}),
('FREE PARKING · EV CHARGING',C7,[124,73],'room',{}),
("HERE'S WHERE IT SITS",C8,[78],'aer',{}),
('BAVARO LAGOON 1 MIN · AIRPORT 19 MIN',C8,[6],'aer',{}),
('WHAT DO GUESTS MAKE OF IT?',C9,[97],'pool',{}),
('8.2 / 10 · 1,600+ RATINGS',C9,[46],'pool',{}),
('FRIENDLY STAFF · CLEAN ROOMS · ACTIVITIES',C9,[64,66,110],'room',{}),
('MANY STAY A FULL WEEK',C9,[48,32],'food',{}),
('A FEW TIPS',C10,[89],'beach',{}),
('A LA CARTE: BOOK IN THE APP',C10,[11,12],'food',{}),
('ID + CARD AT CHECK-IN',C10,[117,119],'room',{}),
('CHECK-IN 3 PM · CHECK-OUT 12 PM',C10,[75,76],'room',{}),
('TRY SEVERAL RESTAURANTS',C10,[129,8],'food',{}),
('FIRE SHOWS · A WATER PARK · LOTS OF RESTAURANTS',C11,[86,83],'beach',{}),
('LINK IN THE DESCRIPTION',C11,[80],'beach',{}),
]
assert len(spec)==len(LONG),(len(spec),len(LONG))
P=json.load(open('/home/claude/work/sc/pieces.json'))
from sc_texts import CALLS
dur=[]
for ck,ps in CALLS.items():
    for j,l in enumerate([l for l in LONG if l[0] in ps]):
        st,en,gap=P[ck][j];dur.append(en-st+gap)
L=[]
for i,sp in enumerate(spec):
    ex=dict(sp[4]);ex['per']=max(2.0,min(6.5,dur[i]/len(sp[2])))
    L.append((LONG[i][0],LONG[i][2],sp[0],sp[1],sp[2],sp[3],ex))

TTS=['SUNSCAPE COCO','PUNTA CANA']
S=[
('FIRE SHOW · FREE WATER PARK',[38],'night',dict(big=True,title=TTS,flag=True,per=4)),
('PUNTA CANA · DOMINICAN REPUBLIC',[1],'aer',dict(per=4)),
('FREE WATERSLIDES',[90],'pool',dict(per=4)),
('3 BEACH BARS ON THE SAND',[9],'beach',dict(per=4)),
('12+ RESTAURANTS · NIGHTCLUB',[52,16],'food',dict(per=4)),
('GUESTS RATE IT 8.2 / 10',[46],'pool',dict(per=4)),
('AIRPORT ABOUT 19 MIN AWAY',[31],'aer',dict(per=4)),
('FULL TOUR ON MY CHANNEL',[4],'aer',dict(per=9)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={'p038.jpg':0.5,'p001.jpg':0.5,'p090.jpg':0.5,'p009.jpg':0.5,'p052.jpg':0.5,'p046.jpg':0.5,'p031.jpg':0.5,'p004.jpg':0.5}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1])

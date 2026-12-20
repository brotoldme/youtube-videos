import json
from rv_texts import LONG,SHORT
TT=['RIU VALLARTA','NUEVO NAYARIT']
C1='THE RESORT';C2='POOLS';C3='THE BEACH';C4='FOOD & DRINKS';C5='NIGHTS OUT';C6='THE ROOMS';C7='SPA & ACTIVITIES';C8='THE LOCATION';C9='WHAT GUESTS SAY';C10='GOOD TO KNOW';C11='WHO IT FITS'
spec=[
('EVERY NIGHT BECOMES A SHOW',None,[0],'aer',dict(big=True,title=TT,flag=True)),
('NUEVO NAYARIT · JUST NORTH OF PUERTO VALLARTA',C1,[28],'aer',{}),
('CLEAN BEACH · SWIM-UP BAR · RESTAURANTS',C1,[29,5],'any',{}),
('POOLS · BEACH · FOOD · NIGHTLIFE · ROOMS',C1,[3],'aer',{}),
('STAY TO THE END · WHAT GUESTS SAY',C1,[40],'night',{}),
('START WITH THE WATER',C2,[47],'pool',{}),
('4 OUTDOOR POOLS · SWIM-UP BAR',C2,[30,16],'pool',{}),
('A POOLSIDE BAR IS CLOSE BY',C2,[17],'pool',{}),
('THE SAND BEGINS',C3,[8],'beach',{}),
('PALM-LINED BEACH · SUN LOUNGERS',C3,[68],'beach',{}),
('A CLEAN OCEAN OUT FRONT',C3,[15],'beach',{}),
('BEACH VOLLEYBALL · KAYAKING · WINDSURFING · SURFING',C3,[69,71],'beach',{}),
('ALL THAT FRESH AIR BUILDS AN APPETITE',C4,[50],'food',{}),
('DON RAFAEL · LIVE COOKING STATIONS',C4,[51,11],'food',{}),
('KULINARIUM · NIRVANA · IL GUSTO',C4,[52,55,72],'food',{}),
('ALL-INCLUSIVE · AROUND THE CLOCK',C4,[53,54],'food',{}),
('WHEN THE SUN SETS',C5,[9],'night',{}),
('SHOWS EVERY EVENING',C5,[83,39],'night',{}),
('5 BARS & LOUNGES',C5,[20,65,66],'night',{}),
("WHERE YOU'LL SLEEP",C6,[60],'room',{}),
('678 ROOMS · AC · SAFE · TV · FREE WI-FI',C6,[1,14],'room',{}),
('BALCONY OR PATIO · CLEAN ROOMS',C6,[33,56],'room',{}),
('STANDARD · PARTIAL SEA VIEW · OCEAN VIEW SUITE',C6,[35,62],'room',{}),
('STAY ACTIVE OR UNWIND',C7,[63],'spa',{}),
('RENOVA SPA · FITNESS CLASSES',C7,[67,88],'spa',{}),
('SHOPS & CONVENIENCE STORE ON SITE',C7,[32,6],'room',{}),
('FREE PARKING',C7,[7],'room',{}),
("HERE'S WHERE IT SITS",C8,[46],'aer',{}),
('NEAR BUCERÍAS · NUEVO VALLARTA BEACH',C8,[19],'any',{}),
('AIRPORT ABOUT 26 MIN BY CAR',C8,[34],'any',{}),
('SISTER HOTEL RIU FLAMINGOS NEXT DOOR',C8,[31],'any',{}),
('WHAT DO GUESTS MAKE OF IT?',C9,[61],'room',{}),
('8.6 / 10 · MORE THAN 4,000 GUEST RATINGS',C9,[81],'room',{}),
('CLEAN ROOMS · FRIENDLY STAFF · FOOD · SHOWS',C9,[84,90],'night',{}),
('A FEW TIPS',C10,[49],'room',{}),
('NO ELEVATORS · ASK FOR A GROUND FLOOR',C10,[42],'room',{}),
('CREDIT CARD NEEDED AT CHECK-IN',C10,[43],'room',{}),
('NO DOLLAR-TO-PESO EXCHANGE · PLAN AHEAD',C10,[44],'room',{}),
('CHECK-IN 3 PM · CHECK-OUT 12 PM',C10,[45],'room',{}),
('A BEACH RESORT WITH NIGHTLY SHOWS',C11,[86],'night',{}),
('LINK IN THE DESCRIPTION',C11,[85],'room',{}),
]
assert len(spec)==len(LONG),(len(spec),len(LONG))
P=json.load(open('/home/claude/work/rv/pieces.json'))
from rv_texts import CALLS
dur=[]
for ck,ps in CALLS.items():
    for j,l in enumerate([l for l in LONG if l[0] in ps]):
        st,en,gap=P[ck][j];dur.append(en-st+gap)
L=[]
for i,sp in enumerate(spec):
    ex=dict(sp[4]);ex['per']=max(2.0,min(6.5,dur[i]/len(sp[2])))
    L.append((LONG[i][0],LONG[i][2],sp[0],sp[1],sp[2],sp[3],ex))
TTS=['RIU VALLARTA','NUEVO NAYARIT']
S=[
('GUESTS RATE IT 8.6 / 10',[0],'aer',dict(big=True,title=TTS,flag=True,per=4)),
('NUEVO NAYARIT · MEXICO',[28],'aer',dict(per=4)),
('A PALM-LINED BEACH',[29],'beach',dict(per=4)),
('HUNGRY?',[50],'food',dict(per=4)),
('GOURMET · SUSHI & WOK · ITALIAN',[53],'food',dict(per=4)),
('LIVE SHOWS AT NIGHT',[39],'night',dict(per=4)),
('AC AND A SAFE IN EVERY ROOM',[60],'room',dict(per=4)),
('AIRPORT ABOUT 26 MIN AWAY',[15],'aer',dict(per=4)),
('FULL TOUR ON MY CHANNEL',[46],'aer',dict(per=9)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={'p000.jpg':0.5,'p028.jpg':0.4,'p029.jpg':0.5,'p050.jpg':0.5,'p053.jpg':0.5,'p039.jpg':0.5,'p060.jpg':0.5,'p015.jpg':0.4,'p046.jpg':0.5,'p003.jpg':0.5}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1])

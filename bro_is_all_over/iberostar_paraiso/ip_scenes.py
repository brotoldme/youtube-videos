import json
from ip_texts import LONG,SHORT
TT=['IBEROSTAR SELECTION','PARAÍSO LINDO']
C1='THE RESORT';C2='WATER PARK & POOLS';C3='THE BEACH';C4='FOOD & DRINKS';C5='NIGHTS OUT';C6='THE ROOMS';C7='SPA & GOLF';C8='THE LOCATION';C9='WHAT GUESTS SAY';C10='GOOD TO KNOW';C11='WHO IT FITS'
spec=[
('A FREE WATER PARK',None,[68],'pool',dict(big=True,title=TT,flag=True)),
('RIVIERA MAYA · PLAYA DEL CARMEN AREA',C1,[3],'aer',{}),
('PART OF A LARGER COMPLEX',C1,[30],'aer',{}),
('WATER PARK · BEACH · FOOD · NIGHTLIFE · ROOMS',C1,[0],'aer',{}),
('STAY TO THE END · WHAT GUESTS SAY',C1,[17],'aer',{}),
('THE WATER PARK COMES FIRST',C2,[69],'pool',{}),
('7 SLIDES · ENTRY INCLUDED',C2,[70,72],'pool',{}),
('LAZY RIVER · WAVE POOL',C2,[79,76],'pool',{}),
('A SWIM-UP BAR',C2,[86,85],'pool',{}),
('A WIDE WHITE BEACH · BLUE FLAG',C3,[80,8],'beach',{}),
('PALAPAS · 2 BEACH BARS',C3,[16,35],'beach',{}),
('WINDSURFING · KAYAKING · BEACH YOGA',C3,[64,67],'beach',{}),
('ALL THAT SPLASHING BUILDS AN APPETITE',C4,[52],'food',{}),
('BREAKFAST BUFFET · INTERNATIONAL BUFFET',C4,[53,10],'food',{}),
('STEAKHOUSE · GREEK · ITALIAN · MEXICAN · FRENCH',C4,[20,51,50],'food',{}),
('RESTAURANTS NEXT DOOR · TEPPANYAKI',C4,[54,90],'food',{}),
('WHEN THE SUN GOES DOWN',C5,[83],'night',{}),
('A THEATER SHOW EVERY NIGHT',C5,[28,27],'night',{}),
('10 BARS & LOUNGES · GIANT AQUARIUM',C5,[21,34,58],'night',{}),
('A NIGHTCLUB TO DANCE',C5,[98,11],'night',{}),
("WHERE YOU'LL SLEEP",C6,[1],'room',{}),
('14 ROOM TYPES · BALCONY · AC · MINIBAR · WI-FI',C6,[39,40,57],'room',{}),
('GUESTS SAY SPOTLESS',C6,[36,2],'room',{}),
('TROPICAL VIEW · NEAR POOL · JUNIOR SUITE',C6,[41,59,42],'room',{}),
('A SPA FOR UNWINDING',C7,[89],'spa',{}),
('SPA IS A PAID EXTRA · GYM CLASSES',C7,[14,56],'spa',{}),
('GOLF 5 MIN ON FOOT · PAID',C7,[24,37,66],'spa',{}),
('FREE PARKING',C7,[82],'room',{}),
("HERE'S WHERE IT SITS",C8,[43],'aer',{}),
('MAROMA BEACH 9 MIN · AIRPORT 34 MIN',C8,[46,45],'aer',{}),
('WHAT DO GUESTS MAKE OF IT?',C9,[81],'pool',{}),
('8.8 / 10 · MORE THAN 1,000 RATINGS',C9,[75],'pool',{}),
('CLEAN ROOMS · FRIENDLY STAFF · FOOD · AQUA AEROBICS',C9,[60,100],'room',{}),
('POOL BAR STAFF GET SPECIAL PRAISE',C9,[87],'pool',{}),
('A FEW TIPS',C10,[44],'pool',{}),
('CREDIT CARD OR ID AT CHECK-IN',C10,[47],'room',{}),
('MOST RESTAURANTS TAKE WALK-INS · JAPANESE NEEDS A BOOKING',C10,[5],'food',{}),
('CHECK-IN 3 PM · CHECK-OUT 12 PM',C10,[77],'pool',{}),
('A WATER PARK, A BEACH, A LONG LIST OF RESTAURANTS',C11,[29,78],'pool',{}),
('LINK IN THE DESCRIPTION',C11,[84],'pool',{}),
]
assert len(spec)==len(LONG),(len(spec),len(LONG))
P=json.load(open('/home/claude/work/ip/pieces.json'))
from ip_texts import CALLS
dur=[]
for ck,ps in CALLS.items():
    for j,l in enumerate([l for l in LONG if l[0] in ps]):
        st,en,gap=P[ck][j];dur.append(en-st+gap)
L=[]
for i,sp in enumerate(spec):
    ex=dict(sp[4]);ex['per']=max(2.0,min(6.5,dur[i]/len(sp[2])))
    L.append((LONG[i][0],LONG[i][2],sp[0],sp[1],sp[2],sp[3],ex))

TTS=['IBEROSTAR SELECTION','PARAÍSO LINDO']
S=[
('A FREE WATER PARK',[68],'pool',dict(big=True,title=TTS,flag=True,per=4)),
('RIVIERA MAYA · MEXICO',[3],'aer',dict(per=4)),
('7 SLIDES · LAZY RIVER · WAVE POOL',[70],'pool',dict(per=4)),
('BLUE FLAG BEACH · 2 BEACH BARS',[80],'beach',dict(per=4)),
('LIVE SHOW AT NIGHT · 10 BARS',[28,21],'night',dict(per=4)),
('GUESTS RATE IT 8.8 / 10',[75],'pool',dict(per=4)),
('AIRPORT 34 MIN AWAY',[43],'aer',dict(per=4)),
('FULL TOUR ON MY CHANNEL',[0],'aer',dict(per=9)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={'p068.jpg':0.5,'p003.jpg':0.5,'p070.jpg':0.5,'p080.jpg':0.5,'p028.jpg':0.5,'p021.jpg':0.5,'p075.jpg':0.5,'p043.jpg':0.5,'p000.jpg':0.5}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1])

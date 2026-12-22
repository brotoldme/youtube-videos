import json
from fl_texts import LONG,SHORT
TT=['FLAMINGO','CANCUN']
C1='THE RESORT';C2='POOLS & WATER';C3='THE BEACH';C4='FOOD & DRINKS';C5='EVENINGS';C6='THE ROOMS';C7='SPA & SERVICES';C8='THE LOCATION';C9='WHAT GUESTS SAY';C10='GOOD TO KNOW';C11='WHO IT FITS'
POOLS={'aer':[1,28,27,65,42,49,70,59,56,57,54],'pool':[65,49,70,42,28,1,58],'beach':[63,60,61,62,64,3,51,30,73,2,59],'food':[31,50,53,52,66,67,68,40,32,38,2],'night':[32,38,31,33,29,36,43],'spa':[4,58,43,36,29],'room':[47,75,48,25,77,82,81,37,54,45,26,79,34,41,46,55,78,80],'loc':[27,30,73,56,57]}
spec0=[
('BEACHFRONT · CABANAS · SWIM-UP BAR · ROOFTOP TERRACE',None,[1,62],'aer',dict(big=True,title=TT,flag=True)),
('FLAMINGO CANCUN · ALL-INCLUSIVE',C1,[27],'aer',{}),
('POOLS · BEACH · FOOD · ROOMS · AREA',C1,[28],'aer',{}),
('STAY TO THE END · WHAT GUESTS SAY',C1,[59],'aer',{}),
("LET'S START AT THE POOL",C2,[65],'pool',{}),
('2 OUTDOOR POOLS · SUN LOUNGERS · LIFEGUARD',C2,[49,70],'pool',{}),
('SWIM-UP BAR · POOLSIDE BAR',C2,[42,40],'pool',{}),
('THEN WALK DOWN TO THE BEACH',C3,[63],'beach',{}),
('WHITE SAND · BEACH TOWELS',C3,[60,51],'beach',{}),
('GUESTS GIVE THE BEACH TOP MARKS',C3,[61,3],'beach',{}),
('TIME TO EAT',C4,[31],'food',{}),
('4 RESTAURANTS AND BARS',C4,[67,68],'food',{}),
("ALBATROS · LA FUENTE · DON ROBERTO'S",C4,[50,52],'food',{}),
('SNACK BAR LAS PALMAS · COFFEE SHOP',C4,[66,2],'food',{}),
('AFTER DARK, THE PACE IS EASY',C5,[32],'night',{}),
('POOLSIDE BAR · ROOFTOP TERRACE',C5,[38,57],'night',{}),
('A GARDEN AND A LIBRARY',C5,[33,29],'night',{}),
("WHERE YOU'LL SLEEP",C6,[47],'room',{}),
('255 ROOMS · A/C · SAFE · FREE WI-FI',C6,[75,25],'room',{}),
('FREE STOCKED MINIBAR',C6,[46,55],'room',{}),
('DEEP SOAKING TUB · DAILY HOUSEKEEPING',C6,[26,79],'room',{}),
('THE SPA · MASSAGE',C7,[4],'spa',{}),
('FREE SELF PARKING · BEACH TOWELS',C7,[82,77],'room',{}),
('FRONT DESK OPEN 24 HOURS',C7,[43,36],'spa',{}),
("HERE'S WHERE IT SITS",C8,[56],'loc',{}),
('CANCUN HOTEL ZONE · ON THE BEACH',C8,[30,73],'loc',{}),
('LA ISLA SHOPPING MALL 11 MIN WALK · AIRPORT ABOUT 28 MIN',C8,[54],'loc',{}),
('WHAT DO GUESTS SAY?',C9,[37],'room',{}),
('7.2 / 10 · MORE THAN 1,000 RATINGS',C9,[81],'room',{}),
('BEACH · FRIENDLY STAFF · CLEAN ROOMS',C9,[78],'room',{}),
('A FEW TIPS',C10,[41],'room',{}),
('A QUIET STAY · LITTLE ENTERTAINMENT',C10,[],'pool',{}),
('ROOMS A LITTLE OUTDATED · LET THE BEACH DO THE WORK',C10,[80],'room',{}),
('NO CASH · BRING A CARD + ID',C10,[],'beach',{}),
('CHECK-IN 3 PM · CHECK-OUT BEFORE 11 AM',C10,[],'aer',{}),
('EASYGOING BEACH STAY IN THE HOTEL ZONE',C11,[],'beach',{}),
('LINK IN THE DESCRIPTION',C11,[],'aer',{}),
]
EXC={39,69,76,35,44,71,72,74}
used=set();spec=[]
for cap,chip,ph,th,ex in spec0:
    out=[]
    for p in ph:
        if p not in used: out.append(p);used.add(p)
    if not out:
        for p in POOLS[th]:
            if p not in used and p not in EXC: out.append(p);used.add(p);break
    if not out:
        for p in [q for v in POOLS.values() for q in v]+[x for x in list(range(1,5))+list(range(25,83)) if x not in EXC]:
            if p not in used: out.append(p);used.add(p);break
    spec.append((cap,chip,out,th,ex))
assert len(spec)==len(LONG),(len(spec),len(LONG))
import os
if os.path.exists('/home/claude/work/fl/pieces.json'):
    P=json.load(open('/home/claude/work/fl/pieces.json'))
    from fl_texts import CALLS
    dur=[]
    for ck,ps in CALLS.items():
        for j,l in enumerate([l for l in LONG if l[0] in ps]):
            st,en,gap=P[ck][j];dur.append(en-st+gap)
    L=[]
    for i,sp in enumerate(spec):
        ex=dict(sp[4]);ex['per']=max(2.0,min(6.5,dur[i]/len(sp[2])))
        L.append((LONG[i][0],LONG[i][2],sp[0],sp[1],sp[2],sp[3],ex))
TTS=['FLAMINGO','CANCUN']
S=[
('BEACHFRONT · CABANAS · SWIM-UP BAR',[1],'aer',dict(big=True,title=TTS,flag=True,per=4)),
('FLAMINGO CANCUN · ALL-INCLUSIVE',[27],'aer',dict(per=4)),
('2 OUTDOOR POOLS · POOLSIDE BAR',[49,42],'pool',dict(per=2.5)),
('GUESTS PRAISE THE BEACH, STAFF AND ROOMS',[60],'beach',dict(per=4)),
('LA ISLA MALL 11 MIN WALK',[30],'loc',dict(per=4)),
('FULL TOUR ON MY CHANNEL',[62],'beach',dict(per=7)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1])

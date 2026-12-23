import json
from rsf_texts import LONG,SHORT
TT=['RIU SANTA FE','CABO SAN LUCAS']
C1='THE POOLS';C2='FOOD & DRINKS';C3='THE ROOMS';C4='SPA & FITNESS';C5='WHAT GUESTS SAY';C6='THE AREA';C7='GOOD TO KNOW';C8='WHO IT FITS'
POOLS={'aer':[6,1,24,39,9,52],'pool':[39,4,53,54,1,12],'food':[27,26,28,40,41,13,42,59,58,14,31,16,19],'room':[49,15,17,21,18,22,30,50,51,20,48,44,2,3,36,47],'bath':[3,36,47],'gym':[5,45,46,23],'beach':[9,24,1,6,45],'night':[37,10,33,34,35]}
spec0=[
('TEN POOLS · A WATER PARK · A NIGHTCLUB',None,[6],'aer',dict(big=True,title=TT,flag=True)),
('RIU SANTA FE · CABO SAN LUCAS',C1,[1],'aer',{}),
('POOLS · FOOD · ROOMS · AREA',C1,[24],'aer',{}),
('STAY TO THE END · WHAT GUESTS SAY',C1,[25],'night',{}),
("LET'S START WITH THE POOLS",C1,[39],'pool',{}),
('1,190 ROOMS · 10 OUTDOOR POOLS',C1,[4,53],'pool',{}),
('FREE WATER PARK ACCESS · WATERSLIDE',C1,[54],'pool',{}),
('5 SWIM-UP BARS · 5 POOLSIDE BARS',C1,[12,8],'pool',{}),
('THE NIGHTCLUB KEEPS THE PARTY GOING',C1,[37,10],'night',{}),
('TIME TO EAT',C2,[27],'food',{}),
('6 RESTAURANTS · 10 BARS AND LOUNGES',C2,[26,28],'food',{}),
('CARUSSO · EL MÉDANO · LA BAJA CALIFORNIA · LA MISIÓN · ZASHILA',C2,[41,13,40],'food',{}),
('FREE BREAKFAST BUFFET · ALL INCLUSIVE',C2,[42,59],'food',{}),
("TIKI TACO · PEPE'S FOOD · WET & PIZZA",C2,[58,14,31],'food',{}),
('BAR FELIPE · A COLD DRINK',C2,[16,19],'food',{}),
("WHERE YOU'LL SLEEP",C3,[49],'room',{}),
('STANDARD DOUBLE · 280 SQ FT · SLEEPS 4',C3,[15,17],'room',{}),
('RIU PARTY ROOMS · 312 SQ FT',C3,[21,18],'room',{}),
('SUITE OCEAN VIEW · 753 SQ FT',C3,[22,30],'room',{}),
('A/C · CEILING FANS · TV · MINIBAR · SAFE',C3,[50,51,20],'room',{}),
('FREE WIFI IN THE ROOM',C3,[48],'room',{}),
('SOME ROOMS HAVE A BALCONY',C3,[2],'room',{}),
('RENOVA SPA · SCRUBS · WRAPS · FACIALS',C4,[46,23],'gym',{}),
('GYM · FITNESS CLASSES · VOLLEYBALL · SCUBA',C4,[5,45],'gym',{}),
('WHAT DO GUESTS SAY?',C5,[35],'night',{}),
('8.6 / 10 · FROM 9,113 REVIEWS',C5,[3],'room',{}),
('FAMILY-FRIENDLY · BREAKFAST · THE BEACH',C5,[9],'beach',{}),
('HERE IS THE AREA',C6,[52],'aer',{}),
('MEDANO BEACH · 5 TO 9 MIN WALK',C6,[],'beach',{}),
('PLAZA SAN LUCAS · AIRPORT 36 TO 38 MIN',C6,[],'beach',{}),
('FREE PARKING',C6,[7],'room',{}),
('CHECK-IN 3 PM TO 11:30 PM · CHECK-OUT NOON · AGE 18+',C7,[55],'room',{}),
('TEN POOLS · A WATER PARK · NIGHTLIFE · LINK BELOW',C8,[],'aer',{}),
]
EXC={32,38,29,43,56,57}
used=set();spec=[]
for cap,chip,ph,th,ex in spec0:
    out=[]
    for p in ph:
        if p not in used: out.append(p);used.add(p)
    if not out:
        for p in POOLS[th]:
            if p not in used and p not in EXC: out.append(p);used.add(p);break
    if not out:
        for p in [q for v in POOLS.values() for q in v]+[x for x in list(range(1,60)) if x not in EXC]:
            if p not in used: out.append(p);used.add(p);break
    spec.append((cap,chip,out,th,ex))
assert len(spec)==len(LONG),(len(spec),len(LONG))
import os
if os.path.exists('/home/claude/work/rsf/pieces.json'):
    P=json.load(open('/home/claude/work/rsf/pieces.json'))
    from rsf_texts import CALLS
    dur=[]
    for ck,ps in CALLS.items():
        for j,l in enumerate([l for l in LONG if l[0] in ps]):
            st,en,gap=P[ck][j];dur.append(en-st+gap)
    L=[]
    for i,sp in enumerate(spec):
        ex=dict(sp[4]);ex['per']=max(2.0,min(6.5,dur[i]/len(sp[2])))
        L.append((LONG[i][0],LONG[i][2],sp[0],sp[1],sp[2],sp[3],ex))
TTS=['RIU SANTA FE','CABO SAN LUCAS']
S=[
('TEN POOLS · A FREE WATER PARK',[6],'aer',dict(big=True,title=TTS,flag=True,per=3.5)),
('RIU SANTA FE · CABO SAN LUCAS',[54],'pool',dict(per=2.5)),
('6 RESTAURANTS · 10 BARS · 5 SWIM-UP BARS',[26,53],'food',dict(per=3.5)),
('GUESTS GIVE IT 8.6 / 10',[1],'aer',dict(per=3)),
('FULL TOUR ON MY CHANNEL',[9],'beach',dict(per=3.5)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1])

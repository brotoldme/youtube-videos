import json
from cbv_texts import LONG,SHORT
TT=['CATALONIA', 'BÁVARO']
spec0=[
('A 3-MINUTE WALK TO GOLF · PRIVATE BEACH',None,[52],'aer',dict(big=True,title=TT,flag=True)),
('CATALONIA BÁVARO · PUNTA CANA',None,[0],'aer',{}),
('GOLF · POOL · BEACH · FOOD · SPA · ROOMS · AREA',None,[74, 87],'aer',{}),
('STAY TO THE END · WHAT GUESTS SAY',None,[33],'beach',{}),
('TEE TIME COMES FIRST',None,[18],'aer',{}),
('CATALONIA CARIBE GOLF CLUB · 3 MIN WALK',None,[65, 55, 77],'aer',{}),
('POOL TIME FOLLOWS',None,[19],'pool',{}),
('BIG OUTDOOR POOL · SUN LOUNGERS · BEACH BAR',None,[5, 60, 6],'pool',{}),
('PRIVATE BEACH · WHITE SAND · PALM TREES',None,[20, 31, 21],'beach',{}),
('DINNER IS A WORLD TOUR',None,[16],'food',{}),
('5 RESTAURANTS',None,[7, 12],'food',{}),
('GRAN CARIBE · INTERNATIONAL BUFFET',None,[11, 15],'food',{}),
('TAO CAT · STEAKVILLE · AYAMI · MAMMA MIA',None,[22, 23, 24],'food',{}),
('MEALS · SNACKS · DRINKS INCLUDED · BREAKFAST 7–10:30',None,[72],'food',{}),
('GAME ROOM · ARCADE · SHOWS · DISCO',None,[47, 9, 44, 14],'night',{}),
('TIME TO REST?',None,[26],'room',{}),
('SPACIOUS SUITES',None,[25],'room',{}),
('PREMIUM JUNIOR SUITE · ABOUT 495 SQ FT · BALCONY · WIFI',None,[56, 37],'room',{}),
('PRIVILEGED DELUXE JUNIOR SUITE · ABOUT 517 SQ FT',None,[57, 58, 38],'room',{}),
('PRIVILEGED ROMANCE · FREE SPA SERVICE FOR 2',None,[40],'room',{}),
('NEED TO RECHARGE?',None,[48],'spa',{}),
('ALEGRIA SPA',None,[46],'spa',{}),
('BEACHSIDE MASSAGES · AROMATHERAPY · BODY WRAPS · FACIALS · SAUNA',None,[81, 4],'spa',{}),
('RESERVATIONS REQUIRED · SPA 18+',None,[63],'spa',{}),
('GYM · YOGA · FITNESS CLASSES',None,[51, 69],'spa',{}),
('AROUND THE RESORT',None,[68],'aer',{}),
('BAVARO LAGOON 16 MIN WALK · AIRPORT 21 MIN',None,[67, 75, 32],'aer',{}),
('PARKING INCLUDED',None,[3],'room',{}),
("HERE'S THE VERDICT FROM GUESTS",None,[34],'room',{}),
('7.8 / 10 · FROM 1,867 REVIEWS',None,[39],'room',{}),
('CLEANLINESS 8.2 · COUPLES RATE IT HIGHLY',None,[13],'room',{}),
('FRIENDLY STAFF · FOOD · POOL',None,[71],'room',{}),
('GOOD TO KNOW BEFORE BOOKING',None,[],'any',{}),
('CHECK-IN 3 PM · CHECK-OUT NOON',None,[],'any',{}),
('NO ELEVATORS · NO PETS',None,[],'any',{}),
('PLAN YOUR SWIM TIME · POOL CLOSES EARLY',None,[],'pool',{}),
('GOLF · PRIVATE BEACH · SPA · LINK BELOW',None,[],'aer',{}),
]
EXC=set()
THEMES={'aer': [52, 0, 5, 87, 64, 53], 'pool': [19, 60, 5, 6, 32, 71, 0], 'food': [7, 12, 16, 11, 15, 22, 23, 24, 72], 'night': [47, 9, 44, 14, 72], 'room': [25, 26, 27, 28, 29, 30, 56, 57, 58, 59, 13, 17, 37, 38, 39, 40, 41, 50, 73, 76, 83, 84, 85, 86], 'spa': [46, 48, 81, 63, 82, 51, 69, 4], 'beach': [8, 20, 31, 21, 33, 74, 53, 66], 'any': [0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 37, 38, 39, 40, 41, 42, 43, 44, 46, 47, 48, 50, 51, 52, 53, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87]}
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
if os.path.exists('/home/claude/work/cbv/pieces.json'):
    P=json.load(open('/home/claude/work/cbv/pieces.json'))
    from cbv_texts import CALLS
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
('GOLF 3 MIN WALK · PRIVATE BEACH',[52],'aer',dict(big=True,title=TTS,flag=True,per=4.5)),
('CATALONIA BÁVARO',[18],'aer',dict(per=3)),
('PLAY · RELAX · DINE',[55, 46, 12],'food',dict(per=2.2)),
('GUESTS GIVE IT 7.8 / 10',[19],'pool',dict(per=3)),
('FULL TOUR ON MY CHANNEL',[0],'aer',dict(per=3)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1])

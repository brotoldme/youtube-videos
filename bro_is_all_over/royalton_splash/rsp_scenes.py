import json
from rsp_texts import LONG,SHORT
TT=['ROYALTON', 'SPLASH']
spec0=[
('FREE WATER PARK',None,[6],'slides',dict(big=True,title=TT,flag=True)),
('4 STARS · BÁVARO · PUNTA CANA · DOMINICAN REPUBLIC',None,[32],'aer',{}),
('WATER PARK · ROOMS · BEACH · FOOD · SPA · AREA',None,[1, 92],'pool',{}),
('STAY TO THE END · WHAT GUESTS SAY',None,[102],'aer',{}),
('START WITH THE WATER',None,[29],'slides',{}),
('FREE WATER PARK ACCESS · SEVERAL SLIDES',None,[81, 84, 85],'slides',{}),
("OUTDOOR POOL · CHILDREN'S POOL · WATERSLIDE · 3 POOLSIDE BARS",None,[93, 97, 94],'pool',{}),
('GUESTS PRAISE THE POOLS · WATER PARK · SLIDES',None,[44, 46, 90],'slides',{}),
('NEXT · YOUR ROOM',None,[2],'room',{}),
('525 ROOMS',None,[12, 4],'aer',{}),
('AIR CONDITIONING · FREE WIFI · SAFE · FLAT-SCREEN TV · COFFEE MAKER',None,[64, 67, 69],'room',{}),
('JACUZZI SUITES · DIAMOND CLUB ROOMS',None,[57, 53, 3],'room',{}),
('BEYOND THE SLIDES · THE SEA',None,[80],'beach',{}),
('ARENA GORDA BEACH · 8-MIN WALK',None,[19, 11],'beach',{}),
('VOLLEYBALL · KAYAKING · SAILING · WATER SKIING',None,[38, 79],'beach',{}),
('YOGA AND FITNESS CLASSES · TENNIS COURT',None,[36, 121, 78],'any',{}),
('TIME TO EAT',None,[10],'food',{}),
('6 RESTAURANTS · SELECTIONS BUFFET · BELLA CUCINA · GRAZIE TRATTORIA · MEXICANA CANTINA · UNDER THE SEA',None,[99, 104, 101, 98],'food',{}),
('FREE BREAKFAST BUFFET',None,[114, 47],'food',{}),
('7 BARS AND LOUNGES · 3 POOLSIDE BARS',None,[106, 112, 95],'food',{}),
('MEALS AND DRINKS · PART OF THE ROOM RATE',None,[49, 107],'food',{}),
('NEED TO UNWIND?',None,[50],'spa',{}),
('FULL-SERVICE SPA · SPORTS MASSAGE',None,[51],'spa',{}),
('CASINO ON SITE',None,[14],'any',{}),
('ZOOM OUT · THE LOCATION WORKS',None,[20],'aer',{}),
('PUNTA CANA AIRPORT · 24 MIN BY CAR',None,[91],'aer',{}),
('HARD ROCK GOLF CLUB · 8-MIN WALK · CANA BAY · PUNTA BLANCA · 7 MIN DRIVE',None,[17, 8],'any',{}),
('BÁVARO BEACH · 29 MIN BY CAR',None,[16],'beach',{}),
('WHAT GUESTS SAY',None,[18],'any',{}),
('7.4 / 10 · CLOSE TO 2,000 VERIFIED REVIEWS',None,[30],'food',{}),
('CLEANLINESS 8.2 · SERVICE 7.8 · AMENITIES 7.8 · CONDITIONS 7.8',None,[83],'pool',{}),
('POOLS · WATER PARK · BEACH · SPA',None,[86, 87, 89],'slides',{}),
('A FEW TIPS',None,[13],'room',{}),
('CHECK-IN 3 PM–MIDNIGHT · CHECK-OUT NOON',None,[15],'any',{}),
('FOOD IS THE TOP COMPLAINT · MIX BUFFET AND SPECIALTY RESTAURANTS',None,[108, 100],'food',{}),
('SPA: NO GUESTS UNDER 18',None,[56],'spa',{}),
('FREE PARKING · FREE WIFI',None,[24],'room',{}),
('WATER PARK FIRST · LINK BELOW',None,[88],'slides',{}),
]
EXC=set()
KIDS={77,82,105,109,120,28}
ALL=[n for n in range(1,122) if n not in KIDS and n not in (9,22,31,103,110)]
THEMES={'aer':[32,6,46,102,91],'pool':[1,92,93,94,95,97,79,50,51],'slides':[81,84,85,90,44,45,83,86,87,96,89],'room':[2,13,21,24,33,40,43,64,65,66,67,68,69,71,72,73,111,116,41,42],'food':[10,18,30,47,49,98,99,100,101,104,106,107,108,114,8,17],'spa':[50,51,94],'beach':[19,11,80,38,16],'any':ALL}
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
if os.path.exists('/home/claude/work/rsp/pieces.json'):
    P=json.load(open('/home/claude/work/rsp/pieces.json'))
    from rsp_texts import CALLS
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
('A FREE WATER PARK',[85],'slides',dict(big=True,title=TTS,flag=True,per=3.2)),
('ROYALTON SPLASH · BÁVARO · PUNTA CANA',[32],'aer',dict(per=6.0)),
('SLIDES · POOLS · BEACH · SPA',[81, 1, 19, 51],'pool',dict(per=1.4)),
('GUESTS GIVE IT 7.4 / 10',[88],'slides',dict(per=2.9)),
('FULL TOUR ON MY CHANNEL',[46],'aer',dict(per=3.0)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1])

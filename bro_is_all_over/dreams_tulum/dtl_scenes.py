import json
from dtl_texts import LONG,SHORT
TT=['DREAMS', 'TULUM']
spec0=[
('SWIM-OUT ROOMS · STEP INTO THE POOL',None,[33],'aer',dict(big=True,title=TT,flag=True)),
('DREAMS TULUM · TANKAH · RIVIERA MAYA',None,[67],'aer',{}),
('ROOMS · BEACH · POOLS · FOOD · SPA · AREA',None,[68, 3],'aer',{}),
('STAY TO THE END · WHAT GUESTS SAY',None,[25],'beach',{}),
('START WITH THOSE SWIM-OUT ROOMS',None,[41],'room',{}),
('PREFERRED CLUB SWIM-OUT ROOMS · OPEN ONTO THE WATER',None,[42, 35],'room',{}),
('ABOUT 450–550 SQ FT · BALCONY · SOAKING TUB · RAINFALL SHOWER',None,[11, 9, 17],'room',{}),
('OCEANFRONT HONEYMOON SUITE · ABOUT 627 SQ FT',None,[54, 48],'room',{}),
('432 ROOMS',None,[13, 29],'aer',{}),
('STEP OUTSIDE · THE BEACH IS YOURS',None,[106],'beach',{}),
('PRIVATE BEACH · FREE CABANAS · SUN LOUNGERS',None,[77, 109],'beach',{}),
('2 OUTDOOR POOLS · POOLSIDE BAR',None,[76, 118],'pool',{}),
('BEACH YOGA · TENNIS COURT',None,[104, 146],'beach',{}),
('HUNGRY?',None,[57],'food',{}),
('START WITH BREAKFAST',None,[92],'food',{}),
('FREE BREAKFAST BUFFET EVERY MORNING',None,[91],'food',{}),
('BORDEAUX · PORTOFINO · GOHAN · HIMITSU',None,[135, 121, 132, 139],'food',{}),
('MEALS · SNACKS · DRINKS · MINIBAR · 24-HOUR ROOM SERVICE',None,[93, 94, 78],'food',{}),
('GRATUITIES INCLUDED',None,[137],'food',{}),
('TREAT YOURSELF NEXT',None,[6],'spa',{}),
('SPA · 12 TREATMENT ROOMS · COUPLES ROOMS',None,[1],'spa',{}),
('MASSAGES ON THE BEACH · HOT STONE · DEEP TISSUE · SWEDISH',None,[7, 69],'spa',{}),
('BODY SCRUBS · WRAPS · FACIALS · SAUNA · HOT TUB',None,[131, 56, 62],'spa',{}),
('GYM ON SITE',None,[63],'spa',{}),
('WHEN THE SUN SETS',None,[141],'night',{}),
('NIGHTCLUB · LIVE PERFORMANCES',None,[81, 100],'night',{}),
('NATURE IS RIGHT NEXT DOOR',None,[123, 110],'aer',{}),
('TULUM NATIONAL PARK · JAGUAR PARK · 1 MIN WALK',None,[124, 65],'aer',{}),
('XEL-HÁ · TULUM BEACH 19 MIN · XCARET 40 MIN',None,[86, 89],'aer',{}),
('AIRPORT ABOUT AN HOUR · TAXIS EASY TO ARRANGE',None,[4],'aer',{}),
('WHAT GUESTS THINK',None,[40],'room',{}),
('7.8 / 10 · MORE THAN 1,000 REVIEWS',None,[44],'room',{}),
('CLEANLINESS 8.6 · SERVICE 8.6 · COUPLES GIVE TOP MARKS',None,[136],'pool',{}),
('FRIENDLY STAFF · CLEAN GROUNDS · PEACEFUL · FRESH FOOD',None,[29, 128],'pool',{}),
('BEFORE YOU BOOK',None,[75],'any',{}),
('CHECK-IN 3 PM · CHECK-OUT NOON',None,[125],'any',{}),
('LIMITED MEXICAN DISHES · ASK ON ARRIVAL',None,[58],'food',{}),
('SEAWEED IN SOME MONTHS · CHECK THE SEASON',None,[107],'beach',{}),
('NO PETS',None,[66],'any',{}),
('SWIM FROM YOUR TERRACE · LINK BELOW',None,[87],'aer',{}),
]
EXC=set()
KIDS={83,105,113,114,115,120}
ALL=[n for n in range(1,147) if n not in KIDS]
THEMES={'aer':[3,4,67,68,86,89,101,118,123,110,87,128,129],'pool':[36,76,118,101,109,42,41,35,34],'food':[57,58,70,78,91,92,93,94,99,100,121,126,132,135,139,133,134,138,140,142,144],'night':[81,141,100,99],'room':[8,9,10,11,12,15,16,18,19,22,23,24,26,28,31,32,37,39,43,45,46,50,52,53,55,84,85,130],'spa':[1,6,7,56,62,69,131,63],'beach':[25,77,106,109,107,66,65,75,112],'any':ALL}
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
if os.path.exists('/home/claude/work/dtl/pieces.json'):
    P=json.load(open('/home/claude/work/dtl/pieces.json'))
    from dtl_texts import CALLS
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
('MASSAGES ON THE BEACH',[7],'aer',dict(big=True,title=TTS,flag=True,per=4.5)),
('DREAMS TULUM · RIVIERA MAYA',[4],'aer',dict(per=3.6)),
('SWIM-OUT ROOMS · BEACH · SPA · NIGHTCLUB',[33, 25, 1, 81],'pool',dict(per=1.9)),
('GUESTS GIVE IT 7.8 / 10',[68],'aer',dict(per=3.6)),
('FULL TOUR ON MY CHANNEL',[67],'aer',dict(per=3.6)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1])

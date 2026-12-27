import json
from ocp_texts import LONG,SHORT
TT=['OCCIDENTAL', 'PUNTA CANA']
spec0=[
('PRIVATE HOT TUB · OCEAN VIEW',None,[32],'aer',dict(big=True,title=TT,flag=True)),
('OCCIDENTAL PUNTA CANA · BÁVARO',None,[5],'aer',{}),
('ROOMS · POOLS · BEACH · FOOD · NIGHTLIFE · SPA · AREA',None,[43, 17],'aer',{}),
('STAY TO THE END · WHAT GUESTS SAY',None,[11],'beach',{}),
('BEGIN WITH THE VIEW',None,[39],'room',{}),
('OCEANFRONT ROOMS · PRIVATE OUTDOOR HOT TUB · ABOUT 495 SQ FT',None,[52, 31],'room',{}),
('SUPERIOR ROOMS · ABOUT 506 SQ FT · KING BED · BALCONY',None,[40, 54],'room',{}),
('FAMILY JUNIOR SUITES · ABOUT 818 SQ FT · SLEEP 5',None,[13, 72],'room',{}),
('OUT FRONT, THE SAND AWAITS',None,[30],'beach',{}),
('ON THE BEACH · WHITE SAND · CORTECITO BEACH 5 MIN WALK',None,[8, 17],'beach',{}),
('3 OUTDOOR POOLS · SWIM-UP BAR',None,[44, 42, 49],'pool',{}),
('KAYAKING · WINDSURFING · SNORKELING',None,[9],'beach',{}),
('MEALTIME IS EASY',None,[47],'food',{}),
('FREE BREAKFAST BUFFET · 6:30–10:30',None,[20, 50],'food',{}),
('EL ALCÁZAR · MAIN BUFFET OVERLOOKING THE POOL',None,[85, 46],'food',{}),
('STEAK · MEXICAN · ITALIAN · SEAFOOD',None,[80, 70, 76, 75],'food',{}),
('MEALS · SNACKS · DRINKS INCLUDED · ROOM SERVICE',None,[77],'food',{}),
('NIGHTFALL BRINGS A DIFFERENT MOOD',None,[87],'night',{}),
('NIGHTCLUB · LIVE MUSIC STAGE',None,[15, 26, 62],'night',{}),
('FEELING PAMPERED?',None,[28],'spa',{}),
('BOOK THE SPA',None,[4],'spa',{}),
('COUPLES ROOMS · BODY TREATMENTS · HYDROTHERAPY · AROMATHERAPY',None,[2],'spa',{}),
('SPA RESERVATIONS REQUIRED',None,[],'spa',{}),
('GYM · YOGA · FITNESS CLASSES',None,[16],'spa',{}),
('CLOSE BY',None,[3],'aer',{}),
('CASINO 12 MIN WALK · BAVARO BEACH 24 MIN · AIRPORT 29 MIN',None,[94, 21],'aer',{}),
('GUESTS HAVE THEIR SAY',None,[6],'room',{}),
('8 / 10 · FROM 2,639 REVIEWS',None,[0],'room',{}),
('CLEANLINESS 8.4 · COUPLES RATE IT HIGHLY',None,[1],'room',{}),
('CLEAN ROOMS · FRIENDLY STAFF · BEACH · FOOD OPTIONS',None,[95, 96],'pool',{}),
('PLAN AHEAD',None,[],'any',{}),
('CHECK-IN 3 PM · CHECK-OUT NOON',None,[],'any',{}),
('RESERVATIONS · DRESS CODE AT DINNER',None,[],'food',{}),
('BRING A CREDIT CARD · NO CASH AT CHECK-IN',None,[],'any',{}),
('GALA DINNER FEE · DEC 24 AND DEC 31',None,[],'any',{}),
('BEACH VENDORS · A POLITE NO THANKS',None,[],'beach',{}),
('NO PETS',None,[],'any',{}),
('HOT TUB · SWIM-UP BAR · BEACH · LINK BELOW',None,[],'aer',{}),
]
EXC=set()
THEMES={'aer': [5, 43, 17, 30, 8, 21, 29, 0, 94], 'pool': [44, 42, 43, 95, 96, 97, 98, 99, 100, 49, 29], 'food': [10, 7, 18, 20, 46, 47, 50, 51, 61, 63, 65, 66, 68, 69, 70, 71, 74, 75, 76, 77, 80, 83, 85, 90, 93], 'night': [15, 26, 62, 87, 67], 'room': [1, 13, 23, 31, 38, 39, 40, 41, 54, 55, 56, 57, 58, 59, 60, 72, 73, 79, 81, 82, 84, 88, 89, 91, 92, 45, 48, 33, 34, 78, 6], 'spa': [4, 28, 2, 16, 37], 'beach': [8, 17, 30, 9, 32, 86], 'any': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14, 15, 16, 17, 18, 20, 21, 22, 23, 25, 26, 28, 29, 30, 31, 32, 33, 34, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100]}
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
if os.path.exists('/home/claude/work/ocp/pieces.json'):
    P=json.load(open('/home/claude/work/ocp/pieces.json'))
    from ocp_texts import CALLS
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
('PRIVATE HOT TUB · OCEAN VIEW',[32],'aer',dict(big=True,title=TTS,flag=True,per=4.5)),
('OCCIDENTAL PUNTA CANA',[5],'aer',dict(per=3.6)),
('SWIM-UP BAR · BEACH · SPA · NIGHTCLUB',[44, 8, 4, 15],'pool',dict(per=1.9)),
('GUESTS GIVE IT 8 / 10',[43],'aer',dict(per=3.6)),
('FULL TOUR ON MY CHANNEL',[0],'aer',dict(per=3.6)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1])

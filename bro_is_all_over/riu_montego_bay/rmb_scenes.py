import json
from rmb_texts import LONG,SHORT
TT=['RIU MONTEGO BAY','JAMAICA']
spec0=[
('ADULTS ONLY · FREE WATER PARK',None,[29],'aer',dict(big=True,title=TT,flag=True)),
('RIU MONTEGO BAY · JAMAICA',None,[1],'aer',{}),
('BEACH · FOOD · NIGHTS · ROOMS · AREA',None,[41],'aer',{}),
('STAY TO THE END · WHAT GUESTS SAY',None,[53],'night',{}),
("LET'S START WITH THE BEACH",None,[8],'beach',{}),
('FREE LOUNGERS · FREE TOWELS · SAILBOATS',None,[16,25],'beach',{}),
('5 OUTDOOR POOLS · HOT TUB · SWIM-UP BAR',None,[20,5],'pool',{}),
('THE REAL FUN STARTS ON THE SLIDES',None,[31],'pool',{}),
('FREE WATER PARK · WATERSLIDES INCLUDED',None,[43],'pool',{}),
('TIME TO EAT',None,[13],'food',{}),
('4 RESTAURANTS',None,[47],'food',{}),
('ROSE HALL · INTERNATIONAL BUFFET',None,[21],'food',{}),
('SOFIA · ITALIAN · GOLDEN DRAGON · ASIAN',None,[48,7],'food',{}),
('KULINARIUM · RESERVATIONS',None,[33],'food',{}),
('BREAKFAST BUFFET · 7 TO 10:30',None,[32],'food',{}),
('ALL INCLUDED · MINIBAR · TIPS',None,[39],'food',{}),
("PEPE'S FOOD · EXODUS LOBBY LOUNGE",None,[17,11],'food',{}),
('WHEN THE SUN GOES DOWN',None,[12,52],'night',{}),
('ENTERTAINMENT · THEME PARTIES · NIGHTCLUB',None,[14,51,9],'night',{}),
('A ROOM TO RECHARGE IN',None,[2],'room',{}),
('826 ROOMS',None,[6],'room',{}),
('DOUBLE · 312 SQ FT · SLEEPS 2',None,[15,27],'room',{}),
('SUITE WITH SEA VIEW · 624 SQ FT',None,[37,10],'room',{}),
('BALCONY · A/C · WIFI · SAFE · MINIBAR',None,[22,49],'room',{}),
('WANT TO SLOW THINGS DOWN?',None,[42],'spa',{}),
('RENOVA SPA · MASSAGE · AROMATHERAPY',None,[23,26],'spa',{}),
('FITNESS CLASSES · TENNIS · VOLLEYBALL · SAILING',None,[4,18],'gym',{}),
('BEYOND THE GATES',None,[44],'loc',{}),
('WHITTER VILLAGE · 4 MIN WALK',None,[38],'loc',{}),
("DOCTOR'S CAVE BEACH · AIRPORT UNDER 15 MIN",None,[45],'loc',{}),
('FREE PARKING',None,[30],'loc',{}),
('WHAT GUESTS SAY',None,[34],'night',{}),
('8.6 / 10 · FROM 5,868 REVIEWS',None,[3],'bath',{}),
('CLEANLINESS 9 · SERVICE 9',None,[24],'bath',{}),
('FRIENDLY STAFF · CLEAN ROOMS · THE BEACH',None,[40],'room',{}),
('A FEW TIPS',None,[19],'any',{}),
('CHECK-IN 3 PM · CHECK-OUT NOON',None,[28],'any',{}),
('AGE 18+ · 21 DURING SPRING BREAK',None,[50],'any',{}),
('BOOK SPA TREATMENTS BEFORE YOU ARRIVE',None,[36],'spa',{}),
('A BEACH · A WATER PARK · A PARTY · LINK BELOW',None,[46],'aer',{}),
]
EXC=set()
THEMES=dict(aer=[29,41,1,30,44],pool=[20,5,44,30,38,45,1],food=[47,46,13,48,21,35,32,33,7,17,39,11,40],room=[15,27,37,10,22,28,49,50,2],bath=[3,24,36],gym=[4,42,18,45],beach=[8,16,25],night=[14,12,52,53,51,9,19,34,11],spa=[23,26],loc=[29,41,8,16,44,30,1,38,45],any=[8,16,44,30,38,1,41,12,9,34,20,5])
used=set();spec=[]
ORDER_ANY=[q for v in THEMES.values() for q in v]+list(range(1,54))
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
if os.path.exists('/home/claude/work/rmb/pieces.json'):
    P=json.load(open('/home/claude/work/rmb/pieces.json'))
    from rmb_texts import CALLS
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
('FREE WATER PARK · ADULTS ONLY',[29],'aer',dict(big=True,title=TTS,flag=True,per=4.5)),
('RIU MONTEGO BAY · JAMAICA',[1],'aer',dict(per=2.5)),
('WATERSLIDES BY DAY · THEME PARTIES AT NIGHT',[43,12],'night',dict(per=2.5)),
('5 POOLS · 4 RESTAURANTS · SPA · GYM',[20,47],'pool',dict(per=2.5)),
('GUESTS GIVE IT 8.6 / 10',[34],'night',dict(per=3)),
('FULL TOUR ON MY CHANNEL',[8],'beach',dict(per=3)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={}
if __name__=='__main__':
    allp=[p for s in spec for p in s[2]];print(len(allp),len(set(allp)),[p for p in set(allp) if allp.count(p)>1]);print([ (i,s[2]) for i,s in enumerate(spec)])

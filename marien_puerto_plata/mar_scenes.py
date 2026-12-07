import json
A='/home/claude/work/mar/'
TT=['MARIEN','PUERTO PLATA']
def phr(k): return [l.strip() for l in open(A+f'voice/{k}_phrases.txt',encoding='utf-8') if l.strip()]
PA,PB,PC,PS=phr('a'),phr('b'),phr('c'),phr('short')
R='THE RESORT';PO='THE POOL';BE='THE BEACH';FD='FOOD & DRINKS';NI='THE NIGHTS';SP='SPA & ACTIVITIES';RO='THE ROOMS';LO='THE LOCATION';TP='A FEW TIPS';VE='GUEST REVIEWS'
spec=[
('a','ALL-INCLUSIVE · HUGE POOL · LIVE SHOWS',None,[76,1],dict(big=True,title=TT,flag=True,per=5.5)),
('a','GUESTS GIVE IT 7.6 / 10 · 1,000+ REVIEWS',R,[25,5],dict(per=3.0)),
('a','FIRST, THE POOL',PO,[6],dict(per=9)),
('a','BIG AND WINDING · PALMS · A GREEN MOUNTAIN',PO,[46,47,48,84],dict(big=True,per=1.4)),
('a','A WATERSLIDE · A CHILDREN\'S POOL · LOUNGERS',PO,[83,85,29],dict(per=1.6)),
('a','POOLSIDE BAR · INCLUDED',PO,[12,19],dict(per=2.0)),
('a','NOW, THE BEACH',BE,[9],dict(per=9)),
('a','COSTA DORADA · SOFT SAND · UMBRELLAS',BE,[80,77,79],dict(per=1.6)),
('a','WINDSURFING · SNORKELING · BEACH VOLLEYBALL',BE,[72,7,31],dict(per=2.5)),
('b','NOW, THE FOOD',FD,[18],dict(per=9)),
('b','CAYUCO BUFFET · THEMED STATIONS · BREAKFAST 7:00–10:30',FD,[32,33,20],dict(per=2.4)),
('b','3 À LA CARTE RESTAURANTS · INCLUDED',FD,[86],dict(big=True,per=9)),
('b','MEDITERRANEAN · BRAZILIAN · MEXICAN · DINNER 6:30–10:00',FD,[87,89,91,92,50,52],dict(big=True,per=1.6)),
('b','SNACK BAR · MIDDAY TO LATE NIGHT',FD,[53,11],dict(per=2.0)),
('b','NOW, THE NIGHTS',NI,[35],dict(per=9)),
('b','LIVE SHOWS AND MUSIC · EVERY NIGHT',NI,[26,27],dict(big=True,per=2.2)),
('b','A DANCE BAR WITH A NIGHTCLUB AREA',NI,[88],dict(per=9)),
('b','DANCE CLASSES · AEROBICS · THEME PARTIES',NI,[70,108],dict(per=2.0)),
('c','NOW, THE SPA & ACTIVITIES',SP,[16],dict(per=9)),
('c','MASSAGE CABINS · SAUNA · STEAM ROOM · EXTRA COST',SP,[14],dict(per=9)),
('c','A/C GYM · 2 TENNIS COURTS · GAME ROOM',SP,[23,39],dict(per=2.5)),
('c','NOW, THE ROOMS',RO,[2],dict(per=9)),
('c','A/C · MINIBAR · SAFE · BALCONY',RO,[22,40,41,43],dict(per=1.5)),
('c','DELUXE ROOMS & SUITES · GARDEN, POOL OR OCEAN VIEW',RO,[15,24,62,64],dict(per=1.3)),
('c','NOW, THE LOCATION',LO,[45],dict(per=9)),
('c','COSTA DORADA · PLAYA DORADA 8 MIN · AIRPORT ≈ 25 MIN',LO,[30,44],dict(per=3.2)),
('c','ISABEL DE TORRES CABLE CAR · DAMAJAGUA WATERFALLS',LO,[21],dict(per=9)),
('c','A FEW TIPS',TP,[10],dict(per=9)),
('c','DATED BUT CLEAN ROOMS · ASK FOR A RENOVATED ONE',TP,[110,113],dict(per=2.8)),
('c','SEA MOSS AT TIMES · THE POOL FOR A CLEAR SWIM',TP,[78],dict(per=9)),
('c','ONE À LA CARTE RESTAURANT OPEN EACH NIGHT? CHECK AT ARRIVAL',TP,[94],dict(per=9)),
('c','WHAT DO GUESTS SAY?',VE,[4],dict(per=9)),
('c','FRIENDLY STAFF · CLEAN ROOMS · POOL & BEACH',VE,[102,98,95],dict(per=3.2)),
('c','GUEST FAVORITES: MYLOS & THE MEXICAN RESTAURANT',VE,[90,100],dict(per=2.4)),
('c','CHECK DATES & PRICES IN THE LINK BELOW',VE,[93],dict(per=9)),
]
P=PA+PB+PC
assert len(spec)==len(P),(len(spec),len(P))
allp=[p for s in spec for p in s[3]]
assert len(allp)==len(set(allp)),[p for p in set(allp) if allp.count(p)>1]
L=[(sp[0],P[i],sp[1],sp[2],sp[3],sp[4]) for i,sp in enumerate(spec)]
S=[
(PS[0],'BRAZILIAN · MEXICAN · MEDITERRANEAN?',[87],dict(big=True,title=TT,flag=True,per=9)),
(PS[1],'3 À LA CARTE RESTAURANTS INCLUDED',[92,89,86],dict(per=1.8)),
(PS[2],'DINNER 6:30–10 PM · NO RESERVATION NEEDED',[50,52],dict(per=2.4)),
(PS[3],'A BUFFET WITH THEMED STATIONS',[32,33],dict(per=1.5)),
(PS[4],'LIVE SHOWS AT THE THEATER',[26,35],dict(per=1.2)),
(PS[5],'A HUGE WINDING POOL',[46,76],dict(per=1.5)),
(PS[6],'FULL TOUR ON MY CHANNEL',[1],dict(per=9)),
]
FX={87:.5,92:.5,89:.5,86:.5,50:.5,52:.5,32:.5,33:.5,26:.5,35:.5,46:.5,76:.4,1:.5}
print('unused photos:',len(set(range(1,121))-set(allp)))

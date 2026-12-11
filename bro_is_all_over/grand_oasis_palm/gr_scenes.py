import json
A='/home/claude/work/go/'
TT=['GRAND OASIS PALM','CANCUN']
def phr(k): return [l.strip() for l in open(A+f'voice/{k}_phrases.txt',encoding='utf-8') if l.strip()]
PA,PB,PC,PS=phr('a'),phr('b'),phr('c'),phr('short')
BE='THE BEACH';PO='THE POOLS';FD='FOOD & DRINKS';SP='SPA & GYM';RO='THE ROOMS';LO='THE LOCATION';TP='A FEW TIPS';VE='GUEST REVIEWS'
spec=[
('a','AFFORDABLE ALL-INCLUSIVE · PIRATE-THEMED BEACH CLUB',None,[0,7],dict(big=True,title=TT,flag=True,per=4.5)),
('a','WHAT DO GUESTS LOVE MOST? STAY TO THE END',None,[44],dict(per=9)),
('a','WHERE THE SAND MEETS THE WATER',BE,[6],dict(per=9)),
('a','CALM, CLEAR WATER · LITTLE SEAWEED (GUESTS)',BE,[31,14],dict(per=2.4)),
('a','LOUNGERS · UMBRELLAS · A BEACH BAR',BE,[32,5],dict(per=2.4)),
('a','KAYAKING & VOLLEYBALL',BE,[41],dict(per=9)),
('a','A BREAK FROM THE SAND',PO,[60],dict(per=9)),
('a','PALM-LINED POOL · SWIM-UP BAR',PO,[58,62,65,68],dict(per=1.8)),
('a','SPLASH AREA · SLIDES · PIRATE STATUES',PO,[2,22,49,42],dict(per=1.5)),
('b','TIME TO EAT',FD,[8],dict(per=9)),
('b','7 RESTAURANTS · COCOA · LOS AGAVES · MAKITACO',FD,[9,17,67],dict(per=2.0)),
('b','FREE BREAKFAST BUFFET · 7:00–10:30 AM',FD,[34,73,33],dict(per=2.0)),
('b','8 BARS & LOUNGES · BEACH BAR · SWIM-UP BAR',FD,[24,39,15,37],dict(per=1.7)),
('b','TIME TO SLOW DOWN',SP,[1],dict(per=9)),
('b','SENSORIA SPA · FACIALS · BODY WRAPS',SP,[35,26],dict(per=2.4)),
('b','A GYM ON SITE',SP,[12],dict(per=9)),
('c','AFTER A LONG DAY',RO,[29],dict(per=9)),
('c','A/C · A SAFE · SOUND-INSULATED WALLS',RO,[27,72,75],dict(per=2.0)),
('c','SOME ROOMS HAVE A WATER VIEW',RO,[23],dict(per=9)),
('c','FREE TOILETRIES · HAIR DRYER',RO,[21],dict(per=9)),
('c','WHAT\'S AROUND THE RESORT?',LO,[66],dict(per=9)),
('c','BOULEVARD KUKULKAN · NICHUPTÉ LAGOON 1 MIN WALK',LO,[63,64],dict(per=2.6)),
('c','LANGOSTA BEACH 11 MIN · PLAYA TORTUGAS 13 MIN ON FOOT',LO,[43,3],dict(per=2.6)),
('c','CANCUN AIRPORT ≈ 30 MIN BY CAR',LO,[4,16],dict(per=2.0)),
('c','A FEW TIPS FOR YOUR STAY',TP,[61],dict(per=9)),
('c','TRY EVERY RESTAURANT · MIX IN SPOTS NEARBY',TP,[71,69],dict(per=2.6)),
('c','FREE PARKING',TP,[38],dict(per=9)),
('c','BREAKFAST ENDS AT 10:30',TP,[77],dict(per=9)),
('c','WHAT DO PAST GUESTS SAY?',VE,[13],dict(per=9)),
('c','7.0 / 10 · OVER 1,000 REVIEWS',VE,[56],dict(per=9)),
('c','STAFF & CLEANLINESS SCORE HIGHEST · CALM, CLEAR BEACH',VE,[57,59],dict(per=3.2)),
('c','CHECK DATES & PRICES IN THE LINK BELOW',VE,[52],dict(per=9)),
]
P=PA+PB+PC
assert len(spec)==len(P),(len(spec),len(P))
allp=[p for s in spec for p in s[3]]
assert len(allp)==len(set(allp)),[p for p in set(allp) if allp.count(p)>1]
L=[(sp[0],P[i],sp[1],sp[2],sp[3],sp[4]) for i,sp in enumerate(spec)]
S=[
(PS[0],'HAMMOCKS IN THE SEA?',[13],dict(big=True,title=TT,flag=True,per=9)),
(PS[1],'THE HOTEL ZONE · CANCUN',[7],dict(per=9)),
(PS[2],'CALM, CLEAR WATER · LITTLE SEAWEED',[31,6],dict(per=1.8)),
(PS[3],'KAYAKING & VOLLEYBALL',[41,32],dict(per=1.5)),
(PS[4],'THE POOL',[60],dict(per=9)),
(PS[5],'SWIM-UP BAR · PALM TREES',[62,68],dict(per=1.8)),
(PS[6],'7 RESTAURANTS ON SITE',[9,17],dict(per=1.6)),
(PS[7],'FREE BREAKFAST BUFFET',[34],dict(per=9)),
(PS[8],'8 BARS & LOUNGES',[24,15],dict(per=1.6)),
(PS[9],'SENSORIA SPA',[1,26],dict(per=1.6)),
(PS[10],'FULL TOUR ON MY CHANNEL',[44],dict(per=9)),
]
assert len(S)==len(PS),(len(S),len(PS))
FX={}
print('unused photos:',len(set(range(0,79))-set(allp)))

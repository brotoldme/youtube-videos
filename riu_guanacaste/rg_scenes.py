A='/home/claude/work/rg/'
TT=['RIU GUANACASTE','COSTA RICA']
P=[]
for k in 'abc': P+=[l.strip() for l in open(A+f'voice/{k}_phrases.txt') if l.strip()]
R='THE RESORT';RO='THE ROOMS';WA='WATER PARK';NI='THE NIGHTS';FD='FOOD & DRINKS';SP='SPA & ACTIVITIES';LO='THE LOCATION';TP='A FEW TIPS';VE='VERDICT';BE='THE BEACH'
spec=[
('a','ALL-INCLUSIVE · FREE WATER PARK · NEON NIGHTS',None,[6],dict(big=True,title=TT,flag=True,per=9)),
('a','8.4 / 10 · 1,196 REVIEWS',R,[9],dict(per=9)),
('a','STAY TO THE END FOR MY HONEST SCORE',R,[4],dict(per=9)),
('a','FIRST, THE ROOMS',RO,[60],dict(per=9)),
('a','OVER 1,000 ROOMS',RO,[2,18,27],dict(per=3.0)),
('a','A/C · MINIBAR · SAFE · FREE WI-FI · BALCONY OR PATIO',RO,[56,57,58],dict(per=2.6)),
('a','SOME WITH A BATHTUB IN THE ROOM',RO,[33,3,45],dict(per=2.0)),
('a','AN OPEN, AIRY LOBBY',RO,[7,15,5],dict(per=2.0)),
('b','NOW, THE WATER PARK',WA,[75],dict(per=9)),
('b','SPLASH WATER WORLD · FREE FOR GUESTS',WA,[78,79,77],dict(big=True,per=2.0)),
('b','BIG GREEN SLIDES · A SPLASH AREA',WA,[76,80,66,67],dict(per=1.5)),
('b','POOLS WITH SWIM-UP BARS',WA,[23,84,85,82],dict(per=1.8)),
('b','MATAPALO BEACH',BE,[68,73,74,72],dict(per=2.0)),
('b','BEACH VOLLEYBALL · SNORKELING · WINDSURFING',BE,[14,30],dict(per=2.0)),
('b','NOW, THE NIGHTS',NI,[62],dict(per=9)),
('b','RIU PARTY · NEON SHOWS · LIVE MUSIC · NIGHTCLUB',NI,[120,124,126,121],dict(big=True,per=1.9)),
('b','A THEATER · A SPORTS BAR · COCKTAILS',NI,[10,64,11,8],dict(per=1.5)),
('b','NOW, THE FOOD',FD,[90],dict(per=9)),
('b','SEVERAL RESTAURANTS · A BIG BUFFET',FD,[86,87,88,89],dict(per=2.0)),
('b','GUESTS PRAISE THE BUFFET',FD,[93,94,91],dict(per=2.0)),
('b','DRINKS INCLUDED · SWIM-UP, POOL & LOBBY BARS',FD,[17,16,36],dict(per=2.4)),
('c','NOW, THE SPA & ACTIVITIES',SP,[59],dict(per=9)),
('c','RENOVA SPA · HOT STONE MASSAGE · FACIALS · SCRUBS',SP,[29],dict(per=9)),
('c','GYM CLASSES · INDOOR TENNIS · BILLIARDS',SP,[128,44],dict(per=2.5)),
('c','NOW, THE LOCATION',LO,[69],dict(per=9)),
('c','MATAPALO BEACH · GUANACASTE · AIRPORT ABOUT 50 MIN',LO,[70,71],dict(per=3.5)),
('c','A FEW TIPS',TP,[106],dict(per=9)),
('c','WATER PARK: A BIT OF A WALK · OPEN 6 DAYS A WEEK',TP,[35],dict(per=9)),
('c','FOOD VARIETY: TRY THE DIFFERENT RESTAURANTS',TP,[42],dict(per=9)),
('c','SPA TREATMENTS: BOOK BEFORE YOU ARRIVE',TP,[92],dict(per=9)),
('c','NO ELEVATORS · ASK FOR A GROUND-FLOOR ROOM',TP,[19],dict(per=9)),
('c','IS IT WORTH IT?',VE,[37],dict(per=9)),
('c','CLEAN · FRIENDLY STAFF · 1,196 REVIEWS',VE,[25,38],dict(per=2.5)),
('c','FAMILIES · FRIENDS · A PARTY AFTER THE BEACH',VE,[12,28],dict(per=2.5)),
('c','MY HONEST SCORE: 8 / 10',VE,[1],dict(big=True,per=9)),
('c','CHECK DATES & PRICES IN THE LINK BELOW',VE,[118],dict(per=9)),
]
assert len(spec)==len(P),(len(spec),len(P))
allp=[p for s in spec for p in s[3]]
assert len(allp)==len(set(allp)),[p for p in set(allp) if allp.count(p)>1]
L=[(sp[0],P[i],sp[1],sp[2],sp[3],sp[4]) for i,sp in enumerate(spec)]
SP_=[l.strip() for l in open(A+'voice/short_phrases.txt') if l.strip()]
S=[
(SP_[0],'A COSTA RICA RESORT WITH ITS OWN NIGHTCLUB?',[65],dict(big=True,title=TT,flag=True,per=9)),
(SP_[1],'NEON SHOWS · LIVE MUSIC AFTER SUNSET',[124,126,120],dict(per=2.0)),
(SP_[2],'A WIDE BEACH · GREEN HILLS',[72,9],dict(per=2.0)),
(SP_[3],'SWIM-UP BARS · A FREE WATER PARK',[84,78,76],dict(per=1.8)),
(SP_[4],'BALCONY OR PATIO · DRINKS IN THE ROOM',[56,2],dict(per=2.2)),
(SP_[5],'8.4 / 10 · 1,196 REVIEWS',[1],dict(per=9)),
(SP_[6],'FULL TOUR ON MY CHANNEL',[6],dict(per=9)),
]
FX={65:.5,124:.5,126:.5,120:.5,72:.5,9:.5,84:.5,78:.5,76:.4,56:.5,2:.5,1:.5,6:.5}
print('unused photos:',len(set(range(1,129))-set(allp)))

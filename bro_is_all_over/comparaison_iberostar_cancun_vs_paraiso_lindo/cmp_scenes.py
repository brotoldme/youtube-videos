import json
from cmp_texts import LONG,SHORT
TT=['IBEROSTAR SELECTION','CANCÚN VS','PARAÍSO LINDO']
L0=1000
S0=[
('TWO IBEROSTAR SELECTION RESORTS · ONE CHOICE',[42],'caer',dict(big=True,title=TT,flag=True)),
('A SHOW EVERY NIGHT · AN INFINITY POOL',[44],'cpool',{}),
('A WATER PARK WITH 7 SLIDES',[1068],'lpool',{}),
('WHICH ONE FITS YOU?',[1043],'laer',{}),
('SIDE BY SIDE · FROM THE WATER TO THE ROOMS',[40,1030],'caer',{}),
('STAY TO THE END · WHO IS EACH ONE FOR?',[1003],'laer',{}),
('THE SETTING',[29],'caer',{}),
('CANCÚN · HOTEL ZONE · AAA FOUR DIAMOND',[87,5,48],'caer',{}),
('PARAÍSO LINDO · RIVIERA MAYA · PLAYA DEL CARMEN',[1017,1000,1026],'laer',{}),
('WATER IS WHERE THEY SPLIT',[77],'cpool',{}),
('CANCÚN · INFINITY POOL · SWIM-UP BAR',[27,79],'cpool',{}),
('ACTIVITY POOL · SPLASH POOL · QUIET POOL · FREE WATER PARK',[88,89,86],'cpool',{}),
('PARAÍSO LINDO · BIG ON WATER',[1069],'lpool',{}),
('7 SLIDES · LAZY RIVER',[1072,1079,1070],'lpool',{}),
('WAVE POOL · SWIM-UP BAR · ENTRY INCLUDED',[1076,1085,1086],'lpool',{}),
('STEP ONTO THE BEACH',[1080],'lbeach',{}),
('CANCÚN · TOWELS INCLUDED · YOGA · VOLLEYBALL · TENNIS',[24,9,99],'cbeach',{}),
('PARAÍSO LINDO · A WIDE WHITE BEACH · BLUE FLAG',[1008,1030],'lbeach',{}),
('PALAPAS · 2 BEACH BARS · WINDSURFING · KAYAKING',[1016,1035,1064],'lbeach',{}),
('HUNGRY?',[32],'cfood',{}),
('BOTH HAVE YOU COVERED',[1051],'lfood',{}),
('CANCÚN · FREE BREAKFAST BUFFET · THEMED DINNERS',[23],'cfood',{}),
('WOOD-FIRED ITALIAN · TEPPANYAKI AT NAGA HIBACHI',[46,8],'cfood',{}),
('STEAK HOUSE · CARIBBEAN · STARCAFÉ 24 HOURS',[49,16],'cfood',{}),
('PARAÍSO LINDO · FREE BREAKFAST · INTERNATIONAL BUFFET',[1052,1053,1010],'lfood',{}),
('STEAKHOUSE · GREEK · ITALIAN · MEXICAN · FRENCH',[1020,1050,1094],'lfood',{}),
('THE WAVES RESORTS NEXT DOOR · TEPPANYAKI GRILL',[1054,1090,1092],'lfood',{}),
('AFTER SUNSET · BOTH LIGHT UP A STAGE',[1083],'lnight',{}),
('CANCÚN · A PROFESSIONAL SHOW EVERY NIGHT',[7,20,45],'cnight',{}),
('PARAÍSO LINDO · A THEATER SHOW EVERY NIGHT',[1028],'lnight',{}),
('10 BARS · GIANT AQUARIUM · A NIGHTCLUB',[1021,1034,1058],'lnight',{}),
('TIME FOR A LOOK AT THE ROOMS',[82],'croom',{}),
('CANCÚN · OCEAN VIEWS',[70,71],'croom',{}),
('PREMIUM OCEAN VIEW · ALMOST 400 SQ FT · SLEEPS 4',[2,72],'croom',{}),
('OCEANFRONT VILLA · SWIM-OUT BEACHFRONT VILLA',[37,73,80],'croom',{}),
('MASTER SUITE · ALMOST 1,500 SQ FT',[76,12],'croom',{}),
('FREE MINIBAR · SAFE · WI-FI',[83,62],'croom',{}),
('PARAÍSO LINDO · 14 ROOM TYPES · BALCONY · AC · MINIBAR',[1039,1040,1057],'lroom',{}),
('TROPICAL VIEW · NEAR THE POOL OR BEACH · JUNIOR SUITE',[1059,1061,1042],'lroom',{}),
('OUT THE FRONT DOOR',[18],'caer',{}),
('CANCÚN · LAGOON 1 MIN · MALLS 2 MIN ON FOOT',[10,41,81],'caer',{}),
('AIRPORT ABOUT 24 MIN BY CAR',[43],'caer',{}),
('PARAÍSO LINDO · MAROMA BEACH 9 MIN · AIRPORT 34 MIN',[1064,1045],'laer',{}),
('BOTH HAVE A SPA AND GOLF NEARBY · FREE PARKING',[90,1089,1024],'cspa',{}),
('GUESTS HAVE PLENTY TO SAY',[75],'croom',{}),
('CANCÚN 8.4 / 10 · PARAÍSO LINDO 8.8 / 10',[1087,64],'lpool',{}),
('CANCÚN · FRIENDLY STAFF · CLEAN ROOMS · SWIM-UP BAR',[66,61],'croom',{}),
('PARAÍSO LINDO · CLEAN ROOMS · FOOD · AQUA AEROBICS',[1036,1060],'lroom',{}),
('TWO QUICK TIPS',[68],'croom',{}),
('CANCÚN · RESERVE THE HIBACHI · BOOK THE SPA',[11,17,91],'cspa',{}),
('PARAÍSO LINDO · CREDIT CARD OR ID · BOOK THE JAPANESE',[1073,1005,1018],'lfood',{}),
('WHO IS EACH ONE FOR?',[1],'caer',{}),
('CANCÚN · A SHOW · AN INFINITY POOL · THE OCEAN AT YOUR WINDOW',[6,21,92],'cpool',{}),
('PARAÍSO LINDO · 7 SLIDES · BLUE FLAG · MANY RESTAURANTS',[1029,1075,1081],'lpool',{}),
('BOTH LINKS ARE IN THE DESCRIPTION',[28,1000],'caer',{}),
]
assert len(S0)==len(LONG),(len(S0),len(LONG))
S=[
('TWO IBEROSTAR SELECTION RESORTS',[42],'caer',dict(big=True,title=['IBEROSTAR SELECTION','CANCÚN VS','PARAÍSO LINDO'],flag=True,per=4.0)),
('A SHOW EVERY NIGHT · AN INFINITY POOL',[44],'cpool',dict(per=4.0)),
('A WATER PARK WITH 7 SLIDES',[1068],'lpool',dict(per=4.0)),
('GUESTS RATE THEM 8.4 AND 8.8 / 10',[87,1087],'cpool',dict(per=2.0)),
('WHICH ONE FITS YOU?',[1043],'laer',dict(per=3.0)),
('FULL COMPARISON ON MY CHANNEL',[5],'caer',dict(per=4.0)),
]
assert len(S)==len(SHORT),(len(S),len(SHORT))
FX={}
import os
L=[]
if os.path.exists('/home/claude/work/cmp/pieces.json'):
    P=json.load(open('/home/claude/work/cmp/pieces.json'))
    from cmp_texts import CALLS
    dur=[]
    for ck,ps in CALLS.items():
        for j,l in enumerate([l for l in LONG if l[0] in ps]):
            st,en,gap=P[ck][j];dur.append(en-st+gap)
    for i,sp in enumerate(S0):
        ex=dict(sp[3]);ex["per"]=max(2.0,min(6.5,dur[i]/len(sp[1])))
        L.append((LONG[i][0],LONG[i][2],sp[0],None,sp[1],sp[2],ex))

import re,sys
import rrp_voice as V
REV=[("one thousand three hundred eighty two","1,382"),("forty four room options","44 room options"),("three hundred seventy seven","377"),("four hundred sixty three","463"),("eight hundred fifty","850"),("seven point two out of ten","7.2 out of 10"),("six thousand seven hundred eighty nine","6,789"),("nine restaurants","9 restaurants"),("five outdoor pools","5 outdoor pools"),("three swim up bars","3 swim up bars"),("three of them","3 of them"),("five pools","5 pools"),("Nine restaurants","9 restaurants"),("eighteen","18"),("seven minute","7 minute"),("thirteen minutes","13 minutes"),("sixteen minute","16 minute"),("twenty five to forty","25 to 40"),("twenty four hours","24 hours"),("three in the afternoon to eleven at night","3 in the afternoon to 11 at night"),("up to six","up to 6"),("Two golf","2 golf")]
def disp(s):
    for a,b in REV: s=s.replace(a,b)
    return s
def sp(t):
    ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' ')); assert ' '.join(ss)==t.replace('\n',' '); return ss
PARTS={'a1':[('p1',4),('p2',3),('p3',3),('p4',2)],'a2':[('p5',4),('p6',3)],'a3':[('p7',3),('p8',2),('p9',2)],'a4':[('p10',4),('p11',3),('p12',3)],'a5':[('p13',3),('p14',5),('p15',2)]}
SRC={'a1':V.A,'a2':V.B,'a3':V.C,'a4':V.D,'a5':V.E}
LONG=[]
for k,t in SRC.items():
    ss=sp(t);i=0
    for p,n in PARTS[k]:
        for s in ss[i:i+n]: LONG.append((p,s,disp(s)))
        i+=n
    assert i==len(ss),(k,i,len(ss))
SHORT=sp(V.S)
SHORT_D=[disp(s) for s in SHORT]
CALLS={k:tuple(p for p,_ in v) for k,v in PARTS.items()}
VFILE={'a1':'rrp_a1','a2':'rrp_a2','a3':'rrp_a3','a4':'rrp_a4','a5':'rrp_a5','short':'rrp_s'}
def voice(s): return s
if __name__=='__main__': print(len(LONG),len(SHORT))

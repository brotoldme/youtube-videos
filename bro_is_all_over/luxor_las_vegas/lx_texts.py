import re,sys
import lx_voice as V
REV=[("four thousand three hundred ninety seven","4,397"),("one hundred twenty thousand","120,000"),("one thousand one hundred","1,100"),("sixty two","62"),("two hot tubs","2 hot tubs"),("Ten restaurants","10 restaurants"),("ten restaurants","10 restaurants"),("two coffee","2 coffee"),("four bars","4 bars"),("seven to eleven in the morning","7 to 11 in the morning"),("four hundred twenty","420"),("four hundred fifty two","452"),("seven hundred eighty","780"),("fifty inch","50 inch"),("twenty four hour","24 hour"),("twenty four hours","24 hours"),("seven point eight out of ten","7.8 out of 10"),("more than forty two thousand","more than 42,000"),("twenty dollars","20 dollars"),("forty for valet","40 for valet"),("three in the afternoon","3 in the afternoon"),("eleven in the morning","11 in the morning"),("twenty one to check in","21 to check in")]
def disp(s):
    for a,b in REV: s=s.replace(a,b)
    return s
def sp(t):
    ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' ')); assert ' '.join(ss)==t.replace('\n',' '); return ss
PARTS={'a1':[('p1',4),('p2',3),('p3',2)],'a2':[('p4',4),('p5',2)],'a3':[('p6',4),('p7',3),('p8',2)],'a4':[('p9',3),('p10',5),('p11',1)]}
SRC={'a1':V.A,'a2':V.B,'a3':V.C,'a4':V.D}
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
VFILE={'a1':'lx_a1','a2':'lx_a2','a3':'lx_a3','a4':'lx_a4','short':'lx_s'}
def voice(s): return s
if __name__=='__main__': print(len(LONG),len(SHORT))

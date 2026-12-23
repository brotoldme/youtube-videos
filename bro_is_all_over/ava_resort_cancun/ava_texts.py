import re,sys
import ava_voice as V
REV=[("one thousand six hundred twenty two","1,622"),("fourteen restaurants","14 restaurants"),("Fourteen restaurants","14 restaurants"),("six outdoor pools","6 outdoor pools"),("almost three acres","almost 3 acres"),("eight point six out of ten","8.6 out of 10"),("one thousand eight hundred seventy five","1,875"),("four hundred sixty three","463"),("six hundred thirty five","635"),("thirteen hundred fifty six","1,356"),("thirteen hundred","1,300"),("sixty five inch","65-inch"),("six person","6 person"),("eighteen hole","18 hole"),("eighteen","18"),("fifteen to twenty five","15 to 25"),("fifteen minute","15 minute"),("twenty four hours","24 hours"),("from seven until noon","from 7 until noon"),("three in the afternoon","3 in the afternoon"),("up to six","up to 6"),("Two of them","2 of them"),("two more bars","2 more bars"),("sleeps four","sleeps 4")]
def disp(s):
    for a,b in REV: s=s.replace(a,b)
    return s
def sp(t):
    ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' ')); assert ' '.join(ss)==t.replace('\n',' '); return ss
PARTS={'a1':[('p1',5),('p2',6)],'a2':[('p3',7)],'a3':[('p4',7)],'a4':[('p5',8)],'a5':[('p6',4),('p7',6)]}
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
VFILE={'a1':'avl_a1','a2':'avl_a2','a3':'avl_a3','a4':'avl_a4','a5':'avl_a5','short':'avl_s'}
def voice(s): return s
if __name__=='__main__': print(len(LONG),len(SHORT))

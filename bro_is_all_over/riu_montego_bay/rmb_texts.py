import re,sys
import rmb_voice as V
REV=[("eight hundred twenty six","826"),("three hundred twelve","312"),("six hundred twenty four","624"),("five thousand eight hundred sixty eight","5,868"),("eight point six out of ten","8.6 out of 10"),("seven to ten thirty","7 to 10:30"),("four minute","4 minute"),("eight minute","8 minute"),("less than fifteen","less than 15"),("three in the afternoon","3 in the afternoon"),("twenty one","21"),("eighteen","18"),("five outdoor pools","5 outdoor pools"),("four restaurants","4 restaurants"),("Five pools","5 pools"),("seven to ten thirty","7 to 10:30"),("ten thirty","10:30"),("both score nine","both score 9"),("sleeps two","sleeps 2"),("is five.","is 5.")]
def disp(s):
    for a,b in REV: s=s.replace(a,b)
    return s
def sp(t):
    ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' ')); assert ' '.join(ss)==t.replace('\n',' '); return ss
PARTS={'a1':[('p1',9)],'a2':[('p2',8)],'a3':[('p3',7)],'a4':[('p4',7)],'a5':[('p5',9)]}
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
VFILE={'a1':'rmb_a1','a2':'rmb_a2','a3':'rmb_a3','a4':'rmb_a4','a5':'rmb_a5','short':'rmb_s'}
def voice(s): return s
if __name__=='__main__':
    print(len(LONG),len(SHORT))
    for i,l in enumerate(LONG): print(i,l[2])
    for i,s in enumerate(SHORT_D): print('S',i,s)

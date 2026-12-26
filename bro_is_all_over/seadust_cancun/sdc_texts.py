import re,sys
import sdc_voice as V
REV=[("five hundred two","502"),("seven point four out of ten","7.4 out of 10"),("three thousand three hundred ten","3,310"),("Nine restaurants","9 restaurants"),("nine restaurants","9 restaurants"),("nine bars","9 bars"),("three outdoor pools","3 outdoor pools"),("Three pools","3 pools"),("three single beds","3 single beds"),("seven interactive","7 interactive"),("twelve minute","12 minute"),("five minutes","5 minutes"),("three in the afternoon","3 in the afternoon"),("age is eighteen","age is 18"),("sleeps up to five","sleeps up to 5")]
def disp(s):
    for a,b in REV: s=s.replace(a,b)
    return s
def sp(t):
    ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' ')); assert ' '.join(ss)==t.replace('\n',' '); return ss
PARTS={'a1':[('p1',9)],'a2':[('p2',8)],'a3':[('p3',7)],'a4':[('p4',7)],'a5':[('p5',8)]}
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
VFILE={'a1':'sdc_a1','a2':'sdc_a2','a3':'sdc_a3','a4':'sdc_a4','a5':'sdc_a5','short':'sdc_s'}
def voice(s): return s
if __name__=='__main__':
    print(len(LONG),len(SHORT))
    for i,l in enumerate(LONG): print(i,l[2])
    for i,s in enumerate(SHORT_D): print('S',i,s)

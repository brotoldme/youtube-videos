import re,sys
import rbu_voice as V
REV=[("Six water slides","6 water slides"),("six slides","6 slides"),("six days","6 days"),("five outdoor pools","5 outdoor pools"),("two of them with swim up","2 of them with swim up"),("seven to ten","7 to 10"),("about one thousand rooms","about 1,000 rooms"),("one or two floors","1 or 2 floors"),("two doubles","2 doubles"),("three treatment rooms","3 treatment rooms"),("fifteen minute","15 minute"),("four minutes","4 minutes"),("thirty minutes","30 minutes"),("seven point eight out of ten","7.8 out of 10"),("two thousand eight hundred thirty","2,830"),("three in the afternoon","3 in the afternoon"),("age is eighteen","age is 18"),("about four feet","about 4 feet")]
def disp(s):
    for a,b in REV: s=s.replace(a,b)
    return s
def sp(t):
    ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' ')); assert ' '.join(ss)==t.replace('\n',' '); return ss
PARTS={'a1':[('p1',10)],'a2':[('p2',5)],'a3':[('p3',6)],'a4':[('p4',7)],'a5':[('p5',9)]}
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
VFILE={'a1':'rbu_a1','a2':'rbu_a2','a3':'rbu_a3','a4':'rbu_a4','a5':'rbu_a5','short':'rbu_s'}
def voice(s): return s
if __name__=='__main__':
    print(len(LONG),len(SHORT))
    for i,l in enumerate(LONG): print(i,l[2])
    for i,s in enumerate(SHORT_D): print('S',i,s)

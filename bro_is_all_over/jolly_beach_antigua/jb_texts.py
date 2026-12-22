import re,sys
import jb_voice as V
REV=[("An-tee-guh","Antigua"),("two outdoor","2 outdoor"),("twenty nine","29"),("two minute","2 minute"),("seven out of ten","7 out of 10"),("more than twelve hundred","more than 1,200"),("eleven in the morning","11 in the morning"),("twelve or older","12 or older")]
def disp(s):
    for a,b in REV: s=s.replace(a,b)
    return s
def sp(t):
    ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' ')); assert ' '.join(ss)==t.replace('\n',' '); return ss
PARTS={'a1':[('p1',4),('p2',3),('p3',3)],'a2':[('p4',4),('p5',3)],'a3':[('p6',4),('p7',3),('p8',3)],'a4':[('p9',3),('p10',5),('p11',2)]}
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
VFILE={'a1':'jb_a1','a2':'jb_a2','a3':'jb_a3','a4':'jb_a4','short':'jb_s'}
def voice(s): return s
if __name__=='__main__': print(len(LONG),len(SHORT))

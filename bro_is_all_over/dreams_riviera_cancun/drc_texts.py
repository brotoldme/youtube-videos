import re,sys
import drc_voice as V
REV=[("four hundred eighty six","486"),("eight point six out of ten","8.6 out of 10"),("one thousand five hundred three","1,503"),("twenty four hours","24 hours"),("three minute walk","3 minute walk"),("fifteen minutes","15 minutes"),("twenty minutes","20 minutes"),("forty minutes","40 minutes")]
def disp(s):
    for a,b in REV: s=s.replace(a,b)
    return s
def sp(t):
    ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' ')); assert ' '.join(ss)==t.replace('\n',' '); return ss
PARTS={'a1':[('p1',5),('p2',6)],'a2':[('p3',8)],'a3':[('p4',7)],'a4':[('p5',6)],'a5':[('p6',4),('p7',6)]}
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
VFILE={'a1':'drcv_a1','a2':'drcv_a2','a3':'drcv_a3','a4':'drcv_a4','a5':'drcv_a5','short':'drcv_s'}
def voice(s): return s
if __name__=='__main__': print(len(LONG),len(SHORT))

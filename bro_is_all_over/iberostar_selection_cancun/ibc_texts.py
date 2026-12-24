import re,sys
import ibc_voice as V
REV=[("four hundred twenty six","426"),("eight point four out of ten","8.4 out of 10"),("one thousand two hundred eighty eight","1,288"),("almost four hundred square feet","almost 400 square feet"),("six hundred twenty four","624"),("nine hundred fifty eight","958"),("one thousand square feet","1,000 square feet"),("almost fifteen hundred","almost 1,500"),("three thousand seven hundred","3,700"),("eighteen hole","18 hole"),("twenty four hours","24 hours"),("twenty four minutes","24 minutes"),("eleven in the morning to eleven at night","11 in the morning to 11 at night"),("seven in the evening","7 in the evening"),("one minute walk","1 minute walk"),("two minutes","2 minutes"),("up to four","up to 4")]
def disp(s):
    for a,b in REV: s=s.replace(a,b)
    return s
def sp(t):
    ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' ')); assert ' '.join(ss)==t.replace('\n',' '); return ss
PARTS={'a1':[('p1',5),('p2',6)],'a2':[('p3',8)],'a3':[('p4',7)],'a4':[('p5',8)],'a5':[('p6',4),('p7',7)]}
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
VFILE={'a1':'iscl_a1','a2':'iscl_a2','a3':'iscl_a3','a4':'iscl_a4','a5':'iscl_a5','short':'iscl_s'}
def voice(s): return s
if __name__=='__main__': print(len(LONG),len(SHORT))

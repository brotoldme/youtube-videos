import re,sys
import se_voice as V
REV=[("Kah-beh-sah deh Toh-roh","Cabeza de Toro"),("six hundred and three","603"),("thirty three","33"),("eight in the morning to six thirty at night","8 in the morning to 6:30 at night"),("eight out of ten","8 out of 10"),("nearly seven thousand","nearly 7,000"),("twenty four","24"),("eleven minute","11 minute"),("three minutes","3 minutes"),("three outdoor","3 outdoor"),("Seven ","7 "),("at three","at 3"),("Bavaro","Bavaro")]
def disp(s):
    for a,b in REV: s=s.replace(a,b)
    return s
def sp(t):
    ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' ')); assert ' '.join(ss)==t.replace('\n',' '); return ss
PARTS={'a1':[('p1',5),('p2',5),('p3',3)],'a2':[('p4',4),('p5',4)],'a3':[('p6',4),('p7',4),('p8',2)],'a4':[('p9',4),('p10',5),('p11',2)]}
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
VFILE={'a1':'a1','a2':'a2','a3':'a3','a4':'a4','short':'s'}
def voice(s): return s
if __name__=='__main__': print(len(LONG),len(SHORT))

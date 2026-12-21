import re,sys
import wa_voice as V
REV=[("Oo-veh-roh Ahl-toh","Uvero Alto"),("Sih-reh-nis Ah-kwah-games","Sirenis Aquagames"),("six hundred and twenty","620"),("eight in the morning to seven at night","8 in the morning to 7 at night"),("eight point eight","8.8"),("nearly seventeen hundred","nearly 1,700"),("twenty four","24"),("forty one","41"),("seven minute","7 minute"),("two outdoor","2 outdoor")]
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

import re,sys
sys.path.insert(0,'/home/claude/work/mp')
import mm_voice as V
REV=[("Ah-reh-nah Gor-dah","Arena Gorda"),("La Ree-nah-shee-ta","La Rinascita"),("Don How-meh","Don Jaume"),("Leh-sahns","L'Essence"),("Kah-feh Es-pan-yol","Café Español"),("Bah-vah-roh","Bávaro"),("twenty-four","24")]
def disp(s):
    for a,b in REV: s=s.replace(a,b)
    return s
def sp(t): 
    ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' ')); assert ' '.join(ss)==t.replace('\n',' '); return ss
PARTS={'a1':[('p1',5),('p2',3),('p3',3)],'a2':[('p4',4),('p5',4),('p6',4),('p7',5)],'a3':[('p8',4),('p9',3),('p10',3),('p11',5),('p12',2)]}
SRC={'a1':V.A,'a2':V.B,'a3':V.C}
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
VFILE={'a1':'a1','a2':'a2','a3':'a3','short':'s'}
def voice(s): return s
if __name__=='__main__': print(len(LONG),len(SHORT));print(SHORT)

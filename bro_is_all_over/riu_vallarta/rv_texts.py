import re,sys
import rv_voice as V
REV=[("Ree-oo","Riu"),("Nah-yah-reet","Nayarit"),("Koo-lee-nah-ree-um","Kulinarium"),("Eel Goo-stoh","Il Gusto"),("Reh-noh-vah","Renova"),("Boo-seh-ree-ahs","Bucerías"),("six hundred seventy-eight","678"),("eight point six","8.6"),("twenty-six","26"),("four thousand","4,000")]
def disp(s):
    for a,b in REV: s=s.replace(a,b)
    return s
def sp(t):
    ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' ')); assert ' '.join(ss)==t.replace('\n',' '); return ss
PARTS={'a1':[('p1',5),('p2',3),('p3',4)],'a2':[('p4',4),('p5',3)],'a3':[('p6',4),('p7',4),('p8',4)],'a4':[('p9',3),('p10',5),('p11',2)]}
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

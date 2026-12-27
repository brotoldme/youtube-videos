import re,sys
import ocp_voice as V
REV=[('four hundred ninety five', '495'), ('five hundred six', '506'), ('eight hundred eighteen', '818'), ('five minute walk', '5 minute walk'), ('three outdoor pools', '3 outdoor pools'), ('six thirty to ten thirty', '6:30 to 10:30'), ('twelve minute', '12 minute'), ('twenty four minutes', '24 minutes'), ('twenty nine minutes', '29 minutes'), ('eight out of ten', '8 out of 10'), ('two thousand six hundred thirty nine', '2,639'), ('eight point four', '8.4'), ('three in the afternoon', '3 in the afternoon')]
def disp(s):
    for a,b in REV: s=s.replace(a,b)
    return s
def sp(t):
    ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' ')); assert ' '.join(ss)==t.replace('\n',' '); return ss
PARTS={'a1': [('p1', 8)], 'a2': [('p2', 9)], 'a3': [('p3', 7)], 'a4': [('p4', 6)], 'a5': [('p5', 8)]}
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
VFILE={'a1': 'ocp_a1', 'a2': 'ocp_a2', 'a3': 'ocp_a3', 'a4': 'ocp_a4', 'a5': 'ocp_a5', 'short': 'ocp_s'}
def voice(s): return s
if __name__=='__main__':
    print(len(LONG),len(SHORT))
    for i,l in enumerate(LONG): print(i,l[2])
    for i,s in enumerate(SHORT_D): print('S',i,s)

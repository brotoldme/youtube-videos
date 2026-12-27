import re,sys
import cbv_voice as V
REV=[('three minute', '3 minute'), ('five restaurants', '5 restaurants'), ('seven to ten thirty', '7 to 10:30'), ('four hundred ninety five', '495'), ('five hundred seventeen', '517'), ('ten percent', '10 percent'), ('eighteen are not', '18 are not'), ('sixteen minute', '16 minute'), ('twenty one minutes', '21 minutes'), ('seven point eight out of ten', '7.8 out of 10'), ('one thousand eight hundred sixty seven', '1,867'), ('eight point two', '8.2'), ('three in the afternoon', '3 in the afternoon')]
def disp(s):
    for a,b in REV: s=s.replace(a,b)
    return s
def sp(t):
    ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' ')); assert ' '.join(ss)==t.replace('\n',' '); return ss
PARTS={'a1': [('p1', 6)], 'a2': [('p2', 8)], 'a3': [('p3', 6)], 'a4': [('p4', 8)], 'a5': [('p5', 9)]}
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
VFILE={'a1': 'cbv_a1', 'a2': 'cbv_a2', 'a3': 'cbv_a3', 'a4': 'cbv_a4', 'a5': 'cbv_a5', 'short': 'cbv_s'}
def voice(s): return s
if __name__=='__main__':
    print(len(LONG),len(SHORT))
    for i,l in enumerate(LONG): print(i,l[2])
    for i,s in enumerate(SHORT_D): print('S',i,s)

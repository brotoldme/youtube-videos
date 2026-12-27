import re,sys
import dnt_voice as V
REV=[('four outdoor pools', '4 outdoor pools'), ('two hot tubs', '2 hot tubs'), ('five restaurants', '5 restaurants'), ('five hundred fifty three', '553'), ('five hundred sixty square', '560 square'), ('nine hundred thirty four', '934'), ('eight treatment', '8 treatment'), ('fifteen minutes', '15 minutes'), ('twenty five minutes', '25 minutes'), ('eight point four out of ten', '8.4 out of 10'), ('one thousand five hundred thirty three', '1,533'), ('three in the afternoon', '3 in the afternoon'), ('age is eighteen', 'age is 18')]
def disp(s):
    for a,b in REV: s=s.replace(a,b)
    return s
def sp(t):
    ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' ')); assert ' '.join(ss)==t.replace('\n',' '); return ss
PARTS={'a1': [('p1', 6)], 'a2': [('p2', 8)], 'a3': [('p3', 5)], 'a4': [('p4', 6)], 'a5': [('p5', 9)]}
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
VFILE={'a1': 'dnt_a1', 'a2': 'dnt_a2', 'a3': 'dnt_a3', 'a4': 'dnt_a4', 'a5': 'dnt_a5b', 'short': 'dnt_s'}
def voice(s): return s
if __name__=='__main__':
    print(len(LONG),len(SHORT))
    for i,l in enumerate(LONG): print(i,l[2])
    for i,s in enumerate(SHORT_D): print('S',i,s)

import re,sys
import bbe_voice as V
REV=[('Six restaurants', '6 restaurants'), ('six restaurants', '6 restaurants'), ('three outdoor pools', '3 outdoor pools'), ('two doubles', '2 doubles'), ('nine hundred seventy nine', '979'), ('four floors', '4 floors'), ('three hundred seventy six', '376'), ('seven hundred square', '700 square'), ('seven minutes', '7 minutes'), ('about nine.', 'about 9.'), ('fifteen minutes', '15 minutes'), ('forty five minutes', '45 minutes'), ('six point eight out of ten', '6.8 out of 10'), ('one thousand two hundred forty four', '1,244'), ('three in the afternoon', '3 in the afternoon'), ('age is eighteen', 'age is 18')]
def disp(s):
    for a,b in REV: s=s.replace(a,b)
    return s
def sp(t):
    ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' ')); assert ' '.join(ss)==t.replace('\n',' '); return ss
PARTS={'a1': [('p1', 12)], 'a2': [('p2', 5)], 'a3': [('p3', 7)], 'a4': [('p4', 6)], 'a5': [('p5', 10)]}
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
VFILE={'a1': 'bbe_a1', 'a2': 'bbe_a2', 'a3': 'bbe_a3', 'a4': 'bbe_a4', 'a5': 'bbe_a5', 'short': 'bbe_s'}
def voice(s): return s
if __name__=='__main__':
    print(len(LONG),len(SHORT))
    for i,l in enumerate(LONG): print(i,l[2])
    for i,s in enumerate(SHORT_D): print('S',i,s)

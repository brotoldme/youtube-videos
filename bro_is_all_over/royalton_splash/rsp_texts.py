import re,sys
import rsp_voice as V
REV=[('five hundred twenty five','525'),('twenty four minutes','24 minutes'),('twenty nine minutes','29 minutes'),('eight minutes on foot','8 minutes on foot'),('eight minute walk','8-minute walk'),('seven minutes','7 minutes'),('seven point four out of ten','7.4 out of 10'),('close to two thousand','close to 2,000'),('eight point two','8.2'),('seven point eight','7.8'),('three in the afternoon','3 in the afternoon'),('three poolside','3 poolside'),('three of them','3 of them'),('seven bars','7 bars'),('six restaurants','6 restaurants'),('eighteen','18'),('four-star','4-star'),('Bavaro','Bávaro')]
def disp(s):
    for a,b in REV: s=s.replace(a,b)
    return s
def sp(t):
    ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' ')); assert ' '.join(ss)==t.replace('\n',' '); return ss
PARTS={'a1': [('p1', 8)], 'a2': [('p2', 8)], 'a3': [('p3', 8)], 'a4': [('p4', 8)], 'a5': [('p5', 6)]}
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
VFILE={'a1': 'rsp_a1', 'a2': 'rsp_a2', 'a3': 'rsp_a3', 'a4': 'rsp_a4', 'a5': 'rsp_a5', 'short': 'rsp_s'}
def voice(s): return s
if __name__=='__main__':
    print(len(LONG),len(SHORT))
    for i,l in enumerate(LONG): print(i,l[2])
    for i,s in enumerate(SHORT_D): print('S',i,s)

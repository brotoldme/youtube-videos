import re,sys
import dtl_voice as V
REV=[('four hundred fifty to five hundred fifty', '450 to 550'), ('six hundred twenty seven', '627'), ('four hundred thirty two', '432'), ('twelve treatment', '12 treatment'), ('nineteen minutes', '19 minutes'), ('forty minutes', '40 minutes'), ('seven point eight out of ten', '7.8 out of 10'), ('eight point six', '8.6'), ('more than one thousand', 'more than 1,000'), ('three in the afternoon', '3 in the afternoon'), ('two outdoor pools', '2 outdoor pools')]
def disp(s):
    for a,b in REV: s=s.replace(a,b)
    return s
def sp(t):
    ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' ')); assert ' '.join(ss)==t.replace('\n',' '); return ss
PARTS={'a1': [('p1', 9)], 'a2': [('p2', 10)], 'a3': [('p3', 7)], 'a4': [('p4', 8)], 'a5': [('p5', 6)]}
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
VFILE={'a1': 'dtl_a1', 'a2': 'dtl_a2', 'a3': 'dtl_a3', 'a4': 'dtl_a4', 'a5': 'dtl_a5', 'short': 'dtl_s2'}
def voice(s): return s
if __name__=='__main__':
    print(len(LONG),len(SHORT))
    for i,l in enumerate(LONG): print(i,l[2])
    for i,s in enumerate(SHORT_D): print('S',i,s)

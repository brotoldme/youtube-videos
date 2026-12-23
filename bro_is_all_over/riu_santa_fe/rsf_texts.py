import re,sys
import rsf_voice as V
REV=[("one thousand one hundred ninety","1,190"),("Ten pools","10 pools"),("ten outdoor pools","10 outdoor pools"),("Five swim up bars and five poolside bars","5 swim up bars and 5 poolside bars"),("six restaurants and ten bars","6 restaurants and 10 bars"),("ten bars","10 bars"),("Six restaurants","6 restaurants"),("five swim up","5 swim up"),("two hundred eighty","280"),("three hundred twelve","312"),("seven hundred fifty three","753"),("eight point six out of ten","8.6 out of 10"),("nine thousand one hundred thirteen","9,113"),("five to nine minute","5 to 9 minute"),("three to four minute","3 to 4 minute"),("thirty six to thirty eight","36 to 38"),("three in the afternoon to eleven thirty at night","3 in the afternoon to 11:30 at night"),("eighteen","18"),("ten pools","10 pools"),("sleeps four","sleeps 4")]
def disp(s):
    for a,b in REV: s=s.replace(a,b)
    return s
def sp(t):
    ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' ')); assert ' '.join(ss)==t.replace('\n',' '); return ss
PARTS={'a1':[('p1',4),('p2',3),('p3',2)],'a2':[('p4',4),('p5',2)],'a3':[('p6',4),('p7',3),('p8',2)],'a4':[('p9',3),('p10',5),('p11',1)]}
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
VFILE={'a1':'rsf_a1','a2':'rsf_a2','a3':'rsf_a3','a4':'rsf_a4','short':'rsf_s'}
def voice(s): return s
if __name__=='__main__': print(len(LONG),len(SHORT))

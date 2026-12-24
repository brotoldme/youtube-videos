import re,sys
import cmp_voice as V
REV=[("Pah-rah-ee-soh","Paraíso"),("four hundred square feet","400 square feet"),("fifteen hundred","1,500"),("eight point four","8.4"),("eight point eight","8.8"),("one thousand two hundred eighty eight","1,288"),("twenty four hours","24 hours"),("twenty four minutes","24 minutes"),("thirty four minutes","34 minutes"),("nine minute","9 minute"),("one minute","1 minute"),("two minutes","2 minutes"),("up to four","up to 4"),("four diamond","four diamond"),("fourteen room","14 room"),("Seven slides","7 slides"),("seven slides","7 slides"),("Ten bars","10 bars"),("Cancún Hotel Zone","Cancún Hotel Zone"),("Wi-Fi","Wi-Fi"),("out of ten","out of 10")]
def disp(s):
    for a,b in REV: s=s.replace(a,b)
    return s
def sp(t):
    ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' ')); assert ' '.join(ss)==t.replace('\n',' '); return ss
SRC={'a1':V.A,'a2':V.B,'a3':V.C,'a4':V.D}
LONG=[]
for k,t in SRC.items():
    for s in sp(t): LONG.append((k,s,disp(s)))
SHORT=sp(V.S);SHORT_D=[disp(s) for s in SHORT]
CALLS={k:(k,) for k in SRC}
VFILE={'a1':'cmpv_a1','a2':'cmpv_a2','a3':'cmpv_a3','a4':'cmpv_a4','short':'cmpv_s'}
def voice(s): return s
if __name__=='__main__':
    for i,l in enumerate(LONG): print(i,l[0],l[2])
    print(len(LONG),len(SHORT))

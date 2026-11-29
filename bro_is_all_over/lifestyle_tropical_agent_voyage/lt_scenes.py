from texts2 import LONG as _L, SHORT as _S
PART_OF=[p[0] for p in _L]
L=[([i],p[3],p[4],p[5]) for i,p in enumerate(_L)]
S=[([i],s[1],s[2],s[3]) for i,s in enumerate(_S)]

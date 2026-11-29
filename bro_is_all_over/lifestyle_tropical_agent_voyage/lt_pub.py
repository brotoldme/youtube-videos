import json,re,textwrap
from texts2 import LONG,SHORT
sg=json.load(open('segs.json'))
def ts(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60;return ('%02d:%02d:%06.3f'%(h,m,s)).replace('.',',')
def units(s):
    u=[x.strip() for x in re.findall(r'[^.,?!;:]+[.,?!;:]?',s) if x.strip()];out=[]
    for x in u:
        if out and len(x)<14 and len(out[-1])+len(x)+1<=74: out[-1]+=' '+x
        else: out.append(x)
    if len(out)>1 and len(out[0])<14 and len(out[0])+len(out[1])+1<=74: out[1]=out[0]+' '+out[1];out=out[1:]
    return out
def cues(phr,segs):
    cum=[0]
    for a,b,_,_ in segs: cum.append(cum[-1]+b-a)
    out=[]
    for i,s in enumerate(phr):
        a=cum[i]+0.03;sp=segs[i][3]-segs[i][2];b=cum[i]+0.03+sp+0.05
        chunks=[]
        for u in units(s):
            while len(u)>74:
                k=u.rfind(' ',0,74);chunks.append(u[:k]);u=u[k+1:]
            chunks.append(u)
        m=[]
        for c in chunks:
            if m and (len(c)<14 or len(m[-1])<14) and len(m[-1])+len(c)+1<=74: m[-1]+=' '+c
            else: m.append(c)
        tot=sum(len(c) for c in m);t=a
        for c in m:
            dd=(b-a)*len(c)/tot;out.append((t,t+dd-0.03,'\n'.join(textwrap.wrap(c,40,break_on_hyphens=False))));t+=dd
    return out
def write(cs,f): open(f,'w').write('\n'.join('%d\n%s --> %s\n%s\n'%(i+1,ts(a),ts(b),t) for i,(a,b,t) in enumerate(cs)))
disp=[(p[2] or p[1]) for p in LONG]
write(cues(disp,sg['long']),'lt_agent_voyage_long.srt');write(cues([x[0] for x in SHORT],sg['short']),'lt_agent_voyage_short.srt')
tags=["Lifestyle Tropical","Lifestyle Tropical review","Puerto Plata all inclusive","Puerto Plata resort","Puerto Plata hotels","Cofresi Beach","Dominican Republic resort","all inclusive resort review","affordable all inclusive","budget all inclusive","cheap all inclusive resort","Lifestyle Holidays","Dominican Republic vacation","resort tour","beach resort","travel agent","Bro Is All Over"]
n=sum(len(t)+(2 if ' ' in t else 0) for t in tags)+len(tags)-1
print('tags',len(tags),n,max(map(len,tags)))
open('tags.txt','w').write(','.join(tags))
LINK='https://expedia.com/affiliates/puerto-plata-hotels-lifestyle-tropical-beach-resort-spa-all-inclusive.tUPgMJq'
long_t="Lifestyle Tropical: A Beach Club and a Live Stage Show on a Budget? | Bro Is All Over"
short_t="Lifestyle Tropical: A Beach Club, a Swim-Up Bar and 11 Pools on a Budget? #shorts"
print(len(long_t),len(short_t))
CH=open("chapters.txt").read()
dl=f"""Lifestyle Tropical Beach Resort & Spa is an affordable all-inclusive near Puerto Plata, Dominican Republic. In this review: the beach club with white cabanas, a live stage show, 11 outdoor pools, the restaurants, things to do, the rooms, the location, a few honest tips and my score.

Check prices and book the Lifestyle Tropical Beach Resort & Spa on Expedia: {LINK}

{CH}

#LifestyleTropical #PuertoPlata #AllInclusive"""
ds=f"""Lifestyle Tropical Beach Resort & Spa, an affordable all-inclusive near Puerto Plata: a beach club on the sand, a live stage show, 11 outdoor pools and a buffet.

Check prices and book the Lifestyle Tropical Beach Resort & Spa on Expedia: {LINK}

#shorts #LifestyleTropical #PuertoPlata #AllInclusive"""
open('desc_long.txt','w').write(dl);open('desc_short.txt','w').write(ds)
json.dump(dict(long_title=long_t,short_title=short_t,tags=tags,link=LINK),open('pub.json','w'),indent=1)

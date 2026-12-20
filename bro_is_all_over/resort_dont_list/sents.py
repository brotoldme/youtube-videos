import re,json
T={'a':"The first day at an all-inclusive is when most people make their biggest mistake. Here are five things not to do at a resort. And the last one is the one almost everybody does. Don't sit in the front row of the evening show. The entertainment team loves to pick volunteers, and they pick from the front. One minute you're relaxing with a drink, the next you're on stage, dancing in front of the whole resort. Don't bring your phone to the swim-up bar. Wet hands, a cocktail in the other hand, and splash. It's in the pool. If it happens, many people reach for the bag of rice trick, but that's a myth. Turn it off, dry it, and keep it far from the water next time.",
'b':"Don't leave the Do Not Disturb sign on your door all day. At many hotels, if the sign stays up for about a day, staff are allowed to check on you, and they may open the door. Policies vary, so take it off before you leave, or tell the front desk. Don't touch the tree with the red X. Or a red ring, a red band, or a warning sign. Across the Caribbean, Florida, Mexico and Central America, it can be the manchineel tree. Every part of it is toxic. Rainwater dripping from its leaves can blister your skin, and its fruit looks like a small apple, nicknamed the beach apple. It's been called the most dangerous tree in the world. So don't pick it, don't taste it, and don't shelter under it in the rain. Don't drink too much on arrival. Free drinks, strong sun, a hot day, and a long trip behind you. Alcohol makes you lose water, so the first afternoon is when it hits hardest. Drink a glass of water between cocktails, stay in the shade, and eat something. The first day should be the start of your vacation, not the end of it. Which one would have caught you? Tell me in the comments."}
out=[];off=0
for k in 'ab':
    ts=open(f'voice/dl_{k}_1220.txt').read().strip().split('|')
    st=[float(v) for v in ts[0].split(',')];en=[float(v) for v in ts[1].split(',')] if len(ts)>1 else st
    t=T[k];print(k,len(t),len(st))
    pos=0
    for s in re.split(r'(?<=[.?!])\s+',t):
        i=t.index(s,pos);pos=i+len(s)
        out.append((k,s,st[i]+off,en[min(i+len(s)-1,len(en)-1)]+off))
    off+=0
for o in out: print(o[0],round(o[2],2),round(o[3],2),o[1][:60])
json.dump(out,open('sents.json','w'))

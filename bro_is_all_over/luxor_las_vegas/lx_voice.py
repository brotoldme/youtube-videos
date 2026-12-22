# Luxor Las Vegas
A="""Sleep inside a giant pyramid in the middle of Las Vegas. This is Luxor. I'll show you the pool, the food, the rooms and the area. Stay to the end for what guests say and a few tips.
Let's start with the pyramid itself. Luxor has four thousand three hundred ninety seven rooms, in the pyramid and in the tower. The casino covers one hundred twenty thousand square feet, with one thousand one hundred slot machines and sixty two gaming tables.
Outside, there is a seasonal outdoor pool with sun loungers, and the pyramid rises right behind it. Cabanas are available for a fee, and two hot tubs and a poolside bar keep you relaxed."""
B="""Time to eat. Luxor has ten restaurants, two coffee shops and four bars and lounges on site. Try Tender for steak, or Diablo's Cantina for Mexican food. Aurora is the spot for a drink, and there is a snack bar and deli too.
Cooked to order breakfast is served from seven to eleven in the morning, for a fee. After a long day, watch the game at the sportsbook, or head to the HyperX Arena for gaming events."""
C="""Now, where will you sleep? Pick a pyramid room, with sloping windows, or a tower room with city views. A Pyramid King Room is four hundred twenty square feet, and a Tower Premier King is four hundred fifty two. The Tower One Bedroom Suite is seven hundred eighty square feet and sleeps three.
Every room has premium bedding, air conditioning, a safe and a fifty inch flat screen TV. Housekeeping comes every day. Guests say the rooms are clean and quiet.
To relax, try the full service spa, or work out at the twenty four hour gym. Luxor is close to Allegiant Stadium and Michelob Ultra Arena, and the front desk is open twenty four hours."""
D="""What do guests say? They give it seven point eight out of ten, from more than forty two thousand ratings. Guests praise the breakfast, the helpful staff and the location.
A few tips before you go. The outdoor pool is seasonal, so check before you travel. Parking costs extra, twenty dollars for self parking and forty for valet, per day. Check in is at three in the afternoon, check out is before eleven in the morning, and you must be twenty one to check in.
Choose Luxor if you want an iconic Las Vegas stay, with a casino, ten restaurants and a pool in one place. The link is in the description."""
S="""Sleep inside a giant pyramid in Las Vegas. This is Luxor. Ten restaurants, a casino with one thousand one hundred slot machines, and a pool with the pyramid right behind it. Guests give it seven point eight out of ten. See the full tour on my channel."""
if __name__=="__main__":
    import re
    tot=0
    for n,t in [('a1',A),('a2',B),('a3',C),('a4',D),('s',S)]:
        ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' '));print(n,len(t),len(t.split()),len(ss));tot+=len(t)
        for w in ['expedia','listing','lists','according','online','review','honest','official','source','couldn']:
            if re.search(w,t,re.I): print('WORD',w)
    print('TOTAL chars',tot)

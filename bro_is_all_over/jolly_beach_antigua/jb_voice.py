# Jolly Beach Antigua
A="""A swim-up bar, a white sand beach, and turquoise water, all in one An-tee-guh resort. This is Jolly Beach An-tee-guh, an all-inclusive resort right on the beach in Jolly Harbour. I'll show you the pools, the beach, the food, the rooms and the area. Stay to the end for what guests say and a few tips.
The water comes first. There are two outdoor pools, with sun loungers and umbrellas all around. A swim-up bar and a poolside bar keep the drinks close.
Then head to the sand. The beach is wide and white, with umbrellas, sun loungers and volleyball. Snorkeling, kayaking and paddleboarding are part of the fun."""
B="""All that swimming builds an appetite. Breakfast, lunch and dinner are all part of the plan. Try Coconut Grill, the Palms Restaurant or Pizza Factory. The Coffee Shop keeps the espresso coming between meals.
When the sun goes down, the pace stays easy. Grab a drink at the pool bar, or play a game of billiards in the lounge. A stroll through the gardens is a nice way to end the day."""
C="""Now, where will you sleep? Rooms have a furnished balcony or patio, air conditioning and a ceiling fan. Choose from one king bed, two queen beds or two twin beds, and some rooms have an ocean view. Housekeeping comes every day.
To unwind, visit the Island Spa for a massage, a facial or a body treatment. There's also a gym, two tennis courts and basketball. Self parking is free, and there's free Wi-Fi in the public areas.
The resort sits in Jolly Harbour, with Valley Church Beach a two minute drive away. Jolly Harbour is close, with a supermarket and restaurants, and guests say taxis are easy to find. The airport is about twenty nine minutes away by car."""
D="""What do guests make of it all? They give it seven out of ten, from more than twelve hundred ratings. Guests praise the beautiful beach, the friendly staff and the pool.
A few tips before you go. Guests say the rooms are older, so keep it simple and let the beach do the work. Cash isn't accepted, so bring a card and a government ID. Check out is before eleven in the morning, and guests must be twelve or older. Some fees are paid at the property, so check the details before you book.
Choose it if you want a beautiful beach, an easygoing pace and a swim-up bar. The link is in the description."""
S="""A swim-up bar, a white sand beach, and turquoise water, all in one An-tee-guh resort. This is Jolly Beach An-tee-guh, an all-inclusive resort in Jolly Harbour. Two outdoor pools, a swim-up bar and a poolside bar keep the drinks close. Snorkeling, kayaking and paddleboarding are part of the fun. Guests praise the beach, the friendly staff and the pool. The airport is about twenty nine minutes away. See the full tour on my channel."""
if __name__=="__main__":
    import re
    tot=0
    for n,t in [('a1',A),('a2',B),('a3',C),('a4',D),('s',S)]:
        ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' '));print(n,len(t),len(t.split()),len(ss));tot+=len(t)
        for w in ['expedia','listing','lists','says','according','online','review','honest','official','source','couldn']:
            if re.search(w,t,re.I): print('WORD',w)
    print('TOTAL chars',tot)

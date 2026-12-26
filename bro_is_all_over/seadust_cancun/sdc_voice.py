# Seadust Cancun
A="""A pirate ship water park, a lazy river, and nine restaurants, right on a Cancun beach. This is Seadust Cancun, a resort in the Hotel Zone. I'll show you the water park, the pools, the food, the rooms and the area. Stay to the end for what guests say and a few tips.
First up, the water park. Access is free for guests, with colorful waterslides, a castle tower and a pirate ship to splash around, plus a lazy river to float along.
Just beyond the slides, the beach awaits. The resort sits on a white sand beach, with loungers, umbrellas and towels. There are three outdoor pools, a swim up bar and a beach bar."""
B="""Hungry? The resort has nine restaurants. Food Gallery is the main buffet, a market style hall with seven interactive stations. Florencia serves wood fired pizza and Tuscan classics, and Samurai is the Japanese restaurant, from sushi to teppanyaki. El Maguey brings regional Mexican flavors, and Lighthouse serves Mediterranean seafood with ocean views. Manhattan is a New York style deli, and Big Ben is the steakhouse, the one with an extra cost.
Meals, snacks and drinks are all included, even the minibar in your room, and tips are included too. Caffettino is the spot for barista coffee."""
C="""As evening falls, the stage lights come on. The resort has live shows and entertainment, and there are nine bars and lounges. Club Caribe is the adults only lounge, with sunsets over the lagoon.
After a full day, your room is the retreat. There are five hundred two rooms, and every one has air conditioning, a balcony, a safe, free bottled water and a free stocked minibar. Some suites add a hot tub on the balcony. The Family Suite has a king bed plus three single beds, and sleeps up to five."""
D="""Looking for more to do? Play mini golf, tennis or volleyball, try a zipline, or join a fitness or yoga class at the gym. The spa offers massage, aromatherapy and reflexology, and there is a sauna and a steam room.
Outside the resort, the Hotel Zone is close. La Isla Shopping Mall is about a twelve minute walk, and the beaches of the Hotel Zone are five minutes away on foot. The airport is less than half an hour by car. Parking is free."""
E="""Here is what guests think. They give it seven point four out of ten, from three thousand three hundred ten reviews. Guests praise the family friendly amenities, the dining options and the beach.
Last, some practical tips. Check in starts at three in the afternoon, and check out is before noon. The minimum check in age is eighteen. Cabanas by the pool cost extra, and so does the steakhouse.
Choose Seadust Cancun if you want a water park, a beach and plenty of dining in the Hotel Zone, and find the link in the description."""
S="""A free water park, a lazy river and a white sand beach. This is Seadust Cancun, in the Hotel Zone. Splash down a pirate ship slide, then float along the lazy river. Nine restaurants, three pools, mini golf and a spa, all inclusive. Guests give it seven point four out of ten. See the full tour on my channel."""
if __name__=="__main__":
    import re
    tot=0;wc=0
    for n,t in [('a1',A),('a2',B),('a3',C),('a4',D),('a5',E),('s',S)]:
        ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' '));print(n,len(t),len(t.split()),len(ss));tot+=len(t);wc+=len(t.split())
        for w in ['expedia','listing','lists','according','online','honest','official','source','couldn','review ']:
            if re.search(w,t,re.I): print('WORD',w)
    print('TOTAL chars',tot,'words',wc)

# Flamingo Cancun
A="""A beachfront all-inclusive in the Cancun Hotel Zone, with beach cabanas, a swim-up bar, and a rooftop terrace. This is Flamingo Cancun. I'll show you the pools, the beach, the food, the rooms and the area. Stay to the end for what guests say and a few tips.
Let's start at the pool. There are two outdoor pools, with sun loungers and umbrellas, and a lifeguard on site. A swim-up bar and a poolside bar keep the drinks close.
Then walk down to the beach. The sand is white, and beach towels are provided. Guests give the beach top marks."""
B="""Time to eat. There are four restaurants and bars on site, with breakfast, brunch, lunch, dinner and pizza. Try Al-ba-tross, La Fwen-tay or Don Roberto's Bar and Pizza. Snack Bar Las Palmas and a coffee shop keep you going between meals.
After dark, the pace is easy. Enjoy a drink at the poolside bar, or up on the rooftop terrace. A garden and a library make quiet spots to unwind."""
C="""Now, where will you sleep? All two hundred fifty five rooms have air conditioning, a safe and free Wi-Fi, plus a free stocked minibar. Bathrooms come with a deep soaking tub, and housekeeping comes every day. Guests say the rooms are clean.
To relax, try the spa for a massage. Self parking is free, and beach towels are included. The front desk is open twenty four hours.
Here's where it sits. The resort is in the Cancun Hotel Zone, right on the beach. La Isla Shopping Mall is an eleven minute walk away, and the airport is about twenty eight minutes by car."""
D="""What do guests say? They give it seven point two out of ten, from more than one thousand ratings. Guests praise the beach, the friendly staff and the clean rooms.
A few tips before you go. Guests say it is quiet, so don't expect lots of entertainment. Some say the rooms are a little outdated, so let the beach do the work. Cash isn't accepted, so bring a card and a government ID. Check in is at three in the afternoon, and check out is before eleven in the morning.
Choose it if you want an easygoing beach stay in the Hotel Zone. The link is in the description."""
S="""A beachfront all-inclusive in the Cancun Hotel Zone, with beach cabanas, a swim-up bar, and a rooftop terrace. This is Flamingo Cancun. Two outdoor pools and a poolside bar keep the drinks close. Guests praise the beach, the friendly staff and the clean rooms. La Isla Shopping Mall is an eleven minute walk away. See the full tour on my channel."""
if __name__=="__main__":
    import re
    tot=0
    for n,t in [('a1',A),('a2',B),('a3',C),('a4',D),('s',S)]:
        ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' '));print(n,len(t),len(t.split()),len(ss));tot+=len(t)
        for w in ['expedia','listing','lists','according','online','review','honest','official','source','couldn']:
            if re.search(w,t,re.I): print('WORD',w)
    print('TOTAL chars',tot)

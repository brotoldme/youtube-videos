MJ="Moo-heh-res"
A=f"""Twelve pools, a Mayan-themed water park, and a butler for every suite, all included. That's Majestic Mirage Costa {MJ}, an all-suite resort that opened in December twenty twenty-five, just north of Cancún. Is it the one for you? I'll show you the pools, the food, the suites, and the location. Stay to the end for what guests say.
Let's start in the water. There are twelve pools, with six swim-up bars and five built-in jacuzzis. The Mayan Mystique Water Park has a lazy river and water slides, and access is included.
After a morning of splashing, the beach is the next stop. It's white sand, with Bali beds, loungers, and towel service. You can also try parasailing and volleyball."""
B="""After all that water, it's time to eat. There are nine places to dine, and they are all part of your stay. Seven are à la carte. The Marketplace is an international buffet with live cooking stations. La Ree-nah-shee-ta serves Italian, and Kabuki does teppanyaki and sushi. Don How-meh is an Argentinian steakhouse, Fonda Santa Monica serves Mexican, and Masala brings Indian flavors. The breakfast buffet is included every morning, and room service runs twenty-four hours.
When the sun goes down, the resort changes pace. There are eleven bars, and three of them are adults only. The theater has live shows at night. Legends Sports Lounge has big screens and two bowling lanes.
Now for the place you'll sleep. All six hundred and five rooms are suites, and they start at a thousand square feet. Each one comes with a Nespresso machine, a stocked minibar, and your own butler. Some suites have a private plunge pool."""
C=f"""Let's see where it sits on the map. The resort is in Costa {MJ}, north of Cancún, on a private beach. Playa {MJ} Golf Club is a three minute drive, and the airport is about fifty minutes by car. Moo-heh-res Beach is seven minutes away, and El Meco is eleven.
So what do guests say? They give it nine out of ten, from more than six hundred and eighty ratings. Guests mention the friendly staff, the food, the clean rooms, and their butlers by name.
A few tips to make it even better. Spa treatments need a reservation, so book yours before you arrive. If you have dietary needs, remind your butler when you order room service. And plan about fifty minutes for the ride from the airport. Check-in is at three in the afternoon, and check-out is at noon.
Choose it if you want a suite with a butler, a water park included, and plenty of places to eat. The link is in the description."""
S=f"""Every suite here comes with its own butler. This is Majestic Mirage Costa {MJ}, near Cancún. Suites start at a thousand square feet, and some have a private plunge pool. Each suite has a Nespresso machine and a stocked minibar. Step outside, and a Mayan-themed water park with a lazy river is included. There are twelve pools, nine restaurants, and eleven bars. The restaurants include teppanyaki, Italian, and an Argentinian steakhouse. The beach is white sand, with Bali beds. Guests give it nine out of ten. See the full tour on the channel."""
if __name__=="__main__":
    import re
    for n,t in [('a1',A),('a2',B),('a3',C),('s',S)]:
        ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' '));print(n,len(t),len(t.split()),len(ss))
        for w in ['expedia','listing','lists','says','according','online','review','honest']:
            if re.search(w,t,re.I): print('WORD',w)
    print(sum(len(t) for t in (A,B,C,S)))

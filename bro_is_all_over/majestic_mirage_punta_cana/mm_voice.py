RS={"Rinascita":"La Ree-nah-shee-ta","Jaume":"Don How-meh","Essence":"Leh-sahns","Español":"Kah-feh Es-pan-yol","Bávaro":"Bah-vah-roh","Arena Gorda":"Ah-reh-nah Gor-dah"}
A="""A jacuzzi on your terrace, a pool outside your door, and a butler on call. This is Majestic Mirage Punta Cana, an all-suite, all-inclusive resort in the Dominican Republic. Is it the one for you? I'll show you the pools, the beach, the food, the suites, and the location. Stay to the end for what guests say and a few tips.
Let's start in the water. The resort has twelve pools, five of them with built-in whirlpools, and four swim-up bars. Cabanas are free, so you can claim a shady spot by the water.
After a morning of splashing, the beach is next. Ah-reh-nah Gor-dah Beach is where the resort sits, and beach beds are complimentary. Kayaks, catamarans, windsurfing, snorkeling, and boogie boards are free, too."""
B="""After all that water, it's time to eat. There's a restaurant for every mood. The Marketplace is the international buffet. Kabuki serves sushi and teppanyaki, and La Ree-nah-shee-ta is Italian.
Don How-meh is an Argentinian steakhouse. Leh-sahns is a gourmet restaurant for adults, and Seaside serves international and seafood dishes with an ocean view. Draft Sports Bar brings American classics, and Kah-feh Es-pan-yol is the spot for coffee. Breakfast buffet is included, and room service runs twenty-four hours.
When the sun goes down, the resort changes pace. The theater hosts a show every night, and there is live music. There's a nightclub, plus a casino if you want to try your luck. The bars are spread across the resort, from the lobby to the pool and the beach.
Now for the place you'll sleep. There are five hundred and ten suites, and each one comes with a balcony, an espresso maker, and free minibar items. Suites with a jacuzzi are a highlight, and the Sky View Suite has a rooftop jacuzzi outdoors. Mirage Club is the adults-only side, and the Family Club welcomes all ages. Butler service and twenty-four hour room service come with the suites."""
C="""There's plenty to do between meals. You'll find a gym with Pilates and yoga, and the Blossom Spa. Tennis, basketball, beach volleyball, and pickleball are all on site. Hard Rock Golf Club is an eight minute walk away.
Let's check the map. The resort is in Bah-vah-roh, on Ah-reh-nah Gor-dah Beach, and the airport is a twenty-four minute drive. Cana Bay Golf Club is six minutes away by car, and Punta Blanca is seven.
So what do guests say? They give it nine point two out of ten, from more than six thousand six hundred ratings. Guests mention the friendly staff, the entertainment team, the beach, and the clean rooms.
A few tips to make it even better. Pools are open from eight to six, so plan your swim time. The spa and the casino are paid extras, so budget for them. Guest opinions on the food are mixed, so try a few different restaurants. Check-in is at three in the afternoon, and check-out is at noon.
Choose it if you want a suite with a jacuzzi, a butler, and a beach on your doorstep. The link is in the description."""
S="""Some suites here have a jacuzzi on the roof. This is Majestic Mirage Punta Cana, in the Dominican Republic. Every stay includes butler service and twenty-four hour room service. Outside, twelve pools wait, with four swim-up bars. Five of them have built-in whirlpools. Ah-reh-nah Gor-dah Beach is the resort's beach, and beach beds are free. Eat Italian, Argentinian steak, or sushi and teppanyaki. At night there's a show at the theater, and a nightclub. Guests give it nine point two out of ten. See the full tour on my channel."""
if __name__=="__main__":
    import re
    for n,t in [('a1',A),('a2',B),('a3',C),('s',S)]:
        ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' '));print(n,len(t),len(t.split()),len(ss))
        for w in ['expedia','listing','lists','says','according','online','review','honest']:
            if re.search(w,t,re.I): print('WORD',w)
    print(sum(len(t) for t in (A,B,C,S)))

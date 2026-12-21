# Wyndham Alltra Punta Cana
A="""A pool wrapped around a palm tree island, a lazy river, and a swim-up bar, right on a palm lined Punta Cana beach. This is Wyndham Alltra Punta Cana, an upscale all-inclusive resort in the Dominican Republic. It sits in Oo-veh-roh Ahl-toh, on the beach, close to a water park. I'll show you the pools, the beach, the food, the nights and the rooms. Stay to the end for what guests say and a few tips.
The water comes first. There are two outdoor pools, plus a lazy river and a waterslide. Guests also get free access to the Sih-reh-nis Ah-kwah-games water park, a short drive away. A swim-up bar keeps the drinks close, and pool access runs from eight in the morning to seven at night. Some rooms even open straight onto the pool, so you can walk out and swim.
Then head to the sand. The beach is lined with palm trees, with sun loungers and beach towels ready for you. Snorkeling and kayaking are part of the activities."""
B="""All that swimming builds an appetite. A free breakfast buffet starts the day. Then try the restaurants, with seafood and local cuisine on the menu. A coffee shop keeps the espresso coming between meals.
When the sun goes down, the evening entertainment begins. Shows light up the stage, and there are several bars and lounges to choose from. There's even a sports bar if you want to catch a game. Every room has a free stocked minibar, so a cold drink is never far."""
C="""Now, where will you sleep? There are six hundred and twenty rooms, each with a furnished balcony or patio. Every room has a separate sitting area, a stocked minibar and twenty four hour room service. Pick a tropical view, or a pool walk out room.
To unwind, the spa offers a Turkish bath, deep tissue massage and reflexology. Spa visits need a reservation. There's also a gym, and water sports gear for snorkeling and kayaking. Parking is free, with both self parking and valet.
The resort sits in Oo-veh-roh Ahl-toh, and the Sih-reh-nis Ah-kwah-games water park is a seven minute drive. The Punta Cana airport is about forty one minutes away by car."""
D="""What do guests make of it all? They give it eight point eight out of ten, from nearly seventeen hundred ratings. Guests praise the friendly staff, the clean rooms and the pool. Many also love the beach and the swim up bar.
A few tips before you go. Book spa treatments ahead, since reservations are required. Bring a government ID and a card, because cash isn't accepted. Plan for the forty one minute ride from the airport. Some guests find the food a little limited in variety, so try each restaurant.
Choose it if you want a lazy river, a swim-up bar and a beach in one place. The link is in the description."""
S="""A pool wrapped around a palm tree island, a lazy river, and a swim-up bar, right on a palm lined Punta Cana beach. This is Wyndham Alltra Punta Cana, in the Dominican Republic. Guests get free access to a nearby water park, plus a waterslide. A swim-up bar keeps the drinks close. Restaurants, shows and a gym fill the day. Guests give it eight point eight out of ten. The airport is about forty one minutes away. See the full tour on my channel."""
if __name__=="__main__":
    import re
    tot=0
    for n,t in [('a1',A),('a2',B),('a3',C),('a4',D),('s',S)]:
        ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' '));print(n,len(t),len(t.split()),len(ss));tot+=len(t)
        for w in ['expedia','listing','lists','says','according','online','review','honest','official','source','couldn']:
            if re.search(w,t,re.I): print('WORD',w)
    print('TOTAL chars',tot)

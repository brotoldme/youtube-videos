# Sunscape Coco Punta Cana - textes de voix ; affichage via REV
A="""Fire dancers on the beach, a free water park, and more than a dozen places to eat. All in one resort in Punta Cana. This is Sunscape Coco Punta Cana, a four star all-inclusive in the Dominican Republic. It sits at Kah-beh-sah deh Toh-roh, with the beach and the Bavaro lagoon close by. I'll show you the pools, the beach, the food, the nights and the rooms. Stay to the end for what guests say and a few tips.
The water park comes first, and entry is free. Waterslides drop into a pool beside the main buildings. Seven outdoor pools are spread through the gardens, with sun loungers and umbrellas. A swim-up bar keeps the drinks close, and pool access runs from nine in the morning to seven at night.
Then walk to the sand, where three beach bars serve you right on the beach. Palm trees and palapas line the shore. Beach volleyball and water sports are part of the daily activities."""
B="""All that splashing builds an appetite. A free breakfast buffet starts the day, and the main buffet serves lunch and dinner. More than a dozen restaurants share the property, including Chopsticks, Da Mario, Tee-eh-rah and Tiki Tako. There's also a grill, a pizzeria and a cafe for quick bites.
When the sun goes down, the show begins. Fire dancers light up the sand, and a stage hosts evening entertainment. Three beach bars and a poolside bar keep the night going, and there's a nightclub for dancing. A casino is on site too."""
C="""Now, where will you sleep? There are one thousand ninety-one rooms, with twenty-eight room types listed. Every room has a balcony or patio, free Wi-Fi, a safe, free bottled water, and a minibar stocked with some free items. Pick a tropical view, a pool view, or step up to a suite, including oceanfront ones.
To unwind, Sunscape Spa offers aromatherapy, hot stone massages and body treatments. Spa visits need a reservation, and guests under eighteen aren't allowed. There's a gym with fitness and yoga classes, plus an outdoor tennis court and basketball. Parking is free if you're driving, and an electric car charging station is on site.
Here's where it sits, at Kah-beh-sah deh Toh-roh, with the Bavaro lagoon one minute away on foot. The Punta Cana airport is about nineteen minutes away by car."""
D="""What do guests make of it all? They give it eight point two out of ten, from more than sixteen hundred ratings. Guests praise the friendly staff, the clean rooms and the long list of activities. Plenty of them stay a full week, and say there's always something to do.
A few tips before you go. The a la carte restaurants are booked through the resort's app, so reserve early. Bring a government ID and a card at check-in. Check-in is at three, and check-out is at noon. A few guests find the food hit and miss, so try several different restaurants.
Choose it if you want fire shows, a water park and a long list of restaurants in one place. The link is in the description."""
S="""Fire dancers on the beach and a free water park, in one Punta Cana resort. This is Sunscape Coco Punta Cana, in the Dominican Republic. Waterslides drop into the pool, and entry is free. Three beach bars serve you right on the sand. More than a dozen restaurants, and a nightclub when the sun goes down. Guests rate it eight point two out of ten. The airport is about nineteen minutes away. See the full tour on my channel."""
if __name__=="__main__":
    import re
    tot=0
    for n,t in [('a1',A),('a2',B),('a3',C),('a4',D),('s',S)]:
        ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' '));print(n,len(t),len(t.split()),len(ss));tot+=len(t)
        for w in ['expedia','listing','lists','says','according','online','review','honest','official','source','couldn']:
            if re.search(w,t,re.I): print('WORD',w)
    print('TOTAL chars',tot)

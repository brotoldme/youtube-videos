# Riu Bambu Punta Cana
A="""Six water slides, swim up bars and a white sand beach, all at one Punta Cana resort. This is Riu Bambu, on Arena Gorda Beach. I'll show you the water park, the pools, the food, the nightlife, the rooms and the area. Stay to the end for what guests say and a few tips.
Start with the splash. Splash Water World is free for guests and a short walk from the resort, with six slides, from the open body slide to the Kamikaze and the Aquaracer. The slides open six days a week.
Between rides, the pools wait. There are five outdoor pools, two of them with swim up bars, plus a hot tub and poolside bars close by. The beach is just beyond, with sun loungers and towels, and you can try boating or scuba diving."""
B="""Slides work up an appetite. The main restaurant is a buffet with live cooking stations, and breakfast is served from seven to ten every day. For dinner, the themed restaurants take you around the world. San Angelo serves Italian, Hibachi is the Asian restaurant, Palm Beach is the steakhouse, and Olé brings Spanish flavors.
Meals, snacks and drinks are included, all day and all night, with bars and lounges to choose from."""
C="""After dinner, the party begins. RIU Party is the signature event, with dancers, stilt walkers and a DJ, several nights a week for adults, and the resort has live shows and a nightclub too.
Come bedtime, a comfortable room awaits. The resort has about one thousand rooms, in low rise buildings of one or two floors. Rooms have a balcony, a minibar, a liquor dispenser, a safe and free WiFi. Deluxe rooms offer a king bed or two doubles, and family rooms add a sofa bed."""
D="""Want a slower pace? Try the spa. Renova Spa has three treatment rooms, including rooms for couples, with massages, body scrubs, facials and hydrotherapy, plus a sauna and a steam room. There is also a gym with fitness classes.
Venturing out, you'll find golf nearby. Punta Blanca Golf Course is about a fifteen minute walk, and Iberostar Golf Course is four minutes by car. The airport is about thirty minutes by car, and parking is free."""
E="""So what do guests say? They give it seven point eight out of ten, from two thousand eight hundred thirty reviews. Guests praise the beach, the pools and the many options for food and activities, and couples rate it highly.
Finally, keep these in mind. Check in starts at three in the afternoon, and check out is before noon. The minimum check in age is eighteen. The slides have a minimum height of about four feet, and the buildings have no elevators, so ask for a ground floor room if stairs are a concern. Guests suggest arriving early at the steakhouse.
Choose Riu Bambu if you want a water park, a beach and plenty to do in Punta Cana, and find the link in the description."""
S="""A free water park with six slides, next to a white sand beach. This is Riu Bambu in Punta Cana. Race down the Kamikaze, then cool off at a swim up bar. A buffet, themed restaurants and a party night, all inclusive. Guests give it seven point eight out of ten. See the full tour on my channel."""
if __name__=="__main__":
    import re
    tot=0;wc=0
    for n,t in [('a1',A),('a2',B),('a3',C),('a4',D),('a5',E),('s',S)]:
        ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' '));print(n,len(t),len(t.split()),len(ss));tot+=len(t);wc+=len(t.split())
        for w in ['expedia','listing','lists','according','online','honest','official','source','couldn','review ','"']:
            if re.search(w,t,re.I): print('WORD',w)
    print('TOTAL chars',tot,'words',wc)

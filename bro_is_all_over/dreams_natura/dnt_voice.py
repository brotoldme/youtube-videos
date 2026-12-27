# Dreams Natura Resort and Spa
A="""A free water park with a lazy river, right next to the beach. This is Dreams Natura Resort and Spa, in Puerto Morelos on the Riviera Cancun. I'll show you the water park, the pools, the food, the spa, the rooms and the area. Stay to the end for what guests say and a few tips.
First stop, the water park. It is free for guests, with a lazy river and water slides, right beside the main pools."""
B="""Then cool off at the pools. There are four outdoor pools and two hot tubs, with a swim up bar and a poolside bar. Cabanas are available for an extra charge. The white sand beach is just beyond, with kayaking, and the resort also offers ziplining, yoga and volleyball.
Hungry after all that splashing? The resort has five restaurants. World Cafe is the international buffet, with garden views, and there is also a French restaurant, a snack bar and a deli. Meals, snacks and drinks are included, and room service runs around the clock."""
C="""Evenings bring theme parties, a wine tasting room and bartending classes, plus an arcade and billiards.
Back in the room, comfort awaits. The resort has five hundred fifty three rooms. Junior suites are about five hundred sixty square feet, with a tropical, partial ocean or ocean view, a smart TV, an espresso maker, a stocked minibar and free WiFi. Swim out suites open onto a private pool, and master suites reach about nine hundred thirty four square feet."""
D="""For pure relaxation, visit the spa. The full service spa is designed to look like a cenote, with eight treatment rooms, including couples rooms, and massages, body scrubs, facials and hydrotherapy, plus a steam room and a sauna. There is also a gym with fitness classes.
Exploring beyond the resort? A reef national park is a short walk away, Moon Palace Golf Club is about fifteen minutes by car, and the airport is about twenty five minutes. Parking is free, with self parking or valet."""
E="""What do guests say? They give it eight point four out of ten, from one thousand five hundred thirty three reviews. Guests praise the service, the pools and the spa, and couples rate it highly.
Last, a few things to keep in mind. Check in starts at three in the afternoon, and check out is before noon. The minimum check in age is eighteen. Water park access can depend on your room rate, so confirm it when you book. Some guests mention seaweed on the beach at times, and say the pools are a great alternative.
Choose Dreams Natura if you want a free water park, a calm spa and a beach on the Riviera Cancun, and find the link in the description."""
S="""A free water park with a lazy river, at a beachfront resort near Cancun. This is Dreams Natura Resort and Spa. Float, splash, then unwind in a spa designed like a cenote. Meals, snacks and drinks are all included, and guests give it eight point four out of ten. See the full tour on my channel."""
if __name__=="__main__":
    import re
    tot=0;wc=0
    for n,t in [('a1',A),('a2',B),('a3',C),('a4',D),('a5',E),('s',S)]:
        ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' '));print(n,len(t),len(t.split()),len(ss));tot+=len(t);wc+=len(t.split())
        for w in ['expedia','listing','lists','according','online','honest','official','source','couldn','review ','"']:
            if re.search(w,t,re.I): print('WORD',w)
    print('TOTAL chars',tot,'words',wc)

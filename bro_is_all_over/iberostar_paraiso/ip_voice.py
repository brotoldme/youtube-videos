# Iberostar Selection Paraiso Lindo - textes de voix (respellings) ; affichage via REV
A="""There's a free water park inside this all-inclusive resort in Mexico. This is Ee-beh-roh-star Selection Pah-rah-ee-soh Lindo, on the Riviera Maya, in the Playa del Carmen area. It's part of a larger Iberostar complex, and your stay opens up the facilities next door. I'll show you the water park, the beach, the food, the nightlife and the rooms. Stay to the end for what guests say and a few tips.
The water park comes first, because it's the star of the stay. Seven slides twist through the trees, and entry is included. Then there's a lazy river that winds through the gardens, and a wave pool for lounging. A swim-up bar keeps the drinks close.
Beyond the pools, a wide white beach waits, with Blue Flag status. Thatched palapas shade the loungers, and two beach bars serve you right on the sand. Windsurfing and kayaking are on offer, and there's yoga by the sea."""
B="""All that splashing builds an appetite. A free breakfast buffet starts the day, and an international buffet is the main spot for lunch and dinner. For something special, pick a steakhouse, or Greek, Italian, Mexican and French restaurants. Your stay also includes the restaurants next door at the Waves resorts, even a teppanyaki grill.
When the sun goes down, the show begins. There's a theater show every night, with magic and live music. Ten bars and lounges keep things going, including one built around a giant aquarium. And a nightclub is there if you want to dance."""
C="""Now, where will you sleep? Fourteen room types are on offer, and most come with a balcony or terrace, air conditioning, a free stocked minibar and free Wi-Fi. Guests say the rooms are spotless. Pick a tropical view, a room near the pool or the beach, or a Junior Suite with a wellness theme.
To unwind, there's a spa with massages and treatments, and a gym with fitness classes. The spa is a paid extra. A golf course sits a five-minute walk away, also paid. Parking is free if you're driving.
Here's where it sits. Maroma Beach is about nine minutes away by car, and the Cancún airport is thirty-four minutes away."""
D="""What do guests make of it all? They give it eight point eight out of ten, from more than a thousand ratings. Guests love the clean rooms, the friendly staff, the food and the daily aqua aerobics. The pool bar staff get special praise.
A few tips before you go. Bring a credit card or ID for check-in. Most restaurants take walk-ins, but guests say the Japanese one needs a reservation. Check-in is at three, and check-out is at noon.
Choose it if you want a water park, a beach and a long list of restaurants in one all-inclusive. The link is in the description."""
S="""There's a free water park inside this all-inclusive in Mexico. This is Ee-beh-roh-star Selection Pah-rah-ee-soh Lindo, on the Riviera Maya near Playa del Carmen. Seven slides, a lazy river and a wave pool, all included. The beach has Blue Flag status, with two beach bars on the sand. At night, a show lights up the stage, and ten bars keep things going. Guests rate it eight point eight out of ten. The airport is thirty-four minutes away. See the full tour on my channel."""
if __name__=="__main__":
    import re
    tot=0
    for n,t in [('a1',A),('a2',B),('a3',C),('a4',D),('s',S)]:
        ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' '));print(n,len(t),len(t.split()),len(ss));tot+=len(t)
        for w in ['expedia','listing','lists','says','according','online','review','honest','official','source','couldn']:
            if re.search(w,t,re.I): print('WORD',w)
    print('TOTAL chars',tot)

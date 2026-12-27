# BlueBay Grand Esmeralda
A="""Six restaurants and a white sand beach, on the Riviera Maya coast. This is BlueBay Grand Esmeralda, near Playa del Carmen. I'll show you the food, the pools, the beach, the nightlife, the rooms and the area. Stay to the end for what guests say and a few tips.
Let's start at the table. The resort has six restaurants. Festival is the international buffet. Jaal Ha serves a buffet at breakfast and lunch, then à la carte at dinner. L'Atelier is French and adults only, Don Isi is Mexican, and Di Rossi is Italian. There is also a snack bar.
Meals, snacks and drinks are included, and room service runs around the clock with a limited menu. The à la carte dinners require a reservation."""
B="""Next, head to the water. There are three outdoor pools and a hot tub, with poolside bars close by and sun loungers and umbrellas all around. Beyond them, the white sand beach has loungers too, and you can try kayaking, snorkeling or windsurfing.
Active days are easy. The resort offers tennis, volleyball, aerobics, water fitness and dancing, plus a gym with yoga and fitness classes."""
C="""As the sun sets, the stage lights up. The resort hosts theme parties and live performances, with bars and a lounge to wind down in.
When it's time to rest, the rooms are ready. The resort has about nine hundred seventy nine rooms, in buildings of up to four floors. Deluxe rooms are about three hundred seventy six square feet, with a king bed or two doubles, a balcony or patio, a minibar and free WiFi. Pick a garden view, a partial ocean view or an ocean view. Suites go up to about seven hundred square feet, and some have pool access."""
D="""To unwind, there's the spa. The BlueBay Spa offers body scrubs, hot stone massage and reflexology, and reservations are required.
Beyond the gates, there's plenty nearby. El Camaleón Mayakoba Golf Course is about seven minutes by car, and Tres Rios Ecopark is about nine. Playa del Carmen is about fifteen minutes away, and the airport is about forty five minutes by car. Self parking is free."""
E="""How do guests rate it? They give it six point eight out of ten, from one thousand two hundred forty four reviews. Guests mention the friendly staff, the clean grounds, the variety of restaurants, and the pools and the beach, and couples rate it highly.
Before you go, a few tips. Check in starts at three in the afternoon, and check out is before noon. The minimum check in age is eighteen. Gratuities are included. The grounds are large, so expect some walking, and ask for a ground floor room if stairs are a concern. Book your à la carte dinners early.
Choose BlueBay Grand Esmeralda if you want variety at the table and a beach on the Riviera Maya, and find the link in the description."""
S="""Six restaurants, from a buffet to French and Italian dinners, at one Riviera Maya resort. This is BlueBay Grand Esmeralda, near Playa del Carmen. Relax by the pools, then stroll to a white sand beach. Meals, snacks and drinks are all included, and couples rate it highly. See the full tour on my channel."""
if __name__=="__main__":
    import re
    tot=0;wc=0
    for n,t in [('a1',A),('a2',B),('a3',C),('a4',D),('a5',E),('s',S)]:
        ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' '));print(n,len(t),len(t.split()),len(ss));tot+=len(t);wc+=len(t.split())
        for w in ['expedia','listing','lists','according','online','honest','official','source','couldn','review ','"']:
            if re.search(w,t,re.I): print('WORD',w)
    print('TOTAL chars',tot,'words',wc)

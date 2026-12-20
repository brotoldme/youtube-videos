# Riu Vallarta - textes de voix (respellings) ; affichage via REV
A="""Every night at this Mexican beach resort turns into a show. This is Ree-oo Vallarta, an all-inclusive in Nuevo Nah-yah-reet, just north of Puerto Vallarta. There's a clean beach out front, a swim-up bar, and several restaurants, all included in your stay. I'll show you the pools, the beach, the food, the nightlife and the rooms. Stay to the end for what guests say and a few tips.
Begin with the water, because that's where the day starts. Four outdoor pools wait for you, and one has a swim-up bar. A poolside bar is close by, so a cold drink is never far away.
Just beyond the pools, the sand begins. Palm trees line the beach, with sun loungers set out along it. Guests describe the ocean out front as clean and good for swimming. Beach volleyball, kayaking, windsurfing and surfing are all on offer."""
B="""All that fresh air builds an appetite. Don Rafael is the main buffet, with live cooking stations. For dinner, Koo-lee-nah-ree-um serves gourmet à la carte, Nirvana does sushi and wok, and Eel Goo-stoh cooks Italian. Your all-inclusive plan runs around the clock.
As the sun sets, the resort changes gears. There's entertainment every evening, and guests mention a Michael Jackson show and a headphone dance party. Five bars and lounges keep the night going."""
C="""Then there's the question of where you'll sleep. The resort has six hundred seventy-eight rooms, each with air conditioning, a safe, a flat-screen TV and free Wi-Fi. Most have a balcony or patio, and guests praise how clean they are. Pick a standard double, a partial sea view room, or a suite with an ocean view.
To stay active or unwind, you have choices. Reh-noh-vah Spa offers massages, facials and manicures, and the gym runs fitness classes. You'll also find a convenience store and shops right on the property. Parking is free if you're driving.
Here's where it sits on the map. The resort is in Nuevo Nah-yah-reet, close to Boo-seh-ree-ahs and Nuevo Vallarta Beach. The Puerto Vallarta airport is about twenty-six minutes away by car. Its sister hotel, Ree-oo Flamingos, is right next door."""
D="""What do guests make of it all? They give it eight point six out of ten, from more than four thousand ratings. Guests love the clean rooms, the friendly staff, the food and the nightly entertainment.
Before you go, a few tips will help. There are no elevators, so ask for a ground-floor room if stairs are a concern. Bring a credit card for check-in, because cash isn't accepted for extras. The resort doesn't exchange dollars for pesos, so plan ahead. Check-in is at three, and check-out is at noon.
Choose it if you want a beach resort with nightly shows, plenty of food, and an airport close by. The link is in the description."""
S="""Guests rate this beach resort in Mexico eight point six out of ten, from more than four thousand ratings. This is Ree-oo Vallarta, an all-inclusive in Nuevo Nah-yah-reet, just north of Puerto Vallarta. Palm trees line the beach, and the ocean out front is clean. Hungry? Try a gourmet dinner, sushi and wok, or Italian. At night, live shows light up the stage. And every room has air conditioning and a safe. The airport is about twenty-six minutes away. See the full tour on my channel."""
if __name__=="__main__":
    import re
    tot=0
    for n,t in [('a1',A),('a2',B),('a3',C),('a4',D),('s',S)]:
        ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' '));print(n,len(t),len(t.split()),len(ss));tot+=len(t)
        for w in ['expedia','listing','lists','says','according','online','review','honest','official','source','couldn']:
            if re.search(w,t,re.I): print('WORD',w)
    print('TOTAL chars',tot)

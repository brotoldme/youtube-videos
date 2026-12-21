# Serenade Punta Cana - textes de voix ; affichage via REV
A="""A private beach, a lagoon style pool, and swim-up bars, all in one Punta Cana resort. This is Serenade Punta Cana Beach and Spa, an all-inclusive in the Dominican Republic. It sits at Kah-beh-sah deh Toh-roh, with the beach a short walk away and the Bavaro lagoon nearby. I'll show you the pools, the beach, the food, the nights and the rooms. Stay to the end for what guests say and a few tips.
The pools come first. There are three outdoor pools and a waterslide, with free access to the water park. Two swim-up bars keep the drinks close, and two more bars sit by the pool. Pool access runs from eight in the morning to six thirty at night. Pool access rooms let you step from your terrace into the water.
Then walk to the beach. It's a private beach, lined with palm trees and umbrellas. Beach volleyball is part of the activities, and beach umbrellas are ready for you."""
B="""All that swimming builds an appetite. A free breakfast buffet starts the day. Seven restaurants share the property, and the main buffet is the starting point. Then try the Italian, the Japanese, the Mediterranean or the steakhouse.
When the sun goes down, the entertainment begins. Live music and concerts fill the evenings. A nightclub keeps the dancing going. Every room has a free stocked minibar, so a cold drink is never far."""
C="""Now, where will you sleep? There are six hundred and three rooms, in thirty three room types. Every room has air conditioning, a separate sitting area, a stocked minibar and a rainfall shower. Pick a garden view, or upgrade to a room with pool access.
To unwind, the spa offers hydrotherapy, body treatments and facials. Spa visits need a reservation, and guests under eighteen aren't allowed. The gym runs fitness and yoga classes. Parking is free if you're driving, and there's a free shuttle to the bus station.
The beach at Kah-beh-sah deh Toh-roh is three minutes away by car, and the Bavaro lagoon is an eleven minute walk. The Punta Cana airport is about twenty four minutes away by car."""
D="""What do guests make of it all? They give it eight out of ten, from nearly seven thousand ratings. Guests praise the friendly staff, the clean rooms and the pools. Many love the entertainment and the swim out rooms.
A few tips before you go. Spa and massage visits need a reservation, so book as soon as you arrive. Check-in starts at three and check-out is before noon, so bring a government ID and a card. Some guests mention timeshare offers, so politely decline if it's not for you. A few guests wish for more restaurant variety, so ask the front desk about each night's options.
Choose it if you want a private beach, a water park and lively pools in one place. The link is in the description."""
S="""A private beach, a lagoon style pool, and swim-up bars, all in one Punta Cana resort. This is Serenade Punta Cana Beach and Spa, in the Dominican Republic. Water park access is free, and there are three pools. Two swim-up bars keep the drinks close. Seven restaurants and a nightclub fill the day and night. Guests give it eight out of ten. The airport is about twenty four minutes away. See the full tour on my channel."""
if __name__=="__main__":
    import re
    tot=0
    for n,t in [('a1',A),('a2',B),('a3',C),('a4',D),('s',S)]:
        ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' '));print(n,len(t),len(t.split()),len(ss));tot+=len(t)
        for w in ['expedia','listing','lists','says','according','online','review','honest','official','source','couldn']:
            if re.search(w,t,re.I): print('WORD',w)
    print('TOTAL chars',tot)

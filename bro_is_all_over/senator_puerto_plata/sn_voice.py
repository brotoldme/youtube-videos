# Senator Puerto Plata - textes de voix (respellings) ; affichage via REV
A="""Stay at one resort, and use two. This is Senator Puerto Plata, a premium all-inclusive on a kilometer of golden beach in the Dominican Republic. Next door is its sister resort, Playa Bachata, and as a Senator guest you get full access to its restaurants, bars and facilities, too. I'll show you the pools, the beach, the food, the suites and the spa. Stay to the end for what guests say and a few tips.
Start with the water. There are two big outdoor pools with a swim-up bar, plus hot tubs and a kids' pool. Some suites even open straight onto their own pool, so you can step from your terrace into the water.
Just beyond the pools, the sand begins. It's a kilometer of golden beach with mountains rising behind it, and sun loungers and beach towels are ready for you. Kayaking, windsurfing, snorkeling and beach volleyball are all on hand, and there's a dive center, too."""
B="""All that sea air builds an appetite. Larimar is the buffet restaurant, and the breakfast buffet runs from seven to ten. For dinner, Embers is a steakhouse, La Grappa is Italian, and Zah-oh serves teppanyaki and sushi. Specialty restaurants take reservations, so book early in your stay.
Between meals, there's a pizzeria, a gelato counter and a coffee shop. And with your access next door, the restaurants and bars at Playa Bachata are yours to try as well.
As the sky turns pink, the bars come alive. Legends is a sports bar that never closes, and there's a pool bar and a beach club. The entertainment team runs shows and parties in the evening, and guests mention the foam parties."""
C="""Then there's the question of where you'll sleep. All five hundred sixty-seven rooms are suites, with air conditioning, a safe, a free minibar and a forty-nine inch TV. Pick a junior suite near the pool, an ocean view suite, or a swim-up suite. Free Wi-Fi covers the resort.
To really unwind, head to Sen-zee-ah Spa. It covers a thousand square meters, with a hydrotherapy circuit, a Turkish bath, a sauna and a beauty salon. The gym looks out over the ocean, and there are yoga classes and a tennis court.
Here's where it sits on the map. The resort is on My-mohn Bay, a five minute walk from the Amber Cove cruise port. Cofresi Beach is six minutes by car, Ocean World Adventure Park is seven, and the airport is about forty-eight minutes away. Tropical Avenue, the shopping promenade, has shops, restaurants and live music.
What do guests make of it all? They give it eight out of ten, from more than two thousand two hundred ratings. Guests love the beach, the helpful staff and the clean rooms, and some single out the Italian restaurant and the swim-up bar.
Before you go, a few tips to get even more out of it. Some rooms are older in style, so ask for a renovated one at check-in. Test your air conditioning when you arrive, and tell the front desk right away if it needs a fix. The spa, diving and the Cigar and Rum Bar cost extra, so budget for them.
Choose it if you want a premium all-inclusive with a long beach, a spa, and two resorts' worth of dining. The link is in the description."""
S="""Some suites here let you step from your terrace straight into a pool. This is Senator Puerto Plata, a premium all-inclusive on the Dominican Republic's north coast. Then, the beach. A kilometer of golden sand, with kayaks and windsurfing. Hungry? Pick a steakhouse, Italian, or teppanyaki and sushi. To relax, there's a thousand square meter spa. And guests also get full access to Playa Bachata next door. Guests give it eight out of ten. See the full tour on my channel."""
if __name__=="__main__":
    import re
    for n,t in [('a1',A),('a2',B),('a3',C),('s',S)]:
        ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' '));print(n,len(t),len(t.split()),len(ss))
        for w in ['expedia','listing','lists','says','according','online','review','honest','official','source']:
            if re.search(w,t,re.I): print('WORD',w)
    print(sum(len(t) for t in (A,B,C,S)))

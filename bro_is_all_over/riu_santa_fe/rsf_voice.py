# Riu Santa Fe, Cabo San Lucas
A="""Ten pools, a free water park and a nightclub, all at one beach resort in Cabo San Lucas. This is Riu Santa Fe. I'll show you the pools, the food, the rooms and the area. Stay to the end for what guests say and a few tips.
Let's start with the pools. Riu Santa Fe has one thousand one hundred ninety rooms and ten outdoor pools. Guests get free access to the water park, with its waterslide.
Five swim up bars and five poolside bars keep the drinks close. At night, the nightclub keeps the party going."""
B="""Time to eat. The resort has six restaurants and ten bars and lounges. Names to look for are Carusso, El Médano, La Baja California, La Misión and Zashila. A free breakfast buffet is included, and the whole resort is all inclusive.
For quick bites, look for Tiki Taco, Pepe's Food and Wet and Pizza near the pools. Bar Felipe is one place to grab a cold drink."""
C="""Next, where will you sleep? A Standard Double Room is two hundred eighty square feet and sleeps four. Riu Party rooms are three hundred twelve square feet. For more space, the Suite Ocean View is seven hundred fifty three square feet.
Rooms have air conditioning, ceiling fans, a flat screen TV, a minibar and a safe. WiFi is free in the room. Some rooms have a balcony.
To relax, visit the Renova Spa for body scrubs, wraps and facials. Or work out at the gym, join a fitness class, play volleyball, or try scuba diving."""
D="""What do guests say? They give it eight point six out of ten, from nine thousand one hundred thirteen reviews. Guests praise the family friendly amenities, the breakfast and the beach.
Here is the area. Medano Beach is a five to nine minute walk away, and Cabo San Lucas Bay is a short drive. Plaza San Lucas is about a three to four minute drive, and the airport is about thirty six to thirty eight minutes away. Parking is free if you drive. Check in runs from three in the afternoon to eleven thirty at night, check out is before noon, and you must be eighteen to check in.
Choose Riu Santa Fe if you want ten pools, a water park and nightlife in one all inclusive resort, and find the link in the description."""
S="""Ten pools, a free water park and a nightclub, in Cabo San Lucas. This is Riu Santa Fe. Six restaurants, ten bars and five swim up bars, all inclusive. Guests give it eight point six out of ten. See the full tour on my channel."""
if __name__=="__main__":
    import re
    tot=0
    for n,t in [('a1',A),('a2',B),('a3',C),('a4',D),('s',S)]:
        ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' '));print(n,len(t),len(t.split()),len(ss));tot+=len(t)
        for w in ['expedia','listing','lists','according','online','honest','official','source','couldn','review ']:
            if re.search(w,t,re.I): print('WORD',w)
    print('TOTAL chars',tot)

# Riu Republica, Punta Cana (adults only)
A="""Adults only, right on the beach, with a water park, three swim up bars and a nightclub. This is Riu República, in Punta Cana. I'll show you the pools, the food, the rooms and the area. Stay to the end for what guests say and a few tips.
Let's start with the beach. The resort sits on Arena Gorda Beach, with direct access from the hotel. It is adults only, and you must be eighteen to check in.
On to the pools. There are five outdoor pools, and three of them have a swim up bar. Guests get free access to Splash Water World, the water park with slides.
For a quieter moment, there is a hot tub and a steam room. Sun loungers and a beach bar keep the day easy."""
B="""Time to eat. The resort has nine restaurants, and a free breakfast buffet every morning. La Altagracia and Mangú are the two buffets, with live cooking stations and special nights during the week. Mangú serves breakfast, lunch and dinner, while La Altagracia opens for lunch and dinner.
For dinner, try Tarantella for Italian, or Kaori for Asian dishes prepared on the spot. The Steak House is à la carte, and specializes in grilled meats. Snacks and drinks are available through the day, and drinks are all inclusive."""
C="""When the sun goes down, the party starts. Riu Party hosts themed events, and the resort has a nightclub. There are daily activities and shows, day and night.
During the day, try kayaking, beach volleyball or a fitness class. There is also a billiards table, and a fully equipped gym.
To relax, visit the Renova Spa for a massage, a manicure and pedicure, or a body treatment. Beach weddings are also hosted here."""
D="""Next, where will you sleep? Riu República has one thousand three hundred eighty two rooms, with forty four room options listed. A Double Room is three hundred seventy seven square feet, with two double beds or one king bed. Choose a partial ocean view or a full ocean view for more of the Caribbean.
A Triple Room is four hundred sixty three square feet. The Suite with a jetted tub and ocean view adds a hydromassage bathtub. And the two bedroom Family Room is eight hundred fifty square feet, sleeping up to six, a good fit for a group of friends.
Rooms have air conditioning, a safe, a flat screen TV, a coffee maker, and a balcony or patio. WiFi is free in the room. Guests say the rooms are clean."""
E="""What do guests say? They give it seven point two out of ten, from six thousand seven hundred eighty nine reviews. Guests give top marks to the beach and the helpful staff.
Here is the area. Two golf courses are close: Hard Rock Golf Club is a seven minute walk, and Cana Bay Golf Club is thirteen minutes on foot. Macao Beach is a sixteen minute drive, and the airport is about twenty five to forty minutes away, depending on traffic. Manati Park Bavaro is nearby, and scuba diving, snorkeling and windsurfing are all close. The front desk is open twenty four hours, and the tour desk can help book excursions.
Check in runs from three in the afternoon to eleven at night, and check out is before noon. Choose Riu República if you want an adults only beach resort with a water park, a nightclub and plenty of places to eat, and find the link in the description."""
S="""Adults only, on the beach, with a water park and three swim up bars. This is Riu República, in Punta Cana. Nine restaurants, a nightclub and five pools. Guests give it seven point two out of ten. See the full tour on my channel."""
if __name__=="__main__":
    import re
    tot=0
    for n,t in [('a1',A),('a2',B),('a3',C),('a4',D),('a5',E),('s',S)]:
        ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' '));print(n,len(t),len(t.split()),len(ss));tot+=len(t)
        for w in ['expedia','listing','lists','according','online','honest','official','source','couldn']:
            if re.search(w,t,re.I): print('WORD',w)
    print('TOTAL chars',tot)

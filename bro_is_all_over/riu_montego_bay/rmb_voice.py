# Riu Montego Bay, Jamaica
A="""A white sand bay, a free water park, and nobody under eighteen. This is Riu Montego Bay, an adults only resort on the north coast of Jamaica. I'll show you the beach, the food, the nights, the rooms and the area. Stay to the end for what guests say and a few tips.
Let's start where the sand meets the water. The resort sits right on the beach, with free loungers, free towels and sailboats ready to go. There are five outdoor pools and a hot tub, and one pool has a swim up bar.
But the real fun starts on the slides. Guests get free access to the water park, and the waterslides are included."""
B="""All that splashing builds an appetite. The resort has four restaurants. Rose Hall serves an international buffet for breakfast and dinner. Sofia is the Italian restaurant, and Golden Dragon is the Asian buffet, both for dinner. Kulinarium takes reservations. The breakfast buffet runs from seven to ten thirty every morning.
Meals, snacks and drinks are all included, even the minibar in your room, and tips are included too. Pepe's Food is one spot for a quick bite, and the lobby lounge, Exodus, keeps the drinks flowing."""
C="""When the sun goes down, the party wakes up. The resort has on site entertainment, theme parties and a nightclub.
Then, a room to recharge in. There are eight hundred twenty six rooms. A double room is three hundred twelve square feet and sleeps two, with two double beds or one king bed. For more space, the suite with sea view is six hundred twenty four square feet. Rooms have a balcony, air conditioning, free WiFi, a safe and a free stocked minibar."""
D="""Want to slow things down? The Renova Spa offers deep tissue massage, aromatherapy and Ayurvedic treatments, and you can even get a massage on the beach. The gym has fitness classes, and you can try tennis, volleyball, sailing, windsurfing or snorkeling.
Beyond the gates, Montego Bay is close. Whitter Village is a four minute walk, and Blue Diamond Shopping Centre is five. Doctor's Cave Beach is an eight minute drive, and the airport is less than fifteen minutes away. Parking is free."""
E="""The numbers from guests speak for themselves. They give it eight point six out of ten, from five thousand eight hundred sixty eight reviews. Cleanliness and service both score nine. Guests praise the friendly staff, the clean rooms and the beach.
A few tips before you pack. Check in starts at three in the afternoon, and check out is before noon. You must be eighteen to check in, and twenty one during spring break. Book your spa treatments before you arrive.
Choose Riu Montego Bay if you want a beach, a water park and a party in an adults only resort, and find the link in the description."""
S="""A free water park, a white sand beach and a nightclub, all adults only. This is Riu Montego Bay in Jamaica. Ride the waterslides by day, then join a theme party at night. Five pools, four restaurants, a spa and a gym, all inclusive. Guests give it eight point six out of ten. See the full tour on my channel."""
if __name__=="__main__":
    import re
    tot=0;wc=0
    for n,t in [('a1',A),('a2',B),('a3',C),('a4',D),('a5',E),('s',S)]:
        ss=re.split(r'(?<=[.?!])\s+',t.replace('\n',' '));print(n,len(t),len(t.split()),len(ss));tot+=len(t);wc+=len(t.split())
        for w in ['expedia','listing','lists','according','online','honest','official','source','couldn','review ']:
            if re.search(w,t,re.I): print('WORD',w)
    print('TOTAL chars',tot,'words',wc)

import json,re
P=[[
"A man steps onto a dusty street in Brazzaville. Orange suit. Green tie. Yellow socks. Shoes that can cost thousands of dollars.",
"He is not a banker. He might be a taxi driver. A policeman. A miner. Yet he dresses like a millionaire.",
"Why? The answer starts with a dictator, a banned suit, and a strict secret code.",
"And the ending is something that dictator never saw coming.",
"They are called sapurrs. The name comes from the letters S, A, P, E: the Society of Ambiance-Makers and Elegant People. It sounds like a joke. It is not.",
"Two capitals sit face to face across the Congo River: Brazzaville and Kinshasa. Both have sapurrs.",
"Most are not rich. They are tailors, electricians, shopkeepers, taxi drivers. Some save for years, then travel to Paris just to shop.",
"A pair of crocodile shoes can cost between nine hundred and thirty-five hundred euros.",
"But the clothes are only half of it. The other half is the rules."],[
"Rule one: never wear more than three colors at once. White does not count. Orange, green and blue? Perfect. Add a fourth, and you have broken the code.",
"Rule two: the brand matters, but it is not everything. Fit, confidence and flair count just as much.",
"On Sunday afternoons, they parade. Whole neighborhoods come out to watch.",
"And there is even a dance for it. A sapurr opens his jacket and shows the label inside, so everyone can see.",
"Women do it too. They are called sapurrz.",
"So where did all this come from? Even the sapurrs tell it more than one way. But the most famous story starts in nineteen twenty-two.",
"A man named André Matswa comes home to Brazzaville from Paris. He is dressed in full French elegance. People nickname him the Grand Sapurr.",
"He had served as a soldier for France. In nineteen twenty-six, he founded a group in Paris to defend the rights of people from French Equatorial Africa.",
"The colonial authorities arrested him, and he was convicted in Brazzaville. He died in nineteen forty-two, after being sentenced to forced labor.",
"Now think about that suit. The colonizers wore suits to look important. Many historians see a Congolese man wearing one, and wearing it better, as a quiet protest.",
"The idea stuck. In Brazzaville, young men kept it alive in clubs, with music and dance.",
"Then, in the nineteen seventies, the story crosses the river. And the suit becomes dangerous."],[
"Kinshasa. Nineteen seventy-three. Mobutu Sese Seko rules the country he has renamed Zaire.",
"He returns from a trip to China with a new idea for what every man should wear. A closed-collar jacket. No tie. He calls it the abakost. Short for a French phrase that means: down with the suit.",
"Western suits and ties are now officially forbidden. Some sapurrs were beaten up for wearing them.",
"So what do you do? You wear the suit anyway. Even brighter.",
"Rumba star Papa Wemba did exactly that. He showed up in the loudest outfits he could find, and a whole generation of young men followed. A piece of clothing had become a way to say no to a ruler.",
"Here is what most people miss. The sapurrs were never really about money. They describe it as a way of being somebody in a country that gives them few chances.",
"Today, they insist they are men of peace. Their only fights are style battles, in a city once split by militias.",
"The world noticed. Designer Paul Smith made a sapurr-inspired collection in twenty ten. Christian Louboutan followed in twenty sixteen, with shoes named after a Lingala word for clothing. Solange, Kendrick Lamar and SZA put sapurrs in their music videos.",
"But here is the twist. In Kinshasa, the abakost, the jacket meant to replace the suit, is now back in fashion. Cheap versions sell for about fifty dollars. Ministers, generals and executives order up to fifteen at a time, at around a thousand dollars each.",
"The ban became a trend.",
"So go back to that man on the dusty street. Orange suit. Green tie. It was never about being rich. For many sapurrs, it is about refusing to be treated as poor.",
"Would you spend a month of pay on one outfit? Tell me in the comments."]]
json.dump(P,open('paras.json','w'),ensure_ascii=False)
for i,p in enumerate(P):
    t=" ".join(p); open(f'para{i}.txt','w').write(t); print(i,len(t),len(t.split()))

import json
S=[open(f'/home/claude/work/ellis/sec{i}.txt').read() for i in range(8)]
T="[cheerful, playful, amused tone] "
ins={
0:[("He has made exactly one friend","[with a grin] "),("He has also heard that people eat meat","[chuckles] ")],
1:[("Eddie decides to become rich","[with a grin] "),("Eddie gets to the top","[chuckles] "),("Eddie rates the experience","[dry, amused] ")],
2:[("Everyone snores","[chuckles] "),("Then he eats it","[with a grin] "),("Eddie, who has never even","[dry, amused] "),("It is the most nervous","[chuckles] ")],
3:[("It is America's first lesson","[dry, amused] "),("The streets are not paved","[with a grin] "),("Eddie's bed is","[chuckles] ")],
4:[("He leaves with","[with a grin] ")],
5:[("Eddie sits down","[chuckles] "),("Scolding is universal","[dry, amused] ")],
6:[("Eddie finds this","[with a grin] ")],
7:[("Inside: one shirt","[chuckles] "),("But for a man","[warm, amused] ")],
}
def sent(i):
    s=S[i].replace('"','')
    for a,t in ins[i]:
        assert a in s,(i,a); s=s.replace(a,t+a,1)
    return T+s
def starts(i):
    raw=open(f'/home/claude/youtube-videos/ellis_brad_p{i}.txt').read().strip()
    a,b=raw.split('|'); return [float(x) for x in a.split(',')],[float(x) for x in b.split(',')]
if __name__=='__main__':
    for i in range(8):
        a,b=starts(i); print(i,len(sent(i)),len(a))

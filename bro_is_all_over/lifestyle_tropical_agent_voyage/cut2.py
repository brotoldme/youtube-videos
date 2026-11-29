import json,os,sys
sys.path.insert(0,'/home/claude/work/lt')
from texts2 import LONG,SHORT
import cutlib
cutlib.LONG=None
def run():
    os.makedirs('seg',exist_ok=True)
    ph=[p[1] for p in LONG];allsegs=[]
    for k,(a,b,f) in enumerate([(0,11,'05'),(11,22,'06'),(22,29,'07')],1):
        allsegs+=cutlib.cut(f'voix/lt_long_{f}.mp3',f'voix/lt_long_{f}.txt',ph[a:b],'tmp%d_'%k,'seg')
    idx=0
    for k,(a,b) in enumerate([(0,11),(11,22),(22,29)],1):
        for j in range(b-a):
            os.replace(f'seg/tmp{k}_{j:02d}.wav',f'seg/L{a+j:02d}.wav')
    ss=cutlib.cut('voix/lt_short_04.mp3','voix/lt_short_04.txt',[s[0] for s in SHORT],'S','seg')
    json.dump({'long':allsegs,'short':ss},open('segs.json','w'))
    for i,s in enumerate(allsegs): print(i,round(s[1]-s[0],2),round(len(ph[i])/(s[3]-s[2]),1),ph[i][:36])
    print('long',round(sum(s[1]-s[0] for s in allsegs),1),'short',round(sum(s[1]-s[0] for s in ss),1))
run()

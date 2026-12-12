import json,sys
sys.path.insert(0,'/home/claude/work/go/tools')
import mesure_tremblement as MT
rows=[]
for tag,vid,w,h in (('long','go_long_raw.mp4',1920,1080),('short','go_short_raw.mp4',1080,1920)):
    plan=json.load(open(f'plan_{tag}.json'))
    for sc in plan:
        n=len(sc['photos']); 
        for i,ph in enumerate(sc['photos']):
            t0=sc['start']+sc['dur']*i/n; d=sc['dur']/n
            nm=f"{tag} {sc['k']} photo {ph}"
            m=MT.measure(vid,t0,d,w,h)
            if 'erreur' in m: rows.append((nm,round(t0,1),round(d,1),None,None,m['erreur']))
            else: rows.append((nm,round(t0,1),round(d,1),m['bruit_rms_px'],m['plus_grand_ecart_px'],'OK' if m['ok'] else 'REFAIRE'))
        print(rows[-1],flush=True)
json.dump(rows,open('jitter_rows.json','w'))

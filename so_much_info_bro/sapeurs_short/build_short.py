import subprocess,numpy as np,soundfile as sf,json
SR=44100;LEAD=0.25
S='/home/claude/work/sapeurs/'
# audio
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','sapeurs_short_voice.mp3','-ac','1','-ar',str(SR),'v.wav'],check=True)
v,_=sf.read('v.wav'); vo,_=sf.read(S+'claude_old/sapeurs_claude.wav'); mo,_=sf.read(S+'claude_old/sapeurs_mix.wav'); n=min(len(vo),len(mo))
g=(vo[:n]@mo[:n])/(vo[:n]@vo[:n]); pad=mo[:n]-g*vo[:n]
TOT=len(v)/SR+LEAD+0.5
m=np.zeros(int(TOT*SR)); m[int(LEAD*SR):int(LEAD*SR)+len(v)]+=v*g; m+=pad[:len(m)]
fade=int(0.5*SR); m[-fade:]*=np.linspace(1,0,fade)
sf.write('mix_raw.wav',m,SR)
# video plan: (clip, centre x fraction, scene start (voice time boundary))
B=[0,7.1,9.5,13.15,19.54,22.3,25.7,29.8]
C=[('s01',0.47),('s02',0.50),('s28',0.50),('s10',0.50),('s24',0.52),('s22',0.50),('s37',0.50),('s38',0.50)]
B=[b+LEAD if b else 0 for b in B]
T=[0.0];types=[None]
for k in range(1,len(C)):
    T.append(round(B[k]-0.3,2)); types.append(('circleopen',0.5))
ends=T[1:]+[TOT]
args=[]
for c,_x in C: args+=['-i',S+f'omni/{c}.mp4']
args+=['-i','mix_final.wav']
fc=[]
for i,(c,cx) in enumerate(C):
    L=ends[i]-T[i]+1.0
    x0=int(round(cx*1280-202.5)); x0=max(0,min(1280-405,x0))
    fc.append(f'[{i}:v]fps=30,crop=405:720:{x0}:0,scale=1080:1920:flags=lanczos,settb=1/30,tpad=stop_mode=clone:stop_duration=5,trim=0:{L:.2f},setpts=PTS-STARTPTS[c{i}]')
prev='c0'
for k in range(1,len(C)):
    tr,du=types[k]; fc.append(f'[{prev}][c{k}]xfade=transition={tr}:duration={du}:offset={T[k]}[x{k}]'); prev=f'x{k}'
fc.append(f'[{prev}]format=yuv420p[v]')
open('cmd_short.txt','w').write(';\n'.join(fc))
json.dump({'TOT':TOT},open('tot.json','w'))

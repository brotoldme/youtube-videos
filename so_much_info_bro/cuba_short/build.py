import subprocess,numpy as np,soundfile as sf,re
SR=44100;LEAD=0.25
S='/home/claude/work/sapeurs/claude_old/'
I='/home/claude/work/cuba/img/'
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','cuba_short_voice.mp3','-ac','1','-ar',str(SR),'v.wav'],check=True)
v,_=sf.read('v.wav')
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','cuba_short_outro.mp3','-ac','1','-ar',str(SR),'o.wav'],check=True)
o,_=sf.read('o.wav'); OS=len(v)/SR+0.7; v=np.concatenate([v,np.zeros(int(0.7*SR)),o]); vo,_=sf.read(S+'sapeurs_claude.wav'); mo,_=sf.read(S+'sapeurs_mix.wav'); n=min(len(vo),len(mo))
g=(vo[:n]@mo[:n])/(vo[:n]@vo[:n]); pad=mo[:n]-g*vo[:n]
TOT=len(v)/SR+LEAD+0.5
m=np.zeros(int(TOT*SR)); m[int(LEAD*SR):int(LEAD*SR)+len(v)]+=v*g; m+=pad[:len(m)]
f=int(0.5*SR); m[-f:]*=np.linspace(1,0,f); sf.write('mix_raw.wav',m,SR)
# (image, centre x start, centre x end, voice start time)
C=[('s02',0.7,0.7,0),('n01',0.2,0.45,4.72),('s10',0.5,0.5,9.92),('s11',0.55,0.55,12.88),('s13',0.38,0.45,15.92),
   ('s16',0.46,0.56,19.68),('n17',0.5,0.5,22.72),('n21',0.5,0.5,24.72),('n19',0.52,0.52,27.76),('s18',0.6,0.6,30.8)]
st=[0.0]+[round(c[3]+LEAD-0.3,2) for c in C[1:]]
ends=st[1:]+[TOT]
args=[];fc=[]
for c in C: args+=['-loop','1','-framerate','30','-t','12','-i',I+c[0]+'.jpg']
for i,(c,c0,c1,_) in enumerate(C):
    L=ends[i]-st[i]+1.0; D=max(ends[i]-st[i],0.5)
    xe=f"clip(({c0}+({c1}-{c0})*min(t/{D:.2f}\\,1))*1376-216\\,0\\,944)"
    fc.append(f'[{i}:v]fps=30,crop=432:768:{xe}:0,scale=1080:1920:flags=lanczos,settb=1/30,trim=0:{L:.2f},setpts=PTS-STARTPTS[c{i}]')
prev='c0'
for k in range(1,len(C)):
    fc.append(f'[{prev}][c{k}]xfade=transition=circleopen:duration=0.5:offset={st[k]}[x{k}]'); prev=f'x{k}'
fc.append(f'[{prev}]format=yuv420p[vb]')
fc.append(f'[vb][{len(C)+1}:v]overlay=0:0:enable=gte(t\\,{OS+LEAD-0.1:.2f})[v]')
open('cmd.txt','w').write(';\n'.join(fc))
def meas(w):
    r=subprocess.run(['ffmpeg','-nostats','-i',w,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
I0,_=meas('mix_raw.wav'); g2=-16-I0
for it in range(4):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','mix_raw.wav','-af',f'volume={g2}dB,alimiter=limit=0.80:attack=5:release=60:level=disabled','mix_final.wav'],check=True)
    I2,tp=meas('mix_final.wav'); print(it,g2,I2,tp)
    if abs(I2+16)<=0.3 and tp<=-1.3: break
    g2+=-16-I2
    if tp>-1.3: g2-=0.3
r=subprocess.run(['ffmpeg','-v','error','-y']+args+['-i','mix_final.wav','-loop','1','-i','outro_text.png','-filter_complex_script','cmd.txt','-map','[v]','-map',f'{len(C)}:a','-t',f'{TOT:.2f}','-c:v','libx264','-crf','20','-preset','veryfast','-c:a','aac','-b:a','192k','cuba_short.mp4'])
print('rc',r.returncode)

import subprocess,numpy as np,soundfile as sf,re
SR=44100;LEAD=0.25
S='/home/claude/work/sapeurs/claude_old/'
T='/home/claude/youtube-videos/so_much_info_bro/_tests/'
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','yeti_short_voice.mp3','-ac','1','-ar',str(SR),'v.wav'],check=True)
v,_=sf.read('v.wav'); vo,_=sf.read(S+'sapeurs_claude.wav'); mo,_=sf.read(S+'sapeurs_mix.wav'); n=min(len(vo),len(mo))
g=(vo[:n]@mo[:n])/(vo[:n]@vo[:n]); pad=mo[:n]-g*vo[:n]
TOT=len(v)/SR+LEAD+0.5
m=np.zeros(int(TOT*SR)); m[int(LEAD*SR):int(LEAD*SR)+len(v)]+=v*g; m+=pad[:len(m)]
f=int(0.5*SR); m[-f:]*=np.linspace(1,0,f); sf.write('mix_raw.wav',m,SR)
# (clip, centre x, scene start in voice time)
C=[('omni_yeti2_s1',0.5,0.5,0,0),('omni_yeti6_s26',0.14,0.25,5.28,0.7),('omni_yeti6_s28',0.37,0.47,8.3,2.2),('omni_yeti6_s36',0.62,0.62,10.8,0),
   ('omni_yeti7_s30',0.55,0.55,15.6,0),('omni_yeti6_s34',0.67,0.67,19.6,0),('omni_yeti5_s13',0.55,0.55,23.12,0),('omni_yeti5_s12',0.42,0.42,25.84,3.0),
   ('omni_yeti7_s42',0.30,0.62,27.6,3.0),('omni_yeti7_s41',0.52,0.52,31.84,0)]
st=[0.0]+[round(c[3]+LEAD-0.3,2) for c in C[1:]]
ends=st[1:]+[TOT]
args=[];fc=[]
for c,_,_,_,_ in C: args+=['-i',T+c+'.mp4']
for i,(c,c0,c1,_,o) in enumerate(C):
    L=ends[i]-st[i]+1.0; D=max(ends[i]-st[i],0.5)
    xe=f"clip(({c0}+({c1}-{c0})*min(t/{D:.2f}\\,1))*1280-202.5\\,0\\,875)"
    fc.append(f'[{i}:v]fps=30,trim=start={o},setpts=PTS-STARTPTS,crop=405:720:{xe}:0,scale=1080:1920:flags=lanczos,settb=1/30,tpad=stop_mode=clone:stop_duration=6,trim=0:{L:.2f},setpts=PTS-STARTPTS[c{i}]')
prev='c0'
for k in range(1,len(C)):
    fc.append(f'[{prev}][c{k}]xfade=transition=circleopen:duration=0.5:offset={st[k]}[x{k}]'); prev=f'x{k}'
fc.append(f'[{prev}]format=yuv420p[v]')
open('cmd.txt','w').write(';\n'.join(fc))
def meas(w):
    r=subprocess.run(['ffmpeg','-nostats','-i',w,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
I,_=meas('mix_raw.wav'); g2=-16-I
for it in range(4):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','mix_raw.wav','-af',f'volume={g2}dB,alimiter=limit=0.84:attack=5:release=60:level=disabled','mix_final.wav'],check=True)
    I2,tp=meas('mix_final.wav'); print(it,g2,I2,tp)
    if abs(I2+16)<=0.3 and tp<=-1.3: break
    g2+=-16-I2
    if tp>-1.3: g2-=0.3
r=subprocess.run(['ffmpeg','-v','error','-y']+args+['-i','mix_final.wav','-filter_complex_script','cmd.txt','-map','[v]','-map',f'{len(C)}:a','-t',f'{TOT:.2f}','-c:v','libx264','-crf','20','-preset','veryfast','-c:a','aac','-b:a','192k','yeti_short.mp4'])
print('rc',r.returncode)

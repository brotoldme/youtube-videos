import subprocess,re
ST=[0,8.74,17.30,23.25,35.41,45.22,53.62,65.86,73.03,84.39,93.59,101.91,108.23,112.47,121.27,128.87,135.27,143.72,151.48,163.40,169.56]
TOT=176.0; X=0.6; N=len(ST)
# audio to -16 LUFS
def meas(w):
    r=subprocess.run(['ffmpeg','-nostats','-i',w,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
g=-16-meas('voice.wav')[0]
for it in range(4):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','voice.wav','-af',f'volume={g}dB,alimiter=limit=0.80:attack=5:release=60:level=disabled','audio16.wav'],check=True)
    I,tp=meas('audio16.wav'); print('audio',g,I,tp)
    if abs(I+16)<=0.3 and tp<=-1.3: break
    g+=-16-I
    if tp>-1.3: g-=0.3
# clips
for i in range(N):
    end=ST[i+1] if i+1<N else TOT
    dur=end-ST[i]+X
    d=int(round(dur*30))
    if i%3==0: z=f"1+0.09*on/{d}"; x="iw/2-(iw/zoom/2)"; y="ih/2-(ih/zoom/2)"
    elif i%3==1: z="1.09"; x=f"(iw-iw/zoom)*on/{d}"; y="ih/2-(ih/zoom/2)"
    else: z=f"1.09-0.09*on/{d}"; x="iw/2-(iw/zoom/2)"; y="ih/2-(ih/zoom/2)"
    subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-i',f'img/s{i+1:02d}.jpg','-vf',f"scale=3840:2160:flags=lanczos,zoompan=z='{z}':x='{x}':y='{y}':d={d}:s=1920x1080:fps=30,format=yuv420p",'-frames:v',str(d),'-c:v','libx264','-crf','16','-preset','veryfast',f'clip{i+1:02d}.mp4'],check=True)
args=[];fc=[]
for i in range(N): args+=['-i',f'clip{i+1:02d}.mp4']
prev='0:v'
for k in range(1,N):
    fc.append(f'[{prev}][{k}:v]xfade=transition=fade:duration={X}:offset={ST[k]-X/2:.2f}[x{k}]'); prev=f'x{k}'
open('cmd.txt','w').write(';\n'.join(fc))
r=subprocess.run(['ffmpeg','-v','error','-y']+args+['-i','audio16.wav','-filter_complex_script','cmd.txt','-map',f'[{prev}]','-map',f'{N}:a','-t',f'{TOT}','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','cuba_fixe.mp4'])
print('rc',r.returncode)

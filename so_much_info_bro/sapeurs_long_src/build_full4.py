import json,subprocess
D='/home/claude/work/sapeurs/'
exec(open(D+'plan.py').read())
sc=json.load(open(D+'spec.json'))
SS=lambda n: sc[n-1]['start']; END=sc[-1]['end']
N=len(sc)
T=[0.0];types=[None]
for k in range(1,N):
    n=k+1
    same=P[n][0]==P[n-1][0]
    off,tr=(0.38,('fade',0.7)) if (k==1 or same) else (0.45,('circleopen',0.8))
    T.append(round(max(SS(n)-off,T[-1]+1.0),2)); types.append(tr)
ends=T[1:]+[END]
args=[]
for n in range(1,N+1): args+=['-i',D+f'omni/s{n:02d}.mp4']
for n in range(1,N+1): args+=['-loop','1','-i',D+f'ov2/t{n}.png']
na=2*N; args+=['-i',D+'claude/sapeurs_mix.wav']
fc=[]
for i in range(N):
    L=ends[i]-T[i]+1.2
    fc.append(f'[{i}:v]fps=30,scale=1920:1080,settb=1/30,tpad=stop_mode=clone:stop_duration=5,trim=0:{L:.2f},setpts=PTS-STARTPTS[c{i}]')
prev='c0'
for k in range(1,N):
    tr,du=types[k]; fc.append(f'[{prev}][c{k}]xfade=transition={tr}:duration={du}:offset={T[k]}[x{k}]'); prev=f'x{k}'
for k,x in enumerate(sc):
    a=x['start']+0.35 if k else 0.25; b=x['end']-0.45 if k<N-1 else END
    src=prev if k==0 else f'o{k}'
    b=min(b,a+4.5)
    fc.append(f"[{N+k}:v]format=rgba,fade=t=in:st={a:.2f}:d=0.3:alpha=1,fade=t=out:st={b-0.3:.2f}:d=0.3:alpha=1[f{k}]")
    fc.append(f"[{src}][f{k}]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'"+(',format=yuv420p[v]' if k==N-1 else f'[o{k+1}]'))
open(D+'out/cmd_full4.txt','w').write(';\n'.join(fc))
r=subprocess.run(['ffmpeg','-v','error','-y']+args+['-filter_complex_script',D+'out/cmd_full4.txt','-map','[v]','-map',f'{na}:a','-t',f'{END:.2f}','-c:v','libx264','-crf','23','-preset','veryfast','-c:a','aac','-b:a','160k',D+'out/sapeurs_omni_claude_v4.mp4'])
print('rc',r.returncode,types[:4],T[:4])

import subprocess,re
SC=[(0.00,'s01'),(3.38,'n01'),(8.74,'s02'),(13.70,'s16'),(17.30,'s03'),(23.25,'s04'),(30.07,'n02'),(32.74,'n03'),(35.41,'s05'),(39.70,'n04'),(42.39,'n05'),(45.22,'s06'),(49.57,'n06'),(53.62,'s07'),(58.55,'n07'),(62.47,'n08'),(65.86,'n09'),(70.18,'s08'),(73.03,'n10'),(78.31,'s09'),(84.39,'s10'),(88.79,'n11'),(93.59,'n12'),(97.87,'s11'),(101.91,'n13'),(105.19,'n14'),(108.23,'s13'),(112.47,'s14'),(117.67,'n15'),(121.27,'n16'),(124.31,'s15'),(128.87,'n17'),(133.19,'n18'),(138.28,'s17'),(143.72,'n19'),(146.84,'s18'),(151.48,'n20'),(156.92,'s19'),(163.40,'s20'),(169.56,'n21'),(172.20,'s21')]
ST=[t for t,_ in SC]; IM=[n for _,n in SC]
TOT=176.0; X=0.6; N=len(ST)
# clips
for i in range(N):
    end=ST[i+1] if i+1<N else TOT
    dur=end-ST[i]+X
    d=int(round(dur*30))
    if i%3==0: z=f"1+0.09*on/{d}"; x="iw/2-(iw/zoom/2)"; y="ih/2-(ih/zoom/2)"
    elif i%3==1: z="1.09"; x=f"(iw-iw/zoom)*on/{d}"; y="ih/2-(ih/zoom/2)"
    else: z=f"1.09-0.09*on/{d}"; x="iw/2-(iw/zoom/2)"; y="ih/2-(ih/zoom/2)"
    subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-i',f'img/{IM[i]}.jpg','-vf',f"scale=3840:2160:flags=lanczos,zoompan=z='{z}':x='{x}':y='{y}':d={d}:s=1920x1080:fps=30,format=yuv420p",'-frames:v',str(d),'-c:v','libx264','-crf','16','-preset','veryfast',f'clip{i+1:02d}.mp4'],check=True)
args=[];fc=[]
for i in range(N): args+=['-i',f'clip{i+1:02d}.mp4']
prev='0:v'
for k in range(1,N):
    fc.append(f'[{prev}][{k}:v]xfade=transition=fade:duration={X}:offset={ST[k]-X/2:.2f}[x{k}]'); prev=f'x{k}'
open('cmd.txt','w').write(';\n'.join(fc))
r=subprocess.run(['ffmpeg','-v','error','-y']+args+['-i','audio16.wav','-filter_complex_script','cmd.txt','-map',f'[{prev}]','-map',f'{N}:a','-t',f'{TOT}','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','cuba_fixe_v2.mp4'])
print('rc',r.returncode)

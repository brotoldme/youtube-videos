import subprocess,numpy as np,cv2,glob,os,sys
def gray(p,w,h):
    raw=subprocess.run(["ffmpeg","-v","error","-i",p,"-vf",f"scale={w}:{h},format=gray","-f","rawvideo","-"],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,h,w).astype(np.float32)
rows=[];bad=0
for p in sorted(glob.glob('clips/*.mp4')):
    long_=os.path.basename(p).startswith('long')
    w,h=(960,540) if long_ else (540,960);k=2
    F=gray(p,w,h);win=cv2.createHanningWindow((w,h),cv2.CV_32F)
    F=F[5:-3] if len(F)>12 else F
    d=[cv2.phaseCorrelate(F[i-1],F[i],win)[0] for i in range(1,len(F))]
    dx=np.array([a*k for a,b in d]);dy=np.array([b*k for a,b in d]);v=np.hypot(dx,dy)
    t=np.arange(len(v));res=[]
    for s in (dx,dy):
        c=np.polyfit(t,s,3);res.append(s-np.polyval(c,t))
    rms=float(np.sqrt((np.array(res)**2).mean()));mx=float(np.abs(np.array(res)).max())
    ok=(v.max()<=0.5 and rms<=0.3 and mx<=0.8)
    rows.append((os.path.basename(p),round(float(v.max()),2),round(rms,2),round(mx,2),'OK' if ok else 'REFAIRE'))
    bad+=not ok
for r in rows: print(*r)
print('bad',bad,'of',len(rows))

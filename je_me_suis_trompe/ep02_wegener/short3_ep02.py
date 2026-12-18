#!/usr/bin/env python3
"""Short 2 (1080x1920, full-frame vertical 9:16 images, no header). usage: short2_ep02.py still T out.jpg | render out.mp4"""
import sys, json, subprocess, textwrap
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.argv_backup = sys.argv
import importlib.util
spec = importlib.util.spec_from_file_location('b', '/home/claude/ep01/ep02/build_ep02.py')
b = importlib.util.module_from_spec(spec); sys.argv = ['x', 'none']; spec.loader.exec_module(b); sys.argv = sys.argv_backup
ST = b.ST
W, H = 1080, 1920
FPS = 30
SEG = [(337.0, 371.2), (425.75, 429.45)]
OFF = []; acc = 0.0
for a, e in SEG: OFF.append(acc); acc += e - a
DUR = acc + 0.5
# (start in short time, image)
SC = [(0.0, 'sw01'), (3.0, 'sw02'), (6.9, 'sw03'), (10.2, 'sw04'), (12.0, 'sw05'), (16.8, 'sw06'),
      (20.8, 'sw07'), (25.8, 'sw08'), (27.6, 'sw09'), (29.7, 'sw10'), (32.2, 'sw11'), (34.2, 'sw12')]
scn = []
for k, (t0, nm) in enumerate(SC):
    t1 = SC[k+1][0] if k+1 < len(SC) else DUR
    scn.append(dict(t0=t0, t1=t1, name=nm, mo=['in', 'out', 'up', 'in', 'out', 'in'][k % 6]))

def to_short_t(tl):
    for (a, e), o in zip(SEG, OFF):
        if a <= tl <= e: return o + (tl - a)
    return None
CAP = []
for x in ST:
    st = to_short_t(x['start'] + 0.01)
    if st is None: continue
    en = min(to_short_t(min(x['end'], [e for (a, e) in SEG if a <= x['start'] + 0.01 <= e][0])), DUR)
    txt = x['text']
    for a_, b_ in [('Vaygener', 'Wegener'), ('Kerpen', 'Köppen'), ('Hayzen', 'Heezen'), ('Koostoh', 'Cousteau'), ('Mezzosaurus', 'Mesosaurus'), ('Pan-jee-a', 'Pangaea'), ('nineteen fifties', '1950s'), ('Villoomsen', 'Villumsen')]:
        txt = txt.replace(a_, b_)
    CAP.append((st, en, txt))
F_CAP = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 62)
def caption_img(txt):
    lines = textwrap.wrap(txt, 26)
    im = Image.new('RGBA', (W, 130 + 78*len(lines)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y = 20
    for l in lines:
        w = d.textbbox((0, 0), l, font=F_CAP)[2]; x = (W - w)//2
        for dx, dy in [(-3, 0), (3, 0), (0, -3), (0, 3), (-3, 3), (3, 3), (3, -3), (-3, -3), (0, 6)]:
            d.text((x+dx, y+dy), l, font=F_CAP, fill=(0, 0, 0, 255))
        d.text((x, y), l, font=F_CAP, fill=b.CREAM + (255,))
        y += 78
    return np.array(im)
CAPIMG = [caption_img(t) for _, _, t in CAP]
def alpha_blit(fr, im, x, y):
    h, w = im.shape[:2]
    roi = fr[y:y+h, x:x+w].astype(np.float32)
    al = im[:, :, 3:4].astype(np.float32)/255.0
    fr[y:y+h, x:x+w] = (roi*(1-al) + im[:, :, 2::-1].astype(np.float32)*al).astype(np.uint8)

IMG = {}
def load(nm):
    if nm not in IMG:
        im = cv2.imread(f'/home/claude/ep01/ep02/s3/{nm}.jpg')
        crop = im[60:1251, 50:720]                      # remove paper border, 670x1191 = 9:16
        IMG[nm] = cv2.resize(crop, (1188, 2112), interpolation=cv2.INTER_CUBIC)   # 1.1x headroom for motion
    return IMG[nm]
def view(sc, t):
    im = load(sc['name'])
    dur = max(0.1, sc['t1'] - sc['t0'])
    u = min(max((t - sc['t0'])/dur, 0), 1)
    amp = min(1.0, dur/6.0)*0.08
    z = 1.0 + amp*u if sc['mo'] in ('in', 'up') else 1.0 + amp*(1-u)
    vw, vh = 1188/1.1/z*1.0, 2112/1.1/z*1.0
    vw, vh = 1080/z, 1920/z
    cx = 594; cy = 1056 + (-30*(u-0.5) if sc['mo'] == 'up' else 0)
    x0, y0 = cx - vw/2, cy - vh/2
    s = vw/1080.0
    M = np.array([[1/s, 0, -x0/s], [0, 1/s, -y0/s]], np.float32)
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def compose(t):
    idx = len(scn)-1
    for i, sc in enumerate(scn):
        if sc['t0'] <= t < sc['t1']: idx = i; break
    sc = scn[idx]; fr = view(sc, t)
    if idx > 0 and t - sc['t0'] < 0.3:
        a = (t - sc['t0'])/0.3
        fr = cv2.addWeighted(fr, a, view(scn[idx-1], t), 1-a, 0)
    # light vignette
    fr = (fr.astype(np.float32)*VIG[:, :, None]).astype(np.uint8)
    for (st, en, _), im in zip(CAP, CAPIMG):
        if st <= t < en + 0.05: alpha_blit(fr, im, 0, 190)
    px = int(W*min(t, DUR)/DUR); fr[H-10:H, :px] = b.GOLD[::-1]
    if t < 0.3: fr = (fr.astype(np.float32)*(t/0.3)).astype(np.uint8)
    if t > DUR-0.4: fr = (fr.astype(np.float32)*max(0, (DUR-t)/0.4)).astype(np.uint8)
    return fr
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = np.clip(1.0 - 0.25*(((xx-W/2)/(W/2))**2 + ((yy-H/2)/(H/2))**2)*0.6, 0.6, 1.0)
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        cv2.imwrite(sys.argv[3], compose(float(sys.argv[2])))
    else:
        out = sys.argv[2]
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS),
                              '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        n = int(DUR*FPS)
        for i in range(n): p.stdin.write(compose(i/FPS).tobytes())
        p.stdin.close(); p.wait(); print('DUR', DUR)

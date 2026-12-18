#!/usr/bin/env python3
"""Short (1080x1920) for episode 2. usage: short_ep02.py still T out.jpg | render out.mp4"""
import sys, json, subprocess, textwrap
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.argv_backup = sys.argv
import importlib.util
spec = importlib.util.spec_from_file_location('b', '/home/claude/ep01/ep02/build_ep02.py')
b = importlib.util.module_from_spec(spec); sys.argv = ['x', 'none']; spec.loader.exec_module(b); sys.argv = sys.argv_backup
ST = b.ST
SW_, SH_ = 1080, 1920
FPS = 30
# segments of the long audio: (start, end)
SEG = [(0.04, 34.70), (413.36, 416.46), (453.04, 455.85)]
OFF = []; acc = 0.0
for a, e in SEG: OFF.append(acc); acc += e - a
DUR = acc + 0.5
# visual scenes in short time: (t0, image, motion)
CHK = json.load(open('/home/claude/ep01/ep02/chunks_named_v3.json'))
SCN = []
for (sa, se), o in zip(SEG, OFF):
    for k, c in enumerate(CHK):
        c0 = max(c['t0'], sa); c1 = min(c['t1'] if k+1 < len(CHK) else 1e9, se)
        if c1 - c0 > 0.35:
            SCN.append((o + c0 - sa, c['img'], 'in' if len(SCN) % 2 == 0 else 'out'))
SCN.sort()
def to_short_t(tl):
    for (a, e), o in zip(SEG, OFF):
        if a <= tl <= e: return o + (tl - a)
    return None

# caption cues from the SRT-like sentence list (long time -> short time)
CAP = []
for x in ST:
    st = to_short_t(x['start'] + 0.01)
    if st is None: continue
    en = min(to_short_t(min(x['end'], [e for (a, e) in SEG if a <= x['start'] + 0.01 <= e][0])), DUR)
    txt = x['text']
    for a_, b_ in b.__dict__.get('FIX', []): pass
    for a_, b_ in [('Vaygener', 'Wegener'), ('Kerpen', 'Köppen'), ('Hayzen', 'Heezen'), ('Koostoh', 'Cousteau'), ('Mezzosaurus', 'Mesosaurus'), ('Pan-jee-a', 'Pangaea'), ('Villoomsen', 'Villumsen')]:
        txt = txt.replace(a_, b_)
    CAP.append((st, en, txt))
json.dump(CAP, open('/home/claude/ep01/ep02/short_caps.json', 'w'))

F_CAP = ImageFont.truetype(b.INTERB if hasattr(b, 'INTERB') else '/usr/share/fonts/opentype/inter/Inter-Bold.otf', 62)
F_TOP = b.font(b.LORA, 60, "Bold")
F_SUB = b.font(b.INTER, 34)

def caption_img(txt):
    lines = textwrap.wrap(txt, 26)
    im = Image.new('RGBA', (SW_, 130 + 78*len(lines)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y = 20
    for l in lines:
        w = d.textbbox((0, 0), l, font=F_CAP)[2]
        x = (SW_ - w)//2
        for dx, dy in [(-3, 0), (3, 0), (0, -3), (0, 3), (-3, 3), (3, 3), (3, -3), (-3, -3), (0, 6)]:
            d.text((x+dx, y+dy), l, font=F_CAP, fill=(0, 0, 0, 255))
        d.text((x, y), l, font=F_CAP, fill=b.CREAM + (255,))
        y += 78
    return np.array(im)
CAPIMG = [caption_img(t) for _, _, t in CAP]

def top_img():
    im = Image.new('RGBA', (SW_, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, l in enumerate(['HE WAS RIGHT.', 'THEY SAID HE WAS WRONG.']):
        w = d.textbbox((0, 0), l, font=F_TOP)[2]
        d.text(((SW_-w)//2, 30 + i*92), l, font=F_TOP, fill=b.CREAM + (255,) if i == 0 else b.GOLD + (255,))
    d.rectangle([SW_//2-70, 235, SW_//2+70, 241], fill=b.RED + (255,))
    w = d.textbbox((0, 0), 'I WAS WRONG  ·  EP. 2  ·  ALFRED WEGENER', font=F_SUB)[2]
    d.text(((SW_-w)//2, 262), 'I WAS WRONG  ·  EP. 2  ·  ALFRED WEGENER', font=F_SUB, fill=b.CREAM + (210,))
    return np.array(im)
TOP = top_img()

def alpha_blit(fr, im, x, y, a=1.0):
    h, w = im.shape[:2]
    roi = fr[y:y+h, x:x+w].astype(np.float32)
    al = im[:, :, 3:4].astype(np.float32)/255.0*a
    fr[y:y+h, x:x+w] = (roi*(1-al) + im[:, :, 2::-1].astype(np.float32)*al).astype(np.uint8)

scn = []
for k, (t0, name, mo) in enumerate(SCN):
    t1 = SCN[k+1][0] if k+1 < len(SCN) else DUR
    scn.append(dict(t0=t0, t1=t1, name=name, mo=mo))

def fg(sc, t):
    # 16:9 foreground 1080x608 with motion
    W0, H0 = b.W, b.H
    im = b.load(sc['name'])
    u = min(max((t-sc['t0'])/max(0.1, sc['t1']-sc['t0']), 0), 1)
    z = 1.0 + 0.10*u if sc['mo'] == 'in' else 1.10 - 0.10*u
    s = (b.SW / z) / 1080.0
    vw, vh = 1080*s, 608*s
    x0 = (b.SW - vw)*0.5; y0 = (b.SH - vh)*0.5
    M = np.array([[1/s, 0, -x0/s], [0, 1/s, -y0/s]], np.float32)
    return cv2.warpAffine(im, M, (1080, 608), flags=cv2.INTER_AREA if False else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

def bg(sc, t):
    im = b.load(sc['name'])
    small = cv2.resize(im, (216, 384), interpolation=cv2.INTER_AREA)  # centered squash: crop to 9:16
    h, w = im.shape[:2]
    cw = int(h*9/16); x0 = (w-cw)//2
    crop = im[:, x0:x0+cw]
    sm = cv2.resize(crop, (108, 192), interpolation=cv2.INTER_AREA)
    sm = cv2.GaussianBlur(sm, (0, 0), 3)
    big = cv2.resize(sm, (SW_, SH_), interpolation=cv2.INTER_LINEAR)
    return (big.astype(np.float32)*0.42).astype(np.uint8)

BGC = {}
def compose(t):
    idx = 0
    for i, sc in enumerate(scn):
        if sc['t0'] <= t < sc['t1']: idx = i; break
    else: idx = len(scn)-1
    sc = scn[idx]
    if sc['name'] not in BGC: BGC[sc['name']] = bg(sc, 0)
    fr = BGC[sc['name']].copy()
    f = fg(sc, t)
    if idx > 0 and t - sc['t0'] < 0.3:
        a = (t-sc['t0'])/0.3
        p = scn[idx-1]
        if p['name'] not in BGC: BGC[p['name']] = bg(p, 0)
        fr = cv2.addWeighted(fr, a, BGC[p['name']], 1-a, 0)
        f = cv2.addWeighted(f, a, fg(p, t), 1-a, 0)
    y = 520
    fr[y:y+608] = f
    fr[y-5:y] = b.GOLD[::-1]; fr[y+608:y+613] = b.GOLD[::-1]
    alpha_blit(fr, TOP, 0, 110)
    for (st, en, _), im in zip(CAP, CAPIMG):
        if st <= t < en + 0.05:
            alpha_blit(fr, im, 0, 1290)
    px = int(SW_*min(t, DUR)/DUR)
    fr[SH_-10:SH_, :px] = b.GOLD[::-1]
    if t < 0.3: fr = (fr.astype(np.float32)*(t/0.3)).astype(np.uint8)
    if t > DUR-0.4: fr = (fr.astype(np.float32)*max(0, (DUR-t)/0.4)).astype(np.uint8)
    return fr

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        cv2.imwrite(sys.argv[3], compose(float(sys.argv[2])))
    else:
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{SW_}x{SH_}', '-r', str(FPS),
                              '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22', '-pix_fmt', 'yuv420p', sys.argv[2]], stdin=subprocess.PIPE)
        for n in range(int(DUR*FPS)):
            p.stdin.write(compose(n/FPS).tobytes())
        p.stdin.close(); p.wait()
    print('DUR', DUR)

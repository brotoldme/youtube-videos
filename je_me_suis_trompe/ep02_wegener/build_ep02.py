#!/usr/bin/env python3
"""Episode 2 (Wegener) montage. usage: build_ep02.py still T out.jpg | build_ep02.py render out.mp4"""
import sys, json, subprocess, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1920, 1080, 30
D_AUDIO = 455.967
D = D_AUDIO + 0.7
INK = (27, 26, 23); CREAM = (243, 235, 221); RED = (225, 70, 50); GOLD = (214, 178, 96)
LORA = '/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf'
LORAI = '/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf'
INTER = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
IMG = '/home/claude/ep01/ep02/img/'
ST = json.load(open('/home/claude/ep01/ep02/sent_times.json'))

def font(path, size, var=None):
    f = ImageFont.truetype(path, size)
    if var:
        try: f.set_variation_by_name(var)
        except Exception: pass
    return f

# (first sentence index, image, motion)  motion: in, out, left, right
SC = [(0,'w01','in'),(6,'w02','out'),(10,'w03','right'),(12,'w04','in'),(14,'w05','out'),(16,'w06','left'),
 (17,'w07','in'),(20,'w08','right'),(23,'w09','in'),(27,'w08','out'),(30,'w10','left'),(34,'w11','in'),
 (36,'w12','out'),(40,'w13','right'),(43,'w14','in'),(45,'w15','out'),(46,'w16','left'),(47,'w17','in'),
 (48,'w18','right'),(50,'w19','out'),(55,'w20','in'),(56,'w21','right'),(58,'w22','left'),(59,'w23','in'),
 (62,'w24','out'),(65,'w25','in'),(67,'w26','left'),(73,'w27','in'),(78,'w25','out'),(80,'w09','in'),
 (81,'w14','in'),(82,'w16','in'),(83,'w17','in'),(84,'w28','out'),(87,'w29','in'),(90,'w30','right'),
 (94,'w31','in'),(96,'w32','out'),(98,'w33','left'),(101,'w32','in'),(103,'w34','in'),(105,'w35','right'),
 (107,'w36','in'),(110,'w37','out'),(113,'w38','in'),(115,'w39','right'),(118,'w40','out'),(120,'w41','in'),
 (122,'w28','in'),(126,'w42','out'),(127,'w43','in'),(128,'w19','in'),(132,'w44','out')]
# add scene 70-72 continuation (w26 still on) -> handled by SC order (67..72 stays w26 until 73)

def tsent(i): return ST[i]['start']
scenes = []
for k, (si, name, mo) in enumerate(SC):
    t0 = max(0.0, tsent(si) - 0.12) if si > 0 else 0.0
    t1 = (max(0.0, tsent(SC[k+1][0]) - 0.12) if k+1 < len(SC) else D)
    scenes.append(dict(t0=t0, t1=t1, name=name, mo=mo))

XF = 0.30
ZOOM = 1.13
SW, SH = int(W*ZOOM)+2, int(H*ZOOM)+2
cache = {}
def load(name):
    if name in cache: return cache[name]
    im = cv2.imread(IMG + name + '.jpg')
    h, w = im.shape[:2]
    # remove paper border then force 16:9
    cx0, cy0, cx1, cy1 = int(w*0.03), int(h*0.035), int(w*0.97), int(h*0.965)
    im = im[cy0:cy1, cx0:cx1]
    h, w = im.shape[:2]
    tw = int(h*16/9)
    if tw <= w:
        x0 = (w-tw)//2; im = im[:, x0:x0+tw]
    else:
        th = int(w*9/16); y0 = (h-th)//2; im = im[y0:y0+th]
    im = cv2.resize(im, (SW, SH), interpolation=cv2.INTER_LANCZOS4)
    cache[name] = im
    return im

def scene_frame(sc, t):
    im = load(sc['name'])
    u = (t - sc['t0']) / max(0.1, sc['t1'] - sc['t0'])
    u = min(max(u, 0), 1)
    e = u*u*(3-2*u)*0.35 + u*0.65
    mo = sc['mo']
    z0, z1 = 1.00, 1.11
    if mo == 'in': z = z0 + (z1-z0)*e; fx, fy = 0.5, 0.5
    elif mo == 'out': z = z1 - (z1-z0)*e; fx, fy = 0.5, 0.5
    elif mo == 'left': z = 1.08; fx, fy = 0.60 - 0.20*e, 0.5
    else: z = 1.08; fx, fy = 0.40 + 0.20*e, 0.5
    s = (SW / z) / W  # source px per output px
    vw, vh = W*s, H*s
    x0 = (SW - vw) * fx; y0 = (SH - vh) * fy
    M = np.array([[1/s, 0, -x0/s], [0, 1/s, -y0/s]], np.float32)
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

# vignette
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
r = np.sqrt(((xx-W/2)/(W/2))**2 + ((yy-H/2)/(H/2))**2)
vig = np.clip(1.0 - 0.28*np.clip(r-0.55, 0, None)**1.6, 0.6, 1.0)
VIG = np.dstack([vig]*3).astype(np.float32)

# ---------------- overlays ----------------
def plaque(l1, l2=None, big=False):
    f1 = font(LORA, 52 if not big else 60, 'Bold'); f2 = font(INTER, 28)
    tmp = Image.new('RGBA', (10, 10)); d = ImageDraw.Draw(tmp)
    w1 = d.textbbox((0, 0), l1, font=f1)[2]
    w2 = d.textbbox((0, 0), l2, font=f2)[2] if l2 else 0
    pw = max(w1, w2) + 76; ph = 108 + (44 if l2 else 0) - (28 if not l2 else 0)
    ph = 100 if not l2 else 148
    im = Image.new('RGBA', (pw+8, ph+8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([8, 8, pw+8, ph+8], fill=(0, 0, 0, 110))
    d.rectangle([0, 0, pw, ph], fill=INK + (238,))
    d.rectangle([0, 0, 10, ph], fill=RED + (255,))
    d.rectangle([14, 6, pw-6, ph-6], outline=GOLD + (200,), width=2)
    d.text((40, 16 if l2 else 20), l1, font=f1, fill=CREAM + (255,))
    if l2: d.text((42, 86), l2, font=f2, fill=GOLD + (255,))
    return np.array(im)

def question_card():
    f = font(LORAI, 54)
    lines = ['What did you used to believe,', 'that turned out to be wrong?']
    im = Image.new('RGBA', (1500, 250), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 1499, 249], 18, fill=INK + (226,))
    d.rectangle([0, 0, 1499, 6], fill=RED + (255,))
    for i, l in enumerate(lines):
        w = d.textbbox((0, 0), l, font=f)[2]
        d.text(((1500-w)//2, 40 + i*86), l, font=f, fill=CREAM + (255,))
    return np.array(im)

TAGS = [  # (sentence idx, l1, l2, seconds)
 (11, 'ALFRED WEGENER', 'Born in Berlin, 1880', 4.5),
 (14, '1906', 'Balloon: more than 52 hours', 5),
 (43, 'MESOSAURUS', 'Freshwater reptile', 5),
 (45, 'GLOSSOPTERIS', 'Fossil fern', 4),
 (52, 'PANGAEA', 'All lands', 4.5),
 (55, '1912', 'Frankfurt lecture', 4),
 (57, '1912-13', 'First winter on the ice cap', 5),
 (62, '1915', 'The Origin of Continents and Oceans', 5),
 (67, '1926', 'New York symposium', 4.5),
 (87, 'ARTHUR HOLMES', 'Heat-driven mantle currents', 5.5),
 (92, '1930', 'Fourth Greenland expedition', 4),
 (105, 'MARIE THARP', 'Columbia University, 1950s', 5),
 (108, 'BRUCE HEEZEN', None, 3.5),
 (113, 'JACQUES COUSTEAU', None, 4),
 (118, 'HARRY HESS', '1962', 4.5),
 (120, 'VINE & MATTHEWS', '1963', 5),
 (126, 'PLATE TECTONICS', None, 4),
]
OVER = []
for si, l1, l2, sec in TAGS:
    t0 = tsent(si) + 0.15
    OVER.append(dict(t0=t0, t1=t0+sec, img=plaque(l1, l2), pos='bl'))
qt0 = tsent(135) + 0.1
OVER.append(dict(t0=qt0, t1=D-0.2, img=question_card(), pos='bc'))

def blit(frame, o, t):
    a = 1.0
    fi, fo = 0.4, 0.4
    if t < o['t0']+fi: a = (t-o['t0'])/fi
    if t > o['t1']-fo: a = min(a, (o['t1']-t)/fo)
    a = min(max(a, 0), 1)
    if a <= 0: return
    im = o['img']; h, w = im.shape[:2]
    if o['pos'] == 'bl': x, y = 70, H - 80 - h
    else: x, y = (W-w)//2, H - 90 - h
    # slide up a few px while fading in
    y += int((1-a)*14)
    roi = frame[y:y+h, x:x+w].astype(np.float32)
    al = (im[:, :, 3:4].astype(np.float32)/255.0)*a
    roi = roi*(1-al) + im[:, :, 2::-1].astype(np.float32)*al
    frame[y:y+h, x:x+w] = roi.astype(np.uint8)

def compose(t):
    # scene lookup
    idx = 0
    for i, sc in enumerate(scenes):
        if sc['t0'] <= t < sc['t1']: idx = i; break
    else:
        idx = len(scenes)-1
    sc = scenes[idx]
    fr = scene_frame(sc, t)
    # crossfade into this scene from previous
    if idx > 0 and t - sc['t0'] < XF:
        pv = scene_frame(scenes[idx-1], t)
        a = (t - sc['t0'])/XF
        fr = cv2.addWeighted(fr, a, pv, 1-a, 0)
    fr = (fr.astype(np.float32)*VIG).astype(np.uint8)
    for o in OVER:
        if o['t0']-0.05 <= t <= o['t1']+0.05: blit(fr, o, t)
    # progress bar
    px = int(W * min(t, D)/D)
    fr[H-7:H, :] = (fr[H-7:H, :].astype(np.float32)*0.45).astype(np.uint8)
    fr[H-7:H, :px] = GOLD[::-1]
    # fade in/out
    if t < 0.5: fr = (fr.astype(np.float32)*(t/0.5)).astype(np.uint8)
    if t > D-0.6: fr = (fr.astype(np.float32)*max(0, (D-t)/0.6)).astype(np.uint8)
    return fr

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        cv2.imwrite(sys.argv[3], compose(float(sys.argv[2])), [cv2.IMWRITE_JPEG_QUALITY, 90])
    else:
        out = sys.argv[2]
        a0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0
        a1 = float(sys.argv[4]) if len(sys.argv) > 4 else D
        n0, n1 = int(a0*FPS), int(a1*FPS)
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}',
                              '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24',
                              '-pix_fmt', 'yuv420p', '-r', str(FPS), out], stdin=subprocess.PIPE)
        for n in range(n0, n1):
            p.stdin.write(compose(n/FPS).tobytes())
            if n % 300 == 0: print('frame', n, '/', n1, flush=True)
        p.stdin.close(); p.wait()

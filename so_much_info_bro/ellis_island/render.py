#!/usr/bin/env python3
"""Rendu Ellis Island : python3 render.py <chunk> [--bench]. Chunks de 10 scènes, reprise possible."""
import json, os, sys, subprocess, time
sys.path.insert(0, '/home/claude/work/ellis')
from photo_zoom import ZoomShot
from PIL import Image, ImageDraw, ImageFont, ImageChops

IMG = '/home/claude/youtube-videos/so_much_info_bro/ellis_island/'
OUT = '/home/claude/work/ellis/out/'
T = json.load(open('/home/claude/work/ellis/timing.json'))
SC = T['scenes']
FPS = 30
XF = 15            # fondu 15 images
H = XF // 2        # 7

# bornes contiguës : la fin d'une scène = début de la suivante (la pause entre sections va à la scène précédente)
F0 = [round(s['a'] * FPS) for s in SC]
F0[0] = 0
F1 = F0[1:] + [round(T['total'] * FPS)]
N = len(SC)
TOTAL = F1[-1]

PLANS = ['zin', 'panr', 'zout', 'panl']


OVR = {7: 'zin', 21: 'zout'}


def plan(i):
    p = OVR.get(i, PLANS[i % 4])
    if p == 'zin':
        return dict(zoom=(1.0, 1.06), pan=(0.5, 0.5, 0.5, 0.5))
    if p == 'zout':
        return dict(zoom=(1.06, 1.0), pan=(0.5, 0.5, 0.5, 0.5))
    if p == 'panr':
        return dict(zoom=(1.10, 1.10), pan=(0.15, 0.5, 0.85, 0.5))
    return dict(zoom=(1.10, 1.10), pan=(0.85, 0.5, 0.15, 0.5))


_cache = {}


def shot(i):
    if i not in _cache:
        if len(_cache) > 3:
            _cache.pop(next(iter(_cache)))
        n = (F1[i] + H + 1) - (F0[i] - H)
        pl = plan(i)
        _cache[i] = ZoomShot(f"{IMG}s{SC[i]['id']:02d}.jpg", mode='uhd', nframes=n, **pl)
    return _cache[i]


def sframe(i, t):
    j = t - (F0[i] - H)
    s = shot(i)
    j = max(0, min(s.n - 1, j))
    return s.frame(j)


# étiquettes de jour
LABELS = {1: 'DAY 1  ·  THE STAIRS', 2: 'DAY 2  ·  HELD BACK', 3: 'DAY 3  ·  THE KISSING POST', 4: 'DAY 4  ·  HESTER STREET',
          5: 'DAY 5  ·  THE JOB', 6: 'DAY 6  ·  THE MACHINE', 7: 'DAY 7  ·  PAYDAY'}
LAB = {}
font = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf', 170)


def label_img(txt):
    im = Image.new('RGBA', (3840, 2160), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x, y = 150, 130
    bb = d.textbbox((x, y), txt, font=font, stroke_width=10)
    d.rounded_rectangle((bb[0] - 40, bb[1] - 30, bb[2] + 40, bb[3] + 40), 30, fill=(0, 0, 0, 150))
    d.text((x, y), txt, font=font, fill=(255, 255, 255, 255), stroke_width=10, stroke_fill=(0, 0, 0, 255))
    return im


for k, v in LABELS.items():
    first = [i for i, s in enumerate(SC) if s['sec'] == k][0]
    LAB[first] = (F0[first], label_img(v))
LAB_DUR = round(3.6 * FPS)


def apply_label(img, t):
    for i, (f, lim) in LAB.items():
        a0 = f + 4
        if a0 <= t < a0 + LAB_DUR:
            u = t - a0
            al = min(1.0, u / 9, (LAB_DUR - u) / 9)
            if al <= 0:
                return img
            l = lim.copy()
            if al < 1:
                r, g, b, a = l.split()
                a = a.point(lambda p: int(p * al))
                l = Image.merge('RGBA', (r, g, b, a))
            img = img.convert('RGBA')
            img.alpha_composite(l)
            return img.convert('RGB')
    return img


def scene_of(t):
    for i in range(N):
        if F0[i] <= t < F1[i]:
            return i
    return N - 1


def out_frame(t):
    s = scene_of(t)
    if s + 1 < N and t >= F1[s] - H:
        a = (t - (F1[s] - H) + 0.5) / XF
        img = Image.blend(sframe(s, t), sframe(s + 1, t), a)
    elif s > 0 and t < F0[s] + H + 1:
        a = (t - (F0[s] - H) + 0.5) / XF
        img = Image.blend(sframe(s - 1, t), sframe(s, t), a)
    else:
        img = sframe(s, t)
    return apply_label(img, t)


def render_chunk(c):
    a = c * 10
    b = min(N, a + 10)
    out = f"{OUT}chunk_{c:02d}.mp4"
    if os.path.exists(out):
        print('exists', out)
        return
    t0, t1 = F0[a], (F1[b - 1])
    tmp = out + '.part.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '3840x2160', '-r', '30',
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    st = time.time()
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(2) as ex:
        for k, img in enumerate(ex.map(out_frame, range(t0, t1))):
            p.stdin.write(img.tobytes())
            if k % 300 == 0:
                print(c, k, t1 - t0, round(time.time() - st), flush=True)
    p.stdin.close()
    p.wait()
    os.rename(tmp, out)
    print('done', out, round(time.time() - st), 's', flush=True)


if __name__ == '__main__':
    if sys.argv[1] == '--bench':
        st = time.time()
        for t in (100, 101, 102, 103, 104, 105, 106, 107):
            out_frame(t)
        print((time.time() - st) / 8, 's/frame')
    else:
        for c in sys.argv[1:]:
            render_chunk(int(c))

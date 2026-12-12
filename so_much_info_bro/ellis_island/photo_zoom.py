#!/usr/bin/env python3
"""photo_zoom.py : outil d'animation de photo sans tremblement (règle du 1er déc. 2026), avec mode uhd (3840x2160).
Fenêtre calculée en nombres DÉCIMAUX et rééchantillonnée (Lanczos, Pillow resize(box=...)) : mouvement continu au sous-pixel.
Modes : long (1920x1080, base 5760x3240), short (1080x1920, base 4320x7680), uhd (3840x2160, base 7680x4320).
Petites sources (zone visible < 83 % de la sortie) : rapport de zoom max/min plafonné à 1,06 + netteté légère.
"""
import argparse, json, os, subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageFilter, ImageOps

SIZES = {"long": (1920, 1080, 5760, 3240), "short": (1080, 1920, 4320, 7680), "uhd": (3840, 2160, 7680, 4320)}
SMALL_RATIO = 1600 / 1920
VERY_SOFT_RATIO = 1000 / 1920
SMALL_MAX_ZOOM_RATIO = 1.06
BIG_MAX_ZOOM = 1.25
FPS = 30


def _ease(u):
    return u * u * (3 - 2 * u)


class ZoomShot:
    def __init__(self, path, dur=None, mode="long", zoom=(1.0, 1.08), pan=(0.5, 0.5, 0.5, 0.5), focus=(0.5, 0.5),
                 easing=True, fps=FPS, nframes=None):
        if mode not in SIZES:
            raise ValueError("mode = long, short ou uhd")
        self.W, self.H, self.BW, self.BH = SIZES[mode]
        self.fps, self.easing = fps, easing
        self.n = nframes if nframes else max(2, round(dur * fps))
        im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
        sw, sh = im.size
        ar = self.W / self.H
        if sw / sh > ar:
            cw, ch = sh * ar, sh
        else:
            cw, ch = sw, sw / ar
        x0 = (sw - cw) * focus[0]
        y0 = (sh - ch) * focus[1]
        crop = im.crop((round(x0), round(y0), round(x0) + int(cw), round(y0) + int(ch)))
        cw, ch = crop.size
        ref_w = 1920 if mode != "uhd" else 1920       # seuils de « petite source » en pixels d'origine
        ref_h = 1080
        small = cw < SMALL_RATIO * ref_w or ch < SMALL_RATIO * ref_h
        very_soft = cw < VERY_SOFT_RATIO * ref_w
        z0, z1 = zoom
        lo, hi = min(z0, z1), max(z0, z1)
        cap = SMALL_MAX_ZOOM_RATIO if small else BIG_MAX_ZOOM / lo
        if hi / lo > cap:
            hi = lo * cap
            z0, z1 = (lo, hi) if z0 <= z1 else (hi, lo)
        self.z0, self.z1, self.pan = z0, z1, pan
        base = crop.resize((self.BW, self.BH), Image.LANCZOS)
        if small:
            radius = 0.7 * self.BW / cw
            base = base.filter(ImageFilter.UnsharpMask(radius=radius, percent=60, threshold=2))
        self.base = base
        self.meta = {"file": os.path.basename(path), "src_px": [sw, sh], "visible_src_px": [cw, ch], "mode": mode,
                     "frames": self.n, "zoom": [round(z0, 4), round(z1, 4)], "small_source": small,
                     "very_soft": very_soft, "sharpened": small}

    def window(self, i):
        u = i / (self.n - 1)
        if self.easing:
            u = _ease(u)
        z = self.z0 + (self.z1 - self.z0) * u
        w, h = self.BW / z, self.BH / z
        fx = self.pan[0] + (self.pan[2] - self.pan[0]) * u
        fy = self.pan[1] + (self.pan[3] - self.pan[1]) * u
        x0 = (self.BW - w) * fx
        y0 = (self.BH - h) * fy
        return (x0, y0, x0 + w, y0 + h)

    def frame(self, i):
        return self.base.resize((self.W, self.H), Image.LANCZOS, box=self.window(i))

    def frames(self, workers=None):
        workers = workers or min(8, os.cpu_count() or 2)
        with ThreadPoolExecutor(workers) as ex:
            for s in range(0, self.n, 16):
                yield from ex.map(self.frame, range(s, min(s + 16, self.n)))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("photo"); ap.add_argument("out")
    ap.add_argument("--dur", type=float, required=True)
    ap.add_argument("--mode", default="long", choices=list(SIZES))
    ap.add_argument("--zoom", type=float, nargs=2, default=(1.0, 1.08))
    ap.add_argument("--pan", type=float, nargs=4, default=(0.5, 0.5, 0.5, 0.5))
    a = ap.parse_args()
    shot = ZoomShot(a.photo, a.dur, a.mode, tuple(a.zoom), tuple(a.pan))
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{shot.W}x{shot.H}",
                          "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", a.out],
                         stdin=subprocess.PIPE)
    for img in shot.frames():
        p.stdin.write(img.tobytes())
    p.stdin.close(); p.wait()
    print(json.dumps(shot.meta))

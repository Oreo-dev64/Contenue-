"""Shared helpers for videos 52-54 (customer reviews, sneaker stock, Apple stock): source-video frame access,
phone/story cards, star rows, soft sound design and the render/preview loop."""
import math, os, subprocess, wave, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from dark import SCR, WHITE, RED, VIGN, GRAIN
from division import W, H, FPS, SR, rounded, fit_w, paste, font

SRC = os.path.join(SCR, 'b3', 'src')
FR = os.path.join(SCR, 'b3', 'frames')


def extract(name, fps=30):
    """Dump a source clip to JPEG frames once (muted, 720x1280)."""
    d = os.path.join(FR, name.split('.')[0])
    if not os.path.isdir(d) or not os.listdir(d):
        os.makedirs(d, exist_ok=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(SRC, name), '-vf', f'fps={fps},scale=720:1280',
                        '-q:v', '3', os.path.join(d, '%05d.jpg')], check=True)
    return d, len(os.listdir(d))


class Clip:
    def __init__(self, name):
        self.dir, self.n = extract(name)

    @functools.lru_cache(maxsize=64)
    def frame(self, i):
        i = max(0, min(self.n - 1, i))
        return Image.open(os.path.join(self.dir, f'{i + 1:05d}.jpg')).convert('RGB')

    def at(self, s, speed=1.0):
        return self.frame(int(s * speed * 30))


def grade(im, dark=0.85, sat=1.05, warm=(1.0, 1.0, 1.0)):
    a = np.asarray(im).astype(np.float32) / 255
    g = a.mean(axis=2, keepdims=True)
    a = g + (a - g) * sat
    a = a * np.array(warm, np.float32) * dark
    a = np.clip((a - 0.5) * 1.08 + 0.5, 0, 1)
    return Image.fromarray((a * 255).astype(np.uint8))


def phone_card(im, w, r=46, rim=(255, 255, 255), glow_col=None, glow=0.6, border=6):
    """Rounded 'story' card with a thin rim and an optional coloured halo."""
    c = rounded(fit_w(im, w), r)
    pad = 90
    out = Image.new('RGBA', (c.width + 2 * pad, c.height + 2 * pad), (0, 0, 0, 0))
    m = Image.new('L', out.size, 0); m.paste(c.getchannel('A'), (pad, pad))
    if glow_col:
        g = Image.new('RGBA', out.size, glow_col + (255,))
        g.putalpha(m.filter(ImageFilter.GaussianBlur(50)).point(lambda v: int(v * glow)))
        out.alpha_composite(g)
    sh = Image.new('RGBA', out.size, (0, 0, 0, 255)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * 0.7)))
    out.alpha_composite(sh, (0, 24))
    out.alpha_composite(c, (pad, pad))
    d = ImageDraw.Draw(out)
    d.rounded_rectangle([pad, pad, pad + c.width - 1, pad + c.height - 1], r, outline=rim + (90,), width=border)
    return out


def star(d, cx, cy, r, col):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=col)


def stars(img, t, t0, cx, cy, r, col, n=5, gap=None):
    gap = gap or r * 2.4
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(n):
        p = min(1, max(0, (t - t0 - i * 0.07) / 0.2))
        if p <= 0: continue
        s = r * (1 + 0.5 * math.sin(math.pi * p)) * p
        star(d, cx + (i - (n - 1) / 2) * gap, cy, s, col + (255,))
    g = lay.filter(ImageFilter.GaussianBlur(12))
    img.alpha_composite(g); img.alpha_composite(lay)


def caption(text, sz, col=WHITE, bg=(0, 0, 0), a_bg=170, padx=30, pady=16):
    f = font(sz, 'InterDisplay-Bold')
    tw = f.getlength(text)
    im = Image.new('RGBA', (int(tw + 2 * padx), int(sz * 1.3 + 2 * pady)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, im.height - 1], 18, fill=bg + (a_bg,))
    d.text((im.width / 2, im.height / 2), text, font=f, fill=col, anchor='mm')
    return im


# ------------------------------------------------------------------ sound
def tt(d):
    return np.arange(int(d * SR)) / SR


def whoosh(d=0.5, seed=1):
    x = np.random.default_rng(seed).standard_normal(int(d * SR))
    y = np.convolve(x, np.ones(40) / 40, 'same')
    return y * np.sin(np.pi * np.linspace(0, 1, len(y))) ** 2 * 3


def impact():
    x = tt(0.8); return np.sin(2 * np.pi * (48 + 40 * np.exp(-x * 20)) * x) * np.exp(-x * 5)


def tick(f=2400):
    x = tt(0.05); return np.sin(2 * np.pi * f * x) * np.exp(-x * 90)


def bleep(d=0.4, f=1000):
    x = tt(d); e = np.minimum(1, np.minimum(x / 0.005, (d - x) / 0.005)); return np.sin(2 * np.pi * f * x) * e


def pop():
    x = tt(0.12); return np.sin(2 * np.pi * (700 - 2500 * x) * x) * np.exp(-x * 40)


def mixer(dur):
    n = int(dur * SR); out = np.zeros(n)
    def add(t0, sig, g):
        i = int(t0 * SR); j = min(n, i + len(sig)); out[i:j] += sig[:j - i] * g
    return out, add


# ------------------------------------------------------------------ run
def finish(img, t):
    img.alpha_composite(VIGN)
    img.alpha_composite(GRAIN[int(t * FPS) % 4])
    return img.convert('RGB')


def run(name, render, sfx, vo, dur):
    prev = os.environ.get('PREVIEW')
    if prev:
        ts = [float(x) for x in prev.split(',')]
        th = [render(x).resize((270, 480)) for x in ts]
        sh = Image.new('RGB', (270 * min(8, len(th)), 480 * math.ceil(len(th) / 8)))
        for i, im in enumerate(th): sh.paste(im, ((i % 8) * 270, (i // 8) * 480))
        p = os.path.join(SCR, f'preview_{name}.jpg'); sh.save(p); print('preview', p); return
    out = os.environ.get('OUT', os.path.join(SCR, f'{name}.mp4'))
    wav = os.path.join(SCR, f'{name}_sfx.wav')
    with wave.open(wav, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(sfx(), -1, 1) * 32767).astype(np.int16).tobytes())
    af = ('[1:a]volume=0.5[s];[2:a]apad[v];[v][s]amix=inputs=2:duration=first:normalize=0,'
          'loudnorm=I=-14:TP=-1.5:LRA=11[a]')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
           '-i', '-', '-i', wav, '-i', vo, '-filter_complex', af, '-map', '0:v', '-map', '[a]', '-t', str(dur),
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
           '-movflags', '+faststart', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)):
        p.stdin.write(render(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('done', out)

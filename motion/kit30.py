"""Native TikTok style for the monkey account.

Full-bleed real stock footage (or photos) with slow push-in, zoom punch and flash on every cut,
big white Anton captions with a black outline and the spoken word in yellow, a white TikTok-style
hook box at the top, the monkey as a bordered reaction sticker, price stickers that get struck out.
"""
import functools
import glob
import math
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from division import W, H, FPS, SR
from b3common import mixer, run, SCR
import singe
from kit28 import (k, eo, spring, sticker, product, put, words, vo_path, badge, rrect, price_sticker,
                   RED, WHITE, INK, CREAM, LIME)
import kit29  # noqa: F401  registers extra cut keys (kset, jog_old, items)

YEL = (255, 222, 40)
CLIPS = os.path.join(SCR, 'clips2')
FONTS = os.path.join(SCR, 'fonts')
IMGS = {
    'colis': os.path.join(SCR, 'haul', 'colis_blur.jpg'),
    'set': os.path.join(SCR, 'haul', 'h8396_clean.jpg'),
}


@functools.lru_cache(None)
def font(name, sz):
    return ImageFont.truetype(os.path.join(FONTS, name + '.ttf'), sz)


@functools.lru_cache(None)
def stroke_word(txt, sz, col, st=11):
    f = font('Anton', sz)
    l, tp, r, b = f.getbbox(txt, stroke_width=st)
    im = Image.new('RGBA', (r - l + 8, b - tp + 8), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((4 - l, 4 - tp), txt, font=f, fill=col, stroke_width=st, stroke_fill=(0, 0, 0))
    return im


@functools.lru_cache(None)
def hook_box(txt, sz=58):
    """White rounded box, black text, like TikTok's native text tool. '|' splits lines."""
    f = font('ArchivoBlack', sz)
    lines = txt.split('|')
    ws = [f.getlength(x) for x in lines]
    asc, desc = f.getmetrics()
    lh = asc + desc
    w = int(max(ws)) + 70
    h = lh * len(lines) + 40
    im = rrect(w, h, WHITE, 26).copy()
    d = ImageDraw.Draw(im)
    for j, x in enumerate(lines):
        d.text(((w - ws[j]) / 2, 20 + j * lh), x, font=f, fill=INK)
    return im


@functools.lru_cache(None)
def _vignette():
    y, x = np.mgrid[0:H, 0:W]
    r = np.sqrt(((x - W / 2) / (W * 0.75)) ** 2 + ((y - H / 2) / (H * 0.7)) ** 2)
    a = np.clip((r - 0.35) * 1.3, 0, 1) * 200
    out = np.zeros((H, W, 4), np.uint8)
    out[..., 3] = a.astype(np.uint8)
    return Image.fromarray(out, 'RGBA')


@functools.lru_cache(None)
def clip_files(name):
    return sorted(glob.glob(os.path.join(CLIPS, name, '*.jpg')))


@functools.lru_cache(maxsize=64)
def _clip_frame(name, i):
    return Image.open(clip_files(name)[i]).convert('RGB')


@functools.lru_cache(None)
def _photo(key):
    im = Image.open(IMGS[key]).convert('RGB')
    a = np.array(im.convert('L'))
    rows = np.where(a.mean(1) > 12)[0]; cols = np.where(a.mean(0) > 12)[0]
    return im.crop((int(cols[0]) + 4, int(rows[0]) + 4, int(cols[-1]) - 4, int(rows[-1]) - 4))


@functools.lru_cache(None)
def _blur_still(name):
    fs = clip_files(name)
    im = Image.open(fs[len(fs) // 2]).convert('RGB').resize((W, H), Image.BICUBIC)
    im = im.filter(ImageFilter.GaussianBlur(28))
    return Image.blend(im, Image.new('RGB', (W, H), (10, 10, 14)), 0.45)


def cover(im, sc, ox=0.0, oy=0.0):
    """Scale an image to cover the frame times sc, crop with a fractional offset (-1..1)."""
    s = max(W / im.width, H / im.height) * sc
    iw, ih = round(im.width * s), round(im.height * s)
    big = im.resize((iw, ih), Image.BICUBIC)
    x = (iw - W) / 2 * (1 + ox)
    y = (ih - H) / 2 * (1 + oy)
    return big.crop((round(x), round(y), round(x) + W, round(y) + H))


# ------------------------------------------------------------------ captions
def chunks(ws):
    out, cur = [], []
    for a, w in ws:
        cur.append((a, w))
        n = sum(len(x) + 1 for _, x in cur)
        if len(cur) >= 3 or n > 12 or w[-1] in '.?!,:…':
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out


class BigCaps:
    def __init__(self, ws, y=1230):
        self.cs, self.y = chunks(ws), y

    def draw(self, img, t):
        idx = None
        for j, c in enumerate(self.cs):
            if c[0][0] - 0.05 <= t: idx = j
        if idx is None: return
        cur = self.cs[idx]
        end = self.cs[idx + 1][0][0] - 0.05 if idx + 1 < len(self.cs) else cur[-1][0] + 1.0
        if t > end: return
        txts = [w.strip('.,:;') or w for _, w in cur]
        tot = sum(len(x) for x in txts) + len(txts)
        sz = 150 if tot <= 8 else (126 if tot <= 12 else 108)
        ims = []
        for (a, w), x in zip(cur, txts):
            ims.append(stroke_word(x, sz, YEL if t >= a - 0.03 and (t < a + 0.6 or (a, w) == cur[-1]) else WHITE))
        act = max([j for j, (a, _) in enumerate(cur) if t >= a - 0.03] or [0])
        ims = [stroke_word(x, sz, YEL if j == act else WHITE) for j, x in enumerate(txts)]
        sp = int(sz * 0.18)
        tw = sum(i.width for i in ims) + sp * (len(ims) - 1)
        lay = Image.new('RGBA', (tw, max(i.height for i in ims)), (0, 0, 0, 0))
        x = 0
        for im in ims:
            lay.alpha_composite(im, (x, lay.height - im.height)); x += im.width + sp
        s = 0.7 + 0.3 * spring(t - cur[0][0] + 0.05, 16, 9)
        put(img, lay, 540, self.y, s * min(1.0, 1000 / lay.width), 0)


# ------------------------------------------------------------------ engine
class Native:
    """segs: (t0, dict). dict keys:
    bg: 'clip:<name>' | 'img:<key>' | 'blur:<clip>' (frosted, for products)
    top: hook-box text ('|' = new line)   prod: product key   ph: product height
    price: (txt, sub, t_show, t_strike or None)   mon: (pose, x, y, h, t)
    big: (txt, t, colour) giant word   shake: [t]   ox, oy: pan offset"""

    def __init__(self, name, dur, segs, top=None):
        self.name, self.dur = name, dur
        self.segs = sorted(segs, key=lambda s: s[0])
        self.caps = BigCaps(words(name))
        self.env = singe.vo_env(vo_path(name, '.mp3'))
        self.top = top

    def seg(self, t):
        i = 0
        for j, s in enumerate(self.segs):
            if t >= s[0]: i = j
        return i

    def bg(self, img_t, t, t0, a):
        kind, key = a['bg'].split(':')
        dt = t - t0
        punch = 1 + 0.16 * (1 - eo(min(1, dt / 0.32)))
        drift = 1.04 + 0.025 * dt
        sh = 0.0
        for ts in a.get('shake', []):
            if 0 <= t - ts < 0.35: sh = 18 * (1 - (t - ts) / 0.35)
        if kind == 'clip':
            fs = clip_files(key)
            i = (int(dt * FPS) + a.get('f0', 0)) % len(fs)
            base = cover(_clip_frame(key, i), punch * drift, a.get('ox', 0), a.get('oy', 0))
        elif kind == 'img':
            p = _photo(key)
            ox = a.get('ox', 0) + 0.5 * math.sin(dt * 0.6)
            base = cover(p, punch * (drift + 0.04), ox, a.get('oy', 0))
        else:
            base = _blur_still(key)
            if punch > 1.001: base = cover(base, punch)
        if sh:
            base = base.transform(base.size, Image.AFFINE, (1, 0, sh * math.sin(t * 90), 0, 1, sh * math.cos(t * 70)))
        img = base.convert('RGBA')
        dk = a.get('dark', 0.22)
        if dk: img.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255 * dk))))
        img.alpha_composite(_vignette())
        return img

    def render(self, t):
        i = self.seg(t)
        t0, a = self.segs[i]
        img = self.bg(t, t, t0, a)
        dt = t - t0
        if a.get('prod'):
            s = spring(dt - 0.05, 10, 6)
            put(img, product(a['prod'], a.get('ph', 820)), 540, a.get('py', 800) + 10 * math.sin(2.2 * t), s,
                -3 + 2 * math.sin(1.3 * t))
        if a.get('price'):
            txt, sub, ts, tk = a['price']
            if t >= ts:
                ps = put_price(img, txt, sub, t, ts, tk, a.get('pp', (760, 640)))
        if a.get('big'):
            txt, tb, col = a['big']
            if t >= tb:
                s = spring(t - tb, 12, 6)
                bw = stroke_word(txt, 330, col, 16)
                put(img, bw, 540, a.get('by', 760), s * min(1.0, 840 / bw.width), -4)
        if a.get('mon'):
            pose, mx, my, mh, mt = a['mon']
            if t >= mt:
                s = spring(t - mt, 11, 6)
                rot = (5 if mx > 540 else -5) + 3 * math.sin(2 * math.pi * 0.8 * (t - mt))
                put(img, sticker(pose, mh), mx, my + 6 * math.sin(3 * t), s, rot)
        top = a.get('top', self.top)
        if top:
            s = spring(dt + (0.3 if a.get('top') is None else 0), 14, 8) if i else min(1.0, 0.75 + t * 3)
            put(img, hook_box(top), 540, 330, max(0.0, s))
        self.caps.draw(img, t)
        badge(img, t, self.env, a.get('pose', 'shaka'), YEL, cx=118, cy=150, r=72)
        if i and dt < 0.07:  # flash on cut
            img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(150 * (1 - dt / 0.07)))))
        return img.convert('RGB')

    def sfx(self):
        out, add = mixer(self.dur)
        rng = np.random.default_rng(3)

        def whoosh(d=0.3):
            n = int(d * SR); x = np.arange(n) / n
            nz = np.convolve(rng.standard_normal(n), np.ones(18) / 18, 'same')
            return nz * 3 * np.sin(np.pi * x) ** 2

        def boom(d=0.45):
            x = np.arange(int(d * SR)) / SR
            f = 45 + 90 * np.exp(-x * 25)
            return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 7)

        def pop(f0=1100, f1=300, d=0.09):
            x = np.arange(int(d * SR)) / SR
            f = f1 + (f0 - f1) * np.exp(-x * 40)
            return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 30)

        def ding(f=1760, d=0.5):
            x = np.arange(int(d * SR)) / SR
            return (np.sin(2 * np.pi * f * x) + 0.4 * np.sin(2 * np.pi * f * 2 * x)) * np.exp(-x * 8)

        def scratch(d=0.22):
            x = np.arange(int(d * SR)) / SR
            return np.sign(np.sin(2 * np.pi * (300 - 900 * x) * x * 6)) * np.exp(-x * 9) * 0.5

        for i, (t0, a) in enumerate(self.segs):
            if i:
                add(max(0, t0 - 0.12), whoosh(), 0.14)
                add(t0, boom(), 0.32)
            if a.get('mon'): add(a['mon'][4], pop(), 0.12)
            if a.get('prod'): add(t0 + 0.05, pop(800, 200, 0.12), 0.12)
            if a.get('price'):
                add(a['price'][2], ding(), 0.1)
                if a['price'][3]: add(a['price'][3], scratch(), 0.16)
            if a.get('big'): add(max(0.0, a['big'][1]), boom(0.35), 0.28)
            for ts in a.get('shake', []): add(ts, boom(0.3), 0.25)
        return out

    def run(self):
        run(self.name, self.render, self.sfx, vo_path(self.name, '.mp3'), self.dur)


def put_price(img, txt, sub, t, ts, tk, pos):
    st = price_sticker(txt, sub, RED if not tk else (40, 40, 46)).copy()
    if tk and t >= tk:
        p = eo(min(1, (t - tk) / 0.18))
        d = ImageDraw.Draw(st)
        d.line([(30, st.height * 0.72), (30 + (st.width - 60) * p, st.height * 0.38)], fill=RED, width=16)
    s = spring(t - ts, 11, 6)
    put(img, st, pos[0], pos[1], s * 1.1, -8)
    return s

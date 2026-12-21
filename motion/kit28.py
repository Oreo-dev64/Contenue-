"""Motion-design engine for the monkey account (smooth, flat pop style), separate look from kit26 and kit27.
Solid saturated colour fields with circular reveals between scenes, drifting dot grid and rotating dashed rings,
Unbounded typography revealed word by word from a mask with a spring, product on a colour disc, price stickers
that count up, progress rings, rounded buttons, a round talking-monkey badge and soft whoosh/pop SFX."""
import functools
import json
import math
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from division import W, H, FPS, SR
from b3common import mixer, run, SCR
import singe
from kit24 import cut, CUTS
from kit26 import SET_PATH

CUTS['rd'] = SET_PATH
UNB = os.path.join(SCR, 'fonts', 'Unbounded.ttf')
VO = os.path.join(SCR, 'dl_vo25')

BLUE = (38, 66, 255)
CREAM = (246, 239, 226)
ORANGE = (255, 92, 40)
LIME = (205, 245, 70)
PINK = (255, 122, 190)
INK = (20, 20, 26)
WHITE = (255, 255, 255)
GREEN = (40, 200, 110)
RED = (240, 50, 60)
# scene colour themes: background, accent, text
THEMES = {
    'blue': (BLUE, LIME, CREAM),
    'cream': (CREAM, BLUE, INK),
    'orange': (ORANGE, CREAM, INK),
    'lime': (LIME, BLUE, INK),
    'pink': (PINK, INK, INK),
    'ink': (INK, ORANGE, CREAM),
    'red': (RED, INK, CREAM),
}


# ------------------------------------------------------------------ easing
def k(t, t0, d):
    return max(0.0, min(1.0, (t - t0) / d)) if d > 0 else float(t >= t0)


def eo(x):
    return 1 - (1 - x) ** 3


def eio(x):
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def spring(dt, f=9.0, z=5.0):
    """0 at dt<=0, overshoots then settles to 1."""
    if dt <= 0: return 0.0
    return 1 - math.exp(-z * dt) * math.cos(f * dt)


def mix(a, b, p):
    return tuple(int(a[i] + (b[i] - a[i]) * p) for i in range(3))


# ------------------------------------------------------------------ type
@functools.lru_cache(None)
def uf(sz, w='Black'):
    f = ImageFont.truetype(UNB, sz)
    f.set_variation_by_name(w)
    return f


@functools.lru_cache(None)
def word_im(txt, sz, col, w='Black'):
    f = uf(sz, w)
    l, _, r, _ = f.getbbox(txt)
    asc, desc = f.getmetrics()
    im = Image.new('RGBA', (r - l + 6, asc + desc), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((3 - l, 0), txt, font=f, fill=col)
    return im


def fit_size(txt, sz, maxw=960, w='Black'):
    f = uf(sz, w)
    tw = f.getlength(txt)
    return sz if tw <= maxw else max(20, int(sz * maxw / tw))


@functools.lru_cache(None)
def rrect(w, h, col, r=None, a=255):
    """Anti-aliased rounded rectangle (drawn at 2x)."""
    w, h = max(2, int(w)), max(2, int(h))
    r = h // 2 if r is None else r
    big = Image.new('RGBA', (w * 2, h * 2), (0, 0, 0, 0))
    ImageDraw.Draw(big).rounded_rectangle([0, 0, w * 2 - 1, h * 2 - 1], r * 2, fill=col + (a,))
    return big.resize((w, h), Image.LANCZOS)


def line(img, t, t0, txt, sz, col, cy, hl=None, stagger=0.06, w='Black', cx=540):
    """One line of words, each sliding up out of a mask with a spring; optional highlight pill wiping in."""
    sz = fit_size(txt, sz, 960 if not hl else 900, w)
    ws = txt.split(' ')
    ims = [word_im(x, sz, col, w) for x in ws]
    sp = int(sz * 0.28)
    tw = sum(i.width for i in ims) + sp * (len(ims) - 1)
    h = ims[0].height
    x = cx - tw // 2
    y = int(cy - h / 2)
    if hl and t >= t0 + 0.1:
        p = eo(k(t, t0 + 0.1, 0.35))
        pad = int(sz * 0.35)
        pw = int((tw + pad * 2) * p)
        if pw > 4:
            img.alpha_composite(rrect(pw, h + int(sz * 0.15), hl, int(sz * 0.3)), (x - pad, y - int(sz * 0.02)))
    for j, im in enumerate(ims):
        s = spring(t - (t0 + stagger * j), 8, 6)
        if s > 0:
            dy = int((1 - s) * h * 1.05)
            if dy < h:
                if dy >= 0:
                    img.alpha_composite(im.crop((0, 0, im.width, h - dy)), (x, y + dy))
                else:
                    img.alpha_composite(im, (x, max(0, y + dy)))
        x += im.width + sp
    return h


# ------------------------------------------------------------------ shapes
def _box(cx, cy, r):
    x0, x1 = max(0, int(cx - r - 2)), min(W, int(cx + r + 3))
    y0, y1 = max(0, int(cy - r - 2)), min(H, int(cy + r + 3))
    return x0, x1, y0, y1


def disc(img, cx, cy, r, col, a=1.0):
    if r <= 0.5 or a <= 0: return
    x0, x1, y0, y1 = _box(cx, cy, r)
    if x1 <= x0 or y1 <= y0: return
    yy, xx = np.ogrid[y0:y1, x0:x1]
    m = np.clip(r - np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) + 0.5, 0, 1) * a
    lay = Image.new('RGBA', (x1 - x0, y1 - y0), col + (0,))
    lay.putalpha(Image.fromarray((m * 255).astype(np.uint8)))
    img.alpha_composite(lay, (x0, y0))


def ring(img, cx, cy, r, wd, col, dashes=0, rot=0.0, frac=1.0, a=1.0):
    """AA ring; optional dashes, rotation (turns) and a partial sweep from 12 o'clock (frac)."""
    if r <= 1 or a <= 0 or frac <= 0: return
    x0, x1, y0, y1 = _box(cx, cy, r + wd)
    if x1 <= x0 or y1 <= y0: return
    yy, xx = np.ogrid[y0:y1, x0:x1]
    dx, dy = xx - cx, yy - cy
    d = np.sqrt(dx ** 2 + dy ** 2)
    m = np.clip(wd / 2 - np.abs(d - r) + 0.5, 0, 1)
    if dashes or frac < 1:
        ang = (np.arctan2(dx, -dy) / (2 * math.pi)) % 1.0       # 0 at top, clockwise
        if dashes:
            m = m * ((((ang + rot) * dashes) % 1.0) < 0.55)
        if frac < 1:
            m = m * (ang <= frac)
    lay = Image.new('RGBA', (x1 - x0, y1 - y0), col + (0,))
    lay.putalpha(Image.fromarray((m * 255 * a).astype(np.uint8)))
    img.alpha_composite(lay, (x0, y0))


@functools.lru_cache(None)
def _dots(col):
    lay = Image.new('RGBA', (W + 80, H + 80), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for y in range(0, H + 80, 60):
        for x in range(0, W + 80, 60):
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=col + (70,))
    return lay


def plus(img, cx, cy, s, col, rot=0):
    lay = Image.new('RGBA', (s * 2 + 4, s * 2 + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    q = max(4, s // 3)
    d.rounded_rectangle([s + 2 - q // 2, 2, s + 2 + q // 2, s * 2 + 2], q // 2, fill=col)
    d.rounded_rectangle([2, s + 2 - q // 2, s * 2 + 2, s + 2 + q // 2], q // 2, fill=col)
    lay = lay.rotate(rot, Image.BICUBIC)
    img.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))


DECO = [((880, 330), (150, 1250)), ((180, 300), (930, 1230)), ((900, 1180), (160, 420)),
        ((160, 1150), (920, 380)), ((540, 230), (900, 1280))]


def backdrop(t, theme, idx):
    bg, acc, tx = THEMES[theme]
    img = Image.new('RGBA', (W, H), bg + (255,))
    dc = mix(bg, tx, 0.35)
    off = int(t * 18) % 60
    img.alpha_composite(_dots(dc).crop((off, off, off + W, off + H)))
    (rx, ry), (px, py) = DECO[idx % len(DECO)]
    ring(img, rx, ry + 12 * math.sin(t * 1.3), 230, 10, acc, dashes=14, rot=t * 0.06, a=0.55)
    ring(img, px, py + 14 * math.sin(t * 1.7 + 1), 46, 12, mix(bg, tx, 0.5))
    plus(img, px + 60 if px < 540 else px - 60, py - 210 + 10 * math.sin(t * 2.1), 30, acc + (200,), t * 40)
    return img


# ------------------------------------------------------------------ pieces
@functools.lru_cache(None)
def sticker(name, h):
    im = Image.open(os.path.join(SCR, 'singe', name + '_sticker.png')).convert('RGBA')
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)


@functools.lru_cache(None)
def product(key, h):
    p = cut(key)
    s = h / max(p.height, p.width * 0.85)
    return p.resize((round(p.width * s), round(p.height * s)), Image.LANCZOS)


def put(img, im, cx, cy, sc=1.0, rot=0.0):
    if sc <= 0.02: return
    if abs(sc - 1) > 0.003:
        im = im.resize((max(1, round(im.width * sc)), max(1, round(im.height * sc))), Image.BICUBIC)
    if abs(rot) > 0.05:
        im = im.rotate(rot, Image.BICUBIC, expand=True)
    x, y = round(cx - im.width / 2), round(cy - im.height / 2)
    if x < 0 or y < 0 or x + im.width > W or y + im.height > H:
        cx0, cy0 = max(0, -x), max(0, -y)
        im = im.crop((cx0, cy0, min(im.width, W - x), min(im.height, H - y)))
        x, y = max(0, x), max(0, y)
    img.alpha_composite(im, (x, y))


def shadow(img, cx, cy, w, a=0.25):
    lay = Image.new('RGBA', (int(w) + 20, int(w * 0.18) + 20), (0, 0, 0, 0))
    ImageDraw.Draw(lay).ellipse([10, 10, 10 + w, 10 + w * 0.18], fill=(0, 0, 0, int(255 * a)))
    img.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))


def tag(txt, bg, fg, sz=34):
    t = word_im(txt, sz, fg, 'Bold')
    out = rrect(t.width + sz * 1.4, t.height + sz * 0.5, bg).copy()
    out.alpha_composite(t, (int((out.width - t.width) / 2), int((out.height - t.height) / 2)))
    return out


def price_sticker(txt, sub, col, fg=WHITE):
    p = word_im(txt, 96, fg)
    s = word_im(sub, 28, fg, 'Bold') if sub else None
    w = max(p.width, s.width if s else 0) + 90
    h = p.height + (s.height + 6 if s else 0) + 50
    out = rrect(w, h, col, 44).copy()
    y = 26
    if s:
        out.alpha_composite(s, ((w - s.width) // 2, y)); y += s.height + 6
    out.alpha_composite(p, ((w - p.width) // 2, y))
    return out


def count_txt(txt, p):
    """'120 €' counting up with progress p."""
    num = ''.join(c for c in txt if c.isdigit())
    if not num or p >= 1: return txt
    v = int(int(num) * eo(p))
    return txt.replace(num, str(v), 1)


@functools.lru_cache(None)
def _cmask(r):
    big = Image.new('L', (r * 4, r * 4), 0)
    ImageDraw.Draw(big).ellipse([0, 0, r * 4 - 1, r * 4 - 1], fill=255)
    return big.resize((r * 2, r * 2), Image.LANCZOS)


def badge(img, t, env, pose, acc, cx=175, cy=1712, r=122):
    i = int(t * FPS)
    v = env[i] if 0 <= i < len(env) else 0
    ring(img, cx, cy, r + 18 + v * 14, 9, acc)
    disc(img, cx, cy, r, CREAM)
    mouth = 2 if v > 0.55 else (1 if v > 0.22 else 0)
    av = singe.avatar(pose, mouth, (t % 3.1) < 0.1).resize((r * 2, r * 2), Image.NEAREST)
    lay = Image.new('RGBA', (r * 2, r * 2), (0, 0, 0, 0))
    lay.paste(av, (0, int(14 - v * 8)), av)
    lay.putalpha(Image.fromarray(np.minimum(np.array(lay.getchannel('A')), np.array(_cmask(r)))))
    img.alpha_composite(lay, (cx - r, cy - r))


# ------------------------------------------------------------------ captions
def chunks(ws):
    out, cur = [], []
    for a, w in ws:
        cur.append((a, w))
        n = sum(len(x) + 1 for _, x in cur)
        if len(cur) >= 3 or n > 15 or w[-1] in '.?!,:':
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out


class Caps:
    Y = 1450

    def __init__(self, ws):
        self.cs = chunks(ws)

    def draw(self, img, t, acc):
        cur = None
        for c in self.cs:
            if c[0][0] - 0.04 <= t: cur = c
        if not cur: return
        end = cur[-1][0] + 0.9
        if t > end: return
        sz = 54
        ims = []
        for a, w in cur:
            col = INK if t >= a else (150, 150, 160)
            ims.append(word_im(w, sz, col, 'Black'))
        sp = 16
        tw = sum(i.width for i in ims) + sp * (len(ims) - 1)
        h = ims[0].height
        s = 0.85 + 0.15 * spring(t - cur[0][0], 12, 8)
        lay = rrect(tw + 64, h + 30, WHITE, 28).copy()
        x = 32
        act = max(j for j, (a, _) in enumerate(cur) if t >= a - 0.04 or j == 0)
        for j, im in enumerate(ims):
            if j == act:
                lay.alpha_composite(rrect(im.width + 16, h + 6, acc, 18), (x - 8, 12))
            lay.alpha_composite(im, (x, 15))
            x += im.width + sp
        put(img, lay, 540, self.Y, s)


# ------------------------------------------------------------------ video
def words(name):
    return [(a, w) for a, w in json.load(open(os.path.join(VO, name + '.json')))]


ORIGINS = [(980, 1700), (100, 200), (540, 1900), (1000, 150), (80, 1500), (540, 0)]


class Motion:
    """scenes: (t0, kind, dict). kinds: head, product, counter, trio, choice, cta. dict keys: theme, meme..."""
    TR = 0.42

    def __init__(self, name, dur, scenes):
        self.name, self.dur = name, dur
        self.scenes = sorted(scenes, key=lambda s: s[0])
        self.ws = words(name)
        self.env = singe.vo_env(os.path.join(VO, name + '.mp3'))
        self.caps = Caps(self.ws)

    def theme(self, i):
        a = self.scenes[i][2]
        return a.get('theme', ['blue', 'cream', 'orange', 'lime', 'pink'][i % 5])

    def scene_img(self, i, t):
        t0, kind, a = self.scenes[i]
        th = self.theme(i)
        img = backdrop(t, th, i)
        getattr(self, 'k_' + kind)(img, t, t0, a, THEMES[th])
        if a.get('meme'):
            mx, my = a.get('mpos', (540, 1000))
            mt = a.get('mt', t0 + 0.2)
            s = spring(t - mt, 10, 6)
            rot = a.get('mrot', 0) + 2.5 * math.sin(2 * math.pi * 0.7 * (t - mt))
            put(img, sticker(a['meme'], a.get('mh', 600)), mx, my, s, rot)
        return img

    def render(self, t):
        i = 0
        for j, s in enumerate(self.scenes):
            if t >= s[0]: i = j
        img = self.scene_img(i, t)
        t0 = self.scenes[i][0]
        if i > 0 and t < t0 + self.TR:
            p = eio(k(t, t0, self.TR))
            ox, oy = ORIGINS[i % len(ORIGINS)]
            r = p * 2300
            base = self.scene_img(i - 1, t)
            m = Image.new('L', (W, H), 0)
            ImageDraw.Draw(m).ellipse([ox - r, oy - r, ox + r, oy + r], fill=255)
            img = Image.composite(img, base, m)
            ring(img, ox, oy, r + 40, 26, THEMES[self.theme(i)][1], a=1 - p)
        th = THEMES[self.theme(i)]
        acc = th[1] if th[1] not in (INK, BLUE) else LIME
        self.caps.draw(img, t, acc)
        pose = self.scenes[i][2].get('pose', singe.POSES[i % len(singe.POSES)])
        badge(img, t, self.env, pose, th[1] if th[0] != th[1] else th[2])
        return img.convert('RGB')

    # -- kinds
    def k_head(self, img, t, t0, a, th):
        bg, acc, tx = th
        y = a.get('y', 520)
        for j, ln in enumerate(a['lines']):
            txt, sz = ln[0], ln[1]
            col = ln[2] if len(ln) > 2 and ln[2] else tx
            hl = ln[3] if len(ln) > 3 else None
            h = word_im('A', fit_size(txt, sz), col).height
            pre = int(fit_size(txt, sz) * 0.12) if hl else 0
            line(img, t, t0 + 0.08 + a.get('stagger', 0.16) * j, txt, sz, col, y + pre + h // 2, hl)
            y += int(h * 1.04) + 2 * pre

    def k_product(self, img, t, t0, a, th):
        bg, acc, tx = th
        cy = a.get('cy', 800)
        R = a.get('r', 360)
        if a.get('tag'):
            put(img, tag(a['tag'], tx, bg), 540, 240, spring(t - t0 - 0.05, 12, 7))
        if a.get('name'):
            line(img, t, t0 + 0.15, a['name'], a.get('nsz', 80), tx, 340)
        s = spring(t - t0 - 0.05, 8, 5)
        disc(img, 540, cy, R * s, acc)
        ring(img, 540, cy, (R + 44) * s, 8, tx, dashes=24, rot=t * 0.05, a=0.6)
        ps = spring(t - t0 - 0.18, 9, 6)
        bob = 12 * math.sin(2 * math.pi * 0.5 * (t - t0))
        if ps > 0:
            shadow(img, 540, cy + R * 0.86, 360 * ps, 0.18)
            put(img, product(a['key'], a.get('ph', 640)), 540, cy + bob, ps, -4 * (1 - ps))
        if a.get('price'):
            ts = a['ts']
            if t >= ts:
                st = price_sticker(count_txt(a['price'], k(t, ts, 0.45)), a.get('sub', 'CHEZ LES REVENDEURS'),
                                   a.get('pcol', INK))
                px, py = a.get('ppos', (540, cy + R - 10))
                put(img, st, px, py, spring(t - ts, 11, 6), a.get('prot', -5))
                if a.get('strike') and t >= a['strike']:
                    p = eo(k(t, a['strike'], 0.25))
                    w = st.width * 0.95
                    d = ImageDraw.Draw(img)
                    d.line([(px - w / 2, py + 20), (px - w / 2 + w * p, py + 20 - 60 * p)], fill=INK, width=18)

    def k_counter(self, img, t, t0, a, th):
        bg, acc, tx = th
        cx, cy, R = 540, a.get('cy', 700), 330
        s = spring(t - t0 - 0.05, 9, 6)
        disc(img, cx, cy, (R - 30) * s, mix(bg, tx, 0.1))
        ring(img, cx, cy, R * s, 46, mix(bg, tx, 0.18))
        fp = eo(k(t, t0 + 0.15, 0.8)) * a.get('frac', 1.0)
        ring(img, cx, cy, R * s, 46, a.get('arc', acc), frac=fp)
        n = a['num']
        frm = a.get('from', 0)
        v = int(frm + (n - frm) * eo(k(t, t0 + 0.15, 0.6)))
        num = word_im(str(v), 250 if v < 100 else 220, tx)
        put(img, num, cx, cy + 20, s)
        lab = word_im(a.get('label', 'NIVEAU'), 40, tx, 'Bold')
        put(img, lab, cx, cy - 150, s)
        if a.get('sub'):
            y = cy + R + 110
            for j, ln in enumerate(a['sub']):
                line(img, t, t0 + 0.3 + 0.12 * j, ln[0], ln[1], ln[2] or tx, y, ln[3] if len(ln) > 3 else None)
                y += int(word_im('A', fit_size(ln[0], ln[1]), tx).height * 1.05)

    def k_trio(self, img, t, t0, a, th):
        bg, acc, tx = th
        if a.get('label'):
            line(img, t, t0 + 0.05, a['label'], 84, tx, 220, a.get('hl'))
        slots = [(285, 600), (795, 600), (540, 1080)]
        cols = a.get('cols', [acc, PINK, LIME])
        for j, (key, tj) in enumerate(zip(a['keys'], a['times'])):
            x, y = slots[j]
            s = spring(t - tj, 9, 6)
            disc(img, x, y, 215 * s, cols[j % len(cols)])
            ps = spring(t - tj - 0.08, 9, 6)
            if ps > 0:
                put(img, product(key, 320), x, y + 6 * math.sin(2 * t + j), ps, 6 * (1 - ps))
                nm = {'aero': 'AEROSWIFT', 'berlin': 'BERLIN', 'rd': 'RUNNING DIVISION', 'tokyo': 'TOKYO'}[key]
                put(img, tag(nm, tx, bg, 28), x, y + 235, spring(t - tj - 0.2, 12, 7))

    def k_choice(self, img, t, t0, a, th):
        bg, acc, tx = th
        line(img, t, t0 + 0.05, a['q'], a.get('qsz', 90), tx, a.get('y', 470))
        sel = a.get('t_sel', t0 + 0.55)
        for j, opt in enumerate(a['opts']):
            y = 760 + j * 190
            s = spring(t - t0 - 0.15 - 0.1 * j, 10, 6)
            on = j == 0 and t >= sel
            b = rrect(720, 150, acc if on else mix(bg, tx, 0.12), 75).copy()
            lab = word_im(opt, 60, (bg if on and acc != bg else tx) if on else tx)
            b.alpha_composite(lab, ((720 - lab.width) // 2, (150 - lab.height) // 2))
            pr = 1 - 0.06 * math.sin(math.pi * k(t, sel, 0.18)) if j == 0 else 1
            put(img, b, 540, y, s * pr)
            if j == 0 and sel <= t < sel + 0.7:
                p = eo(k(t, sel, 0.7))
                ring(img, 540 + 250, y, 30 + 160 * p, 10, tx, a=1 - p)

    def k_cta(self, img, t, t0, a, th):
        bg, acc, tx = th
        self.k_head(img, t, t0, {'lines': a.get('lines', [('MON', 110), ('PROFIL', 150, bg, acc)]),
                                 'y': a.get('y', 330)}, th)
        if t >= t0 + 0.3:
            p = spring(t - t0 - 0.3, 8, 5)
            bx = 30 * math.sin(2 * math.pi * 1.4 * (t - t0))
            y = 1040
            x1, x2 = 560, 880 + bx
            d = ImageDraw.Draw(img)
            xe = x1 + (x2 - x1) * min(1, p)
            d.rounded_rectangle([x1, y - 18, xe, y + 18], 18, fill=tx)
            d.polygon([(xe + 70, y), (xe - 10, y - 62), (xe - 10, y + 62)], fill=tx)
            for q in range(2):
                ph = ((t - t0) * 0.9 + q * 0.5) % 1
                ring(img, 1000, y, 30 + 90 * ph, 8, acc if acc != bg else tx, a=(1 - ph))

    # -- sound
    def sfx(self):
        out, add = mixer(self.dur)
        rng = np.random.default_rng(7)

        def whoosh(d=0.45):
            n = int(d * SR)
            x = np.arange(n) / n
            env = np.sin(np.pi * x) ** 2
            nz = rng.standard_normal(n)
            win = 24
            lp = np.convolve(nz, np.ones(win) / win, 'same')
            return (lp * 3 + 0.15 * nz) * env

        def pop(f0=900, f1=260, d=0.1):
            n = int(d * SR)
            x = np.arange(n) / SR
            f = f1 + (f0 - f1) * np.exp(-x * 40)
            return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 30)

        def ding(f=1568, d=0.6):
            x = np.arange(int(d * SR)) / SR
            return (np.sin(2 * np.pi * f * x) + 0.5 * np.sin(2 * np.pi * f * 1.5 * x)) * np.exp(-x * 7)

        for i, (t0, kind, a) in enumerate(self.scenes):
            if i: add(max(0, t0 - 0.08), whoosh(), 0.16)
            add(t0 + 0.1, pop(), 0.12)
            if a.get('meme'): add(a.get('mt', t0 + 0.2), pop(1200, 400, 0.08), 0.1)
            if a.get('ts'): add(a['ts'], ding(), 0.1)
            if a.get('strike'): add(a['strike'], whoosh(0.18), 0.2)
            if kind == 'trio':
                for tj in a['times']: add(tj, pop(1000, 300), 0.13)
            if kind == 'counter':
                for q in range(8): add(t0 + 0.15 + q * 0.07, pop(2400 + q * 120, 1800, 0.03), 0.05)
                add(t0 + 0.8, ding(2093, 0.4), 0.07)
            if kind == 'choice': add(a.get('t_sel', t0 + 0.55), pop(700, 500, 0.06), 0.14)
            if kind == 'cta': add(t0 + 0.3, ding(1319, 0.7), 0.09)
        return out

    def run(self):
        run(self.name, self.render, self.sfx, os.path.join(VO, self.name + '.mp3'), self.dur)

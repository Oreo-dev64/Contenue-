"""Engine for the monkey account (8-bit game style), separate look from kit26.
Night-purple arcade background with pixel stars and a scrolling grid floor, Press Start 2P text with hard
pixel shadows, RPG dialogue box (talking pixel monkey + typewriter text) instead of captions, item cards,
coin price tags, block-wipe transitions, motion stepped at 15 fps, chiptune SFX."""
import functools
import json
import math
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from division import W, H, FPS, SR, paste
from b3common import mixer, run, SCR, VIGN
import singe
from kit24 import cut, CUTS
from kit26 import SET_PATH, meme

CUTS['rd'] = SET_PATH
FONT = os.path.join(SCR, 'fonts', 'PressStart2P.ttf')
VO = os.path.join(SCR, 'dl_vo25')

NIGHT = (22, 14, 48)
PURP = (70, 30, 120)
PINK = (255, 70, 160)
CYAN = (60, 235, 255)
YEL = (255, 214, 40)
RED = (255, 60, 70)
GRN = (80, 240, 120)
WHT = (250, 250, 250)
BLK = (10, 8, 20)
NAMES = {'aero': 'AEROSWIFT', 'tokyo': 'TOKYO', 'berlin': 'BERLIN', 'rd': 'RUNNING DIVISION'}


def step(t, fps=15):
    """Quantise time so motion moves in 8-bit steps."""
    return math.floor(t * fps) / fps


def k(t, t0, d):
    return max(0.0, min(1.0, (t - t0) / d)) if d > 0 else float(t >= t0)


def eo(x):
    return 1 - (1 - x) ** 3


def bounce(x):
    """Overshoot then settle (stepped feel comes from step())."""
    if x >= 1: return 1.0
    return 1 + 0.25 * math.sin(x * math.pi * 1.5) * (1 - x) if x > 0.5 else eo(x * 2) * 1.0


@functools.lru_cache(None)
def pf(sz):
    return ImageFont.truetype(FONT, sz)


# the pixel font has no accented capitals and no minus sign
PLAIN = str.maketrans({'À': 'A', 'Â': 'A', 'Ä': 'A', 'É': 'E', 'È': 'E', 'Ê': 'E', 'Ë': 'E', 'Î': 'I', 'Ï': 'I',
                       'Ô': 'O', 'Ö': 'O', 'Ù': 'U', 'Û': 'U', 'Ü': 'U', 'Ç': 'C', '−': '-'})


@functools.lru_cache(None)
def ptext(txt, sz, col=WHT, sh=BLK, depth=None):
    """Pixel text with a hard stepped drop shadow."""
    txt = txt.translate(PLAIN)
    f = pf(sz)
    d = depth if depth is not None else max(4, sz // 8)
    l, tp, r, b = f.getbbox(txt)
    im = Image.new('RGBA', (r - l + d + 8, b - tp + d + 8), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    for i in range(d, 0, -1):
        dr.text((4 - l + i, 4 - tp + i), txt, font=f, fill=sh)
    dr.text((4 - l, 4 - tp), txt, font=f, fill=col)
    return im


def fit(im, maxw=1000):
    return im if im.width <= maxw else im.resize((maxw, round(im.height * maxw / im.width)), Image.NEAREST)


# ------------------------------------------------------------------ background
@functools.lru_cache(None)
def _sky(top, bot):
    g = np.linspace(0, 1, H)[:, None, None]
    a = np.array(top, float)[None, None, :] * (1 - g) + np.array(bot, float)[None, None, :] * g
    im = Image.fromarray(np.repeat(a, W, 1).astype(np.uint8), 'RGB').convert('RGBA')
    return im


STARS = [(int(x), int(y), int(s)) for x, y, s in
         zip(np.random.default_rng(3).integers(0, W, 70), np.random.default_rng(4).integers(0, 1150, 70),
             np.random.default_rng(5).integers(1, 3, 70))]


@functools.lru_cache(None)
def _scan():
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for y in range(0, H, 6):
        d.rectangle([0, y, W, y + 2], fill=(0, 0, 0, 34))
    return im


def background(t, tint=PURP):
    img = _sky(NIGHT, tint).copy()
    d = ImageDraw.Draw(img)
    ts = step(t, 8)
    for i, (x, y, s) in enumerate(STARS):
        if (i + int(ts * 8)) % 9 == 0: continue        # twinkle
        q = 6 * s
        d.rectangle([x, y, x + q, y + q], fill=(255, 255, 255, 150 + 50 * s))
    # grid floor with perspective, scrolling toward the viewer
    hy = 1180
    d.rectangle([0, hy, W, H], fill=(14, 8, 30, 255))
    col = PINK + (170,)
    for j in range(-12, 13):
        d.line([(540 + j * 40, hy), (540 + j * 260, H)], fill=col, width=4)
    off = (ts * 0.6) % 1
    for n in range(12):
        z = (n + off) / 12
        y = hy + (H - hy) * z ** 2.2
        d.line([(0, y), (W, y)], fill=col, width=4)
    d.rectangle([0, hy - 4, W, hy + 2], fill=CYAN + (255,))
    return img


# ------------------------------------------------------------------ pieces
@functools.lru_cache(None)
def pbox(w, h, fill=BLK, border=WHT, inner=(60, 60, 90)):
    """RPG box: thick white border, dark inner rule, chunky corners."""
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = 12
    d.rectangle([c, 0, w - c - 1, h - 1], fill=border); d.rectangle([0, c, w - 1, h - c - 1], fill=border)
    d.rectangle([c, 8, w - c - 1, h - 9], fill=fill); d.rectangle([8, c, w - 9, h - c - 1], fill=fill)
    d.rectangle([20, 20, w - 21, h - 21], outline=inner, width=4)
    return im


@functools.lru_cache(None)
def card(key, rarity, rcol, h=820):
    """Item card: product inside a rarity-coloured pixel frame, name bar at the bottom."""
    w = 680
    im = pbox(w, h, (28, 18, 56), rcol, tuple(int(v * 0.5) for v in rcol)).copy()
    d = ImageDraw.Draw(im)
    # rarity glow behind product
    g = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([90, 150, w - 90, h - 200], fill=rcol + (90,))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(50)))
    p = cut(key)
    s = min((w - 120) / p.width, (h - 300) / p.height)
    p = p.resize((round(p.width * s), round(p.height * s)), Image.LANCZOS)
    im.alpha_composite(p, ((w - p.width) // 2, 110 + (h - 300 - p.height) // 2))
    tag = ptext(rarity, 26, rcol, BLK, 3)
    im.alpha_composite(tag, ((w - tag.width) // 2, 48))
    d.rectangle([28, h - 150, w - 29, h - 30], fill=BLK)
    nm = fit(ptext(NAMES[key], 40, WHT, PURP, 4), w - 80)
    im.alpha_composite(nm, ((w - nm.width) // 2, h - 90 - nm.height // 2))
    return im


@functools.lru_cache(None)
def coin_tag(txt, sub, col=YEL):
    t = ptext(txt, 84, BLK, (0, 0, 0, 0), 0)
    w, h = t.width + 220, 170
    sb = ptext(sub, 30, WHT, BLK, 4) if sub else None
    top = sb.height + 14 if sb else 0
    tw = max(w + 20, sb.width if sb else 0)
    ox = (tw - w) // 2
    im = Image.new('RGBA', (tw, h + top + 20), (0, 0, 0, 0))
    if sb: im.alpha_composite(sb, ((tw - sb.width) // 2, 0))
    box = pbox(w, h, col, BLK, tuple(int(v * 0.75) for v in col))
    im.alpha_composite(box, (ox, top + 10))
    d = ImageDraw.Draw(im)
    cx, cy = ox + 80, top + 10 + h // 2      # pixel coin
    for r, c in ((44, (190, 130, 0)), (36, (255, 190, 0)), (18, (255, 230, 120))):
        d.rectangle([cx - r, cy - r + 8, cx + r, cy + r - 8], fill=c); d.rectangle([cx - r + 8, cy - r, cx + r - 8, cy + r], fill=c)
    im.alpha_composite(t, (ox + 150, top + 10 + (h - t.height) // 2 + 4))
    return im


def sparkles(img, t, t0, cx, cy, r, col=YEL, n=8):
    if t < t0 or t > t0 + 1.2: return
    d = ImageDraw.Draw(img)
    p = k(step(t), t0, 0.6)
    for i in range(n):
        a = i / n * 2 * math.pi + 0.3
        rr = r * (0.6 + 0.6 * p)
        x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
        s = int(18 * (1 - p)) + 4
        if (int(step(t) * 15) + i) % 2: continue
        d.rectangle([x - s, y - 3, x + s, y + 3], fill=col); d.rectangle([x - 3, y - s, x + 3, y + s], fill=col)


def drop(img, im, t, t0, cx, cy, frm=-900, d=0.35):
    """Fall from above in steps, small stepped bounce."""
    if t < t0: return False
    p = k(step(t), t0, d)
    y = cy + frm * (1 - eo(p))
    if p >= 1:
        q = k(step(t), t0 + d, 0.2)
        y = cy - 24 * math.sin(math.pi * q)
    paste(img, im, cx, y, 1, 1)
    return True


def popn(img, im, t, t0, cx, cy, rot=0, d=0.25):
    if t < t0: return
    p = k(step(t), t0, d)
    s = [0.0, 0.5, 1.2, 0.95, 1.0][min(4, int(p * 4))] if p < 1 else 1.0
    paste(img, im, cx, cy, s, 1, rot)


def wipe(img, t, tc, col=BLK, d=0.14):
    """Block wipe around a cut at tc: squares close in diagonally, then open."""
    if not (tc - d <= t < tc + d): return
    n = 12; q = W // n + 1
    d_ = ImageDraw.Draw(img)
    p = (t - (tc - d)) / (2 * d)
    for i in range(n):
        for j in range(H // q + 1):
            o = (i + j) / (n + H // q)
            a = (p < 0.5 and p * 2.4 > o) or (p >= 0.5 and (p - 0.5) * 2.4 < o)
            if a: d_.rectangle([i * q, j * q, i * q + q, j * q + q], fill=col)


# ------------------------------------------------------------------ dialogue box
def sentences(ws):
    out, cur = [], []
    for a, w in ws:
        cur.append((a, w))
        if w[-1] in '.?!' and not w.endswith('€'):
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out


def wrap(words, maxc):
    lines, cur = [], ''
    for w in words:
        if len(cur) + len(w) + (1 if cur else 0) > maxc:
            lines.append(cur); cur = w
        else:
            cur = (cur + ' ' + w) if cur else w
    lines.append(cur)
    return lines


class Dialog:
    X, Y, BW, BH = 30, 1468, 1020, 420
    SZ, CH = 34, 17

    def __init__(self, ws, env, name='LE SINGE'):
        self.ss = sentences(ws)
        self.env = env
        self.name = name

    def draw(self, img, t, pose, hide=False):
        if hide: return
        img.alpha_composite(pbox(self.BW, self.BH), (self.X, self.Y))
        # portrait
        i = int(t * FPS)
        v = self.env[i] if 0 <= i < len(self.env) else 0
        mouth = 2 if v > 0.55 else (1 if v > 0.22 else 0)
        av = singe.avatar(pose, mouth, (t % 3.3) < 0.1).resize((300, 300), Image.NEAREST)
        fr = pbox(330, 330, (40, 26, 80), YEL, (120, 90, 20))
        img.alpha_composite(fr, (self.X + 30, self.Y + 45))
        img.alpha_composite(av, (self.X + 45, self.Y + 60 - int(6 * v)))
        nm = ptext(self.name, 24, YEL, BLK, 3)
        img.alpha_composite(nm, (self.X + 30 + (330 - nm.width) // 2, self.Y + 45 - nm.height + 2))
        # text: current sentence, typed out
        cur = None
        for s in self.ss:
            if s[0][0] - 0.05 <= t: cur = s
        if not cur: return
        words = [w for _, w in cur]
        lines = wrap(words, self.CH)
        shown = 0
        for j, (a, w) in enumerate(cur):
            nxt = cur[j + 1][0] if j + 1 < len(cur) else a + 0.5
            if t >= nxt: shown += len(w) + 1
            elif t >= a:
                shown += int(min(len(w), (t - a) / 0.035)) + 0
                break
            else:
                break
        x0, y0 = self.X + 390, self.Y + 70
        left = shown
        for li, line in enumerate(lines[:5]):
            if left <= 0: break
            txt = line[:left]
            left -= len(line) + 1
            im = ptext(txt, self.SZ, WHT, (60, 40, 110), 4) if txt else None
            if im: img.alpha_composite(im, (x0, y0 + li * 62))
        if shown >= sum(len(w) + 1 for w in words) - 1 and int(t * 4) % 2 == 0:
            d = ImageDraw.Draw(img)
            bx, by = self.X + self.BW - 70, self.Y + self.BH - 60
            d.polygon([(bx, by), (bx + 30, by), (bx + 15, by + 18)], fill=YEL)


# ------------------------------------------------------------------ video
def words(name):
    return [(a, w) for a, w in json.load(open(os.path.join(VO, name + '.json')))]


class Jeu:
    """scenes: (t0, kind, dict). kinds: title, item, level, inventory, gameover, boss, menu, cta."""

    def __init__(self, name, dur, scenes):
        self.name, self.dur = name, dur
        self.scenes = sorted(scenes, key=lambda s: s[0])
        self.ws = words(name)
        self.env = singe.vo_env(os.path.join(VO, name + '.mp3'))
        self.dlg = Dialog(self.ws, self.env)
        self.sfx_events = []

    def scene(self, t):
        cur = 0
        for i, s in enumerate(self.scenes):
            if t >= s[0]: cur = i
        return cur

    def render(self, t):
        i = self.scene(t)
        t0, kind, a = self.scenes[i]
        img = background(t, a.get('tint', {'gameover': (110, 20, 40), 'boss': (110, 20, 60),
                                            'cta': (20, 90, 90)}.get(kind, PURP)))
        getattr(self, 'k_' + kind)(img, t, t0, a)
        if a.get('meme'):
            mx, my = a.get('mpos', (540, 900))
            m = meme(a['meme'], a.get('mh', 700))
            popn(img, m, t, a.get('mt', t0 + 0.15), mx, my, a.get('mrot', 0))
            sparkles(img, t, a.get('mt', t0 + 0.15), mx, my, m.height * 0.55, CYAN, 10)
        pose = a.get('pose', singe.POSES[i % len(singe.POSES)])
        self.dlg.draw(img, t, pose)
        img.alpha_composite(_scan())
        for s in self.scenes[1:]:
            wipe(img, t, s[0], a.get('wipe', BLK))
        img.alpha_composite(VIGN)
        return img.convert('RGB')

    # -- kinds
    def k_title(self, img, t, t0, a):
        y = a.get('y', 330)
        for j, (txt, sz, col) in enumerate(a['lines']):
            tj = t0 + a.get('stagger', 0.18) * j
            im = fit(ptext(txt, sz, col, BLK if col != BLK else WHT, max(6, sz // 7)), 1000)
            popn(img, im, t, tj, 540, y + im.height // 2)
            y += im.height + 30

    def k_item(self, img, t, t0, a):
        cd = card(a['key'], a.get('rarity', 'LÉGENDAIRE'), a.get('rcol', YEL), a.get('ch', 820))
        cy = a.get('cy', 760)
        if a.get('banner'):
            popn(img, ptext(a['banner'], 46, CYAN, BLK, 6), t, t0, 540, 150)
        drop(img, cd, t, t0 + 0.05, 540, cy, -1100, 0.3)
        sparkles(img, t, t0 + 0.35, 540, cy, 420, YEL, 10)
        if a.get('price'):
            popn(img, coin_tag(a['price'], a.get('sub', 'CHEZ LES REVENDEURS')), t, a['ts'], 540, cy + a.get('ch', 820) // 2 + 120, -4)

    def k_level(self, img, t, t0, a):
        y = 260
        popn(img, fit(ptext(a['label'], 120, a.get('col', CYAN), BLK, 14)), t, t0, 540, y)
        sub = a.get('sub')
        if sub:
            popn(img, fit(ptext(sub, 44, WHT, BLK, 5), 980), t, t0 + 0.15, 540, y + 150)
        # XP bar
        bx, by, bw, bh = 120, y + 240, 840, 70
        img.alpha_composite(pbox(bw, bh + 24, BLK, WHT, (40, 40, 70)), (bx, by))
        fill = a.get('fill', 1.0) * k(step(t), t0 + 0.1, 0.6)
        d = ImageDraw.Draw(img)
        segs = 20
        for s_ in range(int(segs * fill)):
            x = bx + 26 + s_ * (bw - 52) / segs
            d.rectangle([x, by + 26, x + (bw - 52) / segs - 6, by + bh - 2], fill=a.get('bar', GRN))
        xp = ptext('XP', 30, YEL, BLK, 3)
        img.alpha_composite(xp, (bx - xp.width - 10, by + 30))

    def k_inventory(self, img, t, t0, a):
        popn(img, ptext(a.get('label', 'INVENTAIRE'), 64, YEL, BLK, 8), t, t0, 540, 170)
        keys, times = a['keys'], a['times']
        slots = [(290, 560), (790, 560), (540, 1060)]
        for j, key in enumerate(keys):
            x, y = slots[j]
            img.alpha_composite(pbox(440, 440, (30, 20, 60), (120, 110, 170), (60, 50, 100)), (x - 220, y - 220))
            if t >= times[j]:
                p = cut(key)
                s = 360 / max(p.width, p.height)
                im = p.resize((round(p.width * s), round(p.height * s)), Image.LANCZOS)
                popn(img, im, t, times[j], x, y)
                sparkles(img, t, times[j], x, y, 200, YEL, 8)
                if t >= times[j] + 0.2:
                    img.alpha_composite(ptext('x1', 30, WHT, BLK, 3), (x + 120, y + 150))

    def k_gameover(self, img, t, t0, a):
        on = int(step(t, 6) * 2) % 2 == 0 or t > t0 + 1.0
        if on:
            paste(img, ptext('GAME OVER', 120, RED, BLK, 14), 540, 300, 1, 1)
        if a.get('price'):
            popn(img, coin_tag(a['price'], a.get('sub', 'PERDUS CHEZ UN REVENDEUR'), RED), t, a['ts'], 540, 640, 4)
        if a.get('key'):
            p = cut(a['key'])
            s = 480 / p.height
            im = p.resize((round(p.width * s), 480), Image.LANCZOS).convert('LA').convert('RGBA')
            im.putalpha(cut(a['key']).getchannel('A').resize(im.size))
            paste(img, im, 540, 1060, 1, 0.9)

    def k_boss(self, img, t, t0, a):
        paste(img, ptext(a.get('name', 'LE REVENDEUR'), 56, WHT, BLK, 6), 540, 170, 1, 1)
        bx, by, bw = 120, 230, 840
        img.alpha_composite(pbox(bw, 80, BLK, WHT, (60, 30, 30)), (bx, by))
        hp = a.get('hp', 1.0)
        if a.get('t_hit') and t >= a['t_hit']:
            hp = max(0.0, hp - k(step(t), a['t_hit'], 0.6) * a.get('dmg', 0.9))
        ImageDraw.Draw(img).rectangle([bx + 26, by + 26, bx + 26 + (bw - 52) * hp, by + 54], fill=RED)
        img.alpha_composite(ptext('HP', 30, YEL, BLK, 3), (bx - 80, by + 24))
        if a.get('attack'):
            popn(img, fit(ptext(a['attack'], 44, PINK, BLK, 5), 980), t, a.get('ta', t0 + 0.2), 540, 400)
        if a.get('key'):
            cd = card(a['key'], a.get('rarity', 'ATTAQUE'), RED, 700)
            shake = 10 * math.sin(step(t) * 40) if a.get('t_hit') and a['t_hit'] <= t < a['t_hit'] + 0.4 else 0
            drop(img, cd, t, t0 + 0.1, 540 + shake, 800, -1000, 0.3)
        if a.get('price'):
            popn(img, coin_tag(a['price'], a.get('sub', 'DÉGÂTS'), RED), t, a['ts'], 540, 1290, -5)

    def k_menu(self, img, t, t0, a):
        popn(img, fit(ptext(a['q'], 70, WHT, BLK, 8), 980), t, t0, 540, 320)
        box = pbox(700, 330)
        img.alpha_composite(box, (190, 480))
        for j, opt in enumerate(a['opts']):
            img.alpha_composite(ptext(opt, 56, YEL if j == a.get('sel', 0) else WHT, BLK, 5), (330, 540 + j * 120))
        if int(t * 4) % 2 == 0:
            y = 540 + a.get('sel', 0) * 120
            ImageDraw.Draw(img).polygon([(250, y + 4), (250, y + 52), (290, y + 28)], fill=YEL)

    def k_cta(self, img, t, t0, a):
        lines = a.get('lines', [('MON PROFIL', 110, CYAN)])
        y = 300
        for j, (txt, sz, col) in enumerate(lines):
            im = fit(ptext(txt, sz, col, BLK, max(6, sz // 8)))
            popn(img, im, t, t0 + 0.15 * j, 540, y + im.height // 2)
            y += im.height + 30
        # big stepped pixel arrow toward the profile picture (right side)
        if t >= t0 + 0.3:
            ph = int(step(t, 6) * 3) % 3
            d = ImageDraw.Draw(img)
            x0, y0 = 560 + ph * 30, 900
            px = 20
            for r in range(9):
                for c in range(9):
                    shaft = 3 <= r <= 5 and c <= 5
                    head = c >= 5 and abs(r - 4) <= (8 - c)
                    if shaft or head:
                        d.rectangle([x0 + c * px * 1.6, y0 + r * px * 1.6, x0 + c * px * 1.6 + px * 1.6 - 2,
                                     y0 + r * px * 1.6 + px * 1.6 - 2], fill=YEL)
            if int(t * 3) % 2 == 0:
                paste(img, ptext('APPUIE ICI', 50, WHT, BLK, 6), 700, 1240, 1, 1)
        if a.get('keys'):
            for j, key in enumerate(a['keys']):
                p = cut(key); s = 300 / p.height
                im = p.resize((round(p.width * s), 300), Image.LANCZOS)
                popn(img, im, t, t0 + 0.2 + 0.1 * j, 200 + j * 0, 820 + j * 0, 0) if len(a['keys']) == 1 else \
                    popn(img, im, t, t0 + 0.2 + 0.1 * j, 160 + j * 150, 900 + (j % 2) * 120, -6 + 6 * j)

    # -- sound
    def sfx(self):
        out, add = mixer(self.dur)
        def sq(f, d, v=1.0):
            x = np.arange(int(d * SR)) / SR
            return np.sign(np.sin(2 * np.pi * f * x)) * np.exp(-x * 6) * v
        def arp(notes, d=0.07):
            return np.concatenate([sq(f, d) for f in notes])
        for i, (t0, kind, a) in enumerate(self.scenes):
            if i: add(t0, arp([880, 660]), 0.06)
            if kind in ('item', 'inventory'):
                for tt in (a.get('times') or [t0 + 0.35]):
                    add(tt, arp([523, 659, 784, 1047]), 0.07)
            if a.get('ts'): add(a['ts'], arp([988, 1319], 0.09), 0.08)
            if kind == 'gameover': add(t0, arp([392, 330, 262, 196], 0.14), 0.09)
            if kind == 'level': add(t0 + 0.1, arp([523, 587, 659, 698, 784, 880, 988, 1047], 0.05), 0.06)
            if kind == 'boss' and a.get('t_hit'):
                n = np.random.default_rng(1).standard_normal(int(0.25 * SR)) * np.exp(-np.arange(int(0.25 * SR)) / SR * 14)
                add(a['t_hit'], n, 0.12)
            if kind == 'cta': add(t0 + 0.1, arp([659, 784, 1047, 1319], 0.08), 0.08)
            if a.get('meme'): add(a.get('mt', t0 + 0.15), arp([1200, 1600], 0.04), 0.05)
        for a_, w in self.ws:                                 # soft typewriter blips per word
            add(a_, sq(1500, 0.025), 0.025)
        return out

    def run(self):
        run(self.name, self.render, self.sfx, os.path.join(VO, self.name + '.mp3'), self.dur)

"""Dark motion-design engine (videos 48-49): black stage, sweeping light beams, dust, rim-lit cut-outs with floor
reflections, glowing kinetic headline, Vinted card in a red key light, rolling price counter, supplier reveal on a
volt light, '3x moins cher' bar split, 'Discord en bio' CTA. Few soft sound effects."""
import math, os, subprocess, wave, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import division as dv
from division import (W, H, FPS, SR, INK, RED, VOLT, font, clamp, eo, eio, eback, k, rounded, fit_w, fit_h, paste,
                      draw_ring_box, pill, big_num, word_img)

SCR = dv.SCR
WHITE = (255, 255, 255)
RED = (255, 48, 64)


# ------------------------------------------------------------------ stage
def _beam(angle, col, width=260, length=2600, blur=60):
    """Soft light cone from an apex above the frame, as an RGBA full-frame image."""
    lay = Image.new('L', (W, H), 0); d = ImageDraw.Draw(lay)
    ax, ay = 540 + math.sin(angle) * -900, -260
    ex, ey = ax + math.sin(angle) * length, ay + math.cos(angle) * length
    px, py = math.cos(angle), -math.sin(angle)
    d.polygon([(ax - px * 18, ay - py * 18), (ax + px * 18, ay + py * 18),
               (ex + px * width, ey + py * width), (ex - px * width, ey - py * width)], fill=150)
    g = np.linspace(1, 0.15, H)[:, None]
    a = np.array(lay.filter(ImageFilter.GaussianBlur(blur))).astype(float) * g
    out = Image.new('RGBA', (W, H), col + (0,)); out.putalpha(Image.fromarray(a.astype(np.uint8)))
    return out


@functools.lru_cache(None)
def beam(q, col):
    return _beam(q / 100.0, col)


def radial_glow(cx, cy, rx, ry, col, a):
    m = Image.new('L', (W, H), 0)
    ImageDraw.Draw(m).ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=a)
    out = Image.new('RGBA', (W, H), col + (255,)); out.putalpha(m.filter(ImageFilter.GaussianBlur(max(rx, ry) * 0.45)))
    return out


BASE = Image.new('RGBA', (W, H), (4, 4, 6, 255))
_v = np.ones((H, W))
_y, _x = np.mgrid[0:H, 0:W]
_d = np.sqrt(((_x - 540) / 760) ** 2 + ((_y - 900) / 1250) ** 2)
VIGN = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8),
                                  (np.clip(_d - 0.55, 0, 1) * 330).clip(0, 235).astype(np.uint8)]), 'RGBA')
FLOOR = Image.fromarray(np.dstack([np.full((H, W, 3), 255, np.uint8),
                                   (np.clip((_y - 1480) / 440, 0, 1) ** 1.5 * 0 + 0).astype(np.uint8)]), 'RGBA')
rng = np.random.default_rng(5)
DUST = rng.random((90, 4))  # x, y, speed, size
GRAIN = [Image.fromarray(np.dstack([np.full((H, W), 128, np.uint8)] * 3 + [rng.integers(0, 10, (H, W), dtype=np.uint8)]), 'RGBA')
         for _ in range(4)]
GLOWS = {}


def stage(t, col, light=1.0):
    img = BASE.copy()
    key = (col, int(light * 10))
    if key not in GLOWS:
        GLOWS[key] = radial_glow(540, 1150, 560, 700, col, int(70 * light))
    img.alpha_composite(GLOWS[key])
    for i, (a0, sp, c) in enumerate(((-0.42, 0.9, (255, 250, 240)), (0.38, 1.1, (255, 250, 240)), (0.05, 0.7, col))):
        ang = a0 + 0.10 * math.sin(t * 0.35 * sp + i * 2)
        img.alpha_composite(beam(int(round(ang * 100)), c))
    # floor line glow
    fl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(fl)
    d.ellipse([90, 1560, 990, 1700], fill=col + (int(46 * light),))
    img.alpha_composite(fl.filter(ImageFilter.GaussianBlur(40)) if False else fl)
    return img


@functools.lru_cache(None)
def floor_glow(col, a):
    fl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(fl)
    d.ellipse([140, 1560, 940, 1720], fill=col + (a,))
    return fl.filter(ImageFilter.GaussianBlur(50))


def stage2(t, col, light=1.0):
    img = BASE.copy()
    key = (col, int(light * 10))
    if key not in GLOWS:
        GLOWS[key] = radial_glow(540, 1120, 560, 720, col, int(80 * light))
    img.alpha_composite(GLOWS[key])
    for i, (a0, sp, c) in enumerate(((-0.40, 0.9, (255, 248, 236)), (0.36, 1.1, (255, 248, 236)), (0.02, 0.7, col))):
        ang = a0 + 0.09 * math.sin(t * 0.4 * sp + i * 2)
        img.alpha_composite(beam(int(round(ang * 100)), c))
    img.alpha_composite(floor_glow(col, int(70 * light)))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for x, y, sp, sz in DUST:
        yy = (y * H - t * (20 + sp * 40)) % H
        xx = x * W + math.sin(t * 0.6 + y * 9) * 20
        a = int(40 + 90 * sp)
        r = 1 + sz * 2.2
        d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=(255, 255, 255, a))
    img.alpha_composite(lay)
    return img


# ------------------------------------------------------------------ product
def rimlit(cut, h, col, erode=2):
    im = fit_h(cut, h)
    a = im.getchannel('A').filter(ImageFilter.MinFilter(2 * erode + 1))
    im.putalpha(a)
    # lift blacks a little so the garment reads on black
    rgb = np.array(im.convert('RGB')).astype(float)
    rgb = 18 + rgb * 0.98
    body = Image.fromarray(rgb.clip(0, 255).astype(np.uint8)).convert('RGBA'); body.putalpha(a)
    pad = 90
    out = Image.new('RGBA', (im.width + 2 * pad, im.height * 2 + 2 * pad), (0, 0, 0, 0))
    # rim: edge band = alpha - eroded alpha, blurred, coloured
    m = Image.new('L', out.size, 0); m.paste(a, (pad, pad))
    inner = m.filter(ImageFilter.MinFilter(9))
    edge = ImageChops.subtract(m, inner).filter(ImageFilter.GaussianBlur(3))
    halo = m.filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.55))
    hl = Image.new('RGBA', out.size, col + (255,)); hl.putalpha(halo)
    out.alpha_composite(hl)
    out.alpha_composite(body, (pad, pad))
    rim = Image.new('RGBA', out.size, (255, 255, 255, 255)); rim.putalpha(edge.point(lambda v: int(v * 0.75)))
    out.alpha_composite(rim)
    # reflection
    ref = body.transpose(Image.FLIP_TOP_BOTTOM)
    g = np.linspace(0.32, 0, ref.height) ** 1.4
    ra = (np.array(ref.getchannel('A')).astype(float) * g[:, None]).astype(np.uint8)
    ref.putalpha(Image.fromarray(ra))
    out.alpha_composite(ref.filter(ImageFilter.GaussianBlur(2)), (pad, pad + im.height + 6))
    return out, pad, im.height


def place_product(img, prod, cx, foot_y, sc=1.0, a=1.0):
    """Paste a rimlit() product so that its feet sit on foot_y."""
    im, pad, h = prod
    cy = foot_y - (pad + h) * sc + im.height * sc / 2
    paste(img, im, cx, cy, sc, a)


# ------------------------------------------------------------------ headline with glow
def headline(img, t, words, breaks, accent, y_top=300):
    seg = None
    for i, b in enumerate(breaks):
        if t >= b - 0.05: seg = i
    if seg is None: return
    t0 = breaks[seg]; t1 = breaks[seg + 1] if seg + 1 < len(breaks) else 99
    ws = [(ts, w) for ts, w in words if t0 - 0.01 <= ts < t1 - 0.01]
    if not ws: return
    sz = 120 if len(ws) <= 3 else 100
    imgs = []
    for ts, w in ws:
        c = accent.get(w, WHITE)
        c = VOLT if c == 'acc' else c
        imgs.append((ts, word_img(w, sz, c)))
    gap = sz * 0.26
    lines, cur, cw = [], [], 0
    for ts, im in imgs:
        if cur and cw + gap + im.width > 960:
            lines.append((cur, cw)); cur, cw = [], 0
        cw += (gap if cur else 0) + im.width; cur.append((ts, im))
    lines.append((cur, cw))
    lh = sz * 1.1
    lay = Image.new('RGBA', (W, 760), (0, 0, 0, 0))
    y = y_top - (len(lines) - 1) * lh / 2
    out_k = eo(k(t, t1 - 0.16, 0.16)) if t1 < 99 else 0
    for line, lw in lines:
        x = 540 - lw / 2
        for ts, im in line:
            p = eo(k(t, ts - 0.04, 0.24))
            if p > 0:
                a = p * (1 - out_k)
                sc = 1.0 + 0.12 * (1 - p)
                paste(lay, im, x + im.width / 2, y + (1 - p) * 30 - out_k * 24, sc, a)
            x += im.width + gap
        y += lh
    glow = lay.filter(ImageFilter.GaussianBlur(18))
    img.alpha_composite(glow, (0, 0)); img.alpha_composite(glow, (0, 0)); img.alpha_composite(lay, (0, 0))


# ------------------------------------------------------------------ widgets
def vin_card(path, crop):
    raw = Image.open(path).convert('RGB').crop(crop)
    c = rounded(fit_w(raw, 860), 34)
    pad = 120
    out = Image.new('RGBA', (c.width + 2 * pad, c.height + 2 * pad), (0, 0, 0, 0))
    m = Image.new('L', out.size, 0); m.paste(c.getchannel('A'), (pad, pad))
    g = Image.new('RGBA', out.size, RED + (255,)); g.putalpha(m.filter(ImageFilter.GaussianBlur(60)).point(lambda v: int(v * 0.7)))
    out.alpha_composite(g); out.alpha_composite(c, (pad, pad))
    return out, pad, 860 / raw.width


def stamp(text, sz, col):
    f = font(sz)
    tw = f.getlength(text)
    w, h = int(tw + sz * 0.9), int(sz * 1.5)
    im = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([20, 20, 20 + w, 20 + h], 22, outline=col, width=max(8, sz // 10))
    d.text((20 + w / 2, 20 + h / 2 + 3), text, font=f, fill=col, anchor='mm')
    glow = im.filter(ImageFilter.GaussianBlur(12))
    out = Image.new('RGBA', im.size, (0, 0, 0, 0)); out.alpha_composite(glow); out.alpha_composite(glow); out.alpha_composite(im)
    return out


def glow_num(txt, sz, col):
    im = big_num(txt, sz, col)
    pad = 40
    out = Image.new('RGBA', (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0)); out.paste(im, (pad, pad))
    g = out.filter(ImageFilter.GaussianBlur(26))
    res = Image.new('RGBA', out.size, (0, 0, 0, 0)); res.alpha_composite(g); res.alpha_composite(g); res.alpha_composite(out)
    return res


def pointer(img, t, t0, col=VOLT):
    if t < t0: return
    p = eback(k(t, t0, 0.4), 1.6)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    cx, cy = 995, 1035
    for j in range(2):
        ph = ((t - t0) * 0.9 + j / 2) % 1
        r = (66 + ph * 70) * p
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col + (int(220 * (1 - ph)),), width=6)
    r = 66 * p
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col + (255,), width=9)
    bx = 860 + math.sin((t - t0) * 6) * 14
    a = int(255 * min(1, p))
    d.line([(bx - 150, cy), (bx - 10, cy)], fill=col + (a,), width=12)
    d.polygon([(bx + 8, cy), (bx - 44, cy - 34), (bx - 44, cy + 34)], fill=col + (a,))
    g = lay.filter(ImageFilter.GaussianBlur(10))
    img.alpha_composite(g); img.alpha_composite(lay)


PILL_AUTH = pill('AUTHENTIQUE', 42, VOLT, INK, check=True)
PILL_DEST = pill('DÉSTOCKAGE', 42, WHITE, INK, check=True)
PILL_BIO = pill('DISCORD EN BIO', 54, VOLT, INK)
PILL_VINTED = pill('PRIX VINTED', 40, RED, WHITE)


# ------------------------------------------------------------------ video
class Video:
    def __init__(self, cfg):
        self.c = cfg
        self.card, self.cpad, self.cs = vin_card(cfg['vinted'], cfg['crop'])
        self.prod_r = rimlit(Image.open(cfg['cut']).convert('RGBA'), cfg['prod_h'], RED)
        self.prod_v = rimlit(Image.open(cfg['cut']).convert('RGBA'), cfg['prod_h'], VOLT)
        self.prod_vs = rimlit(Image.open(cfg['cut']).convert('RGBA'), int(cfg['prod_h'] * 0.62), VOLT)
        self.extra = {tx: stamp(tx, sz, col) for (_, tx, sz, col) in cfg.get('stamps', [])}
        self.pills = {tx: pill(tx, 50, bg, fg) for (_, tx, bg, fg) in cfg.get('pills', [])}

    def render(self, t):
        c = self.c
        T = c['t']
        sup = T['sup']
        dark_sup = t >= sup
        img = stage2(t, VOLT if dark_sup else RED, 1.0)
        if not dark_sup:
            self.outrage(img, t)
        else:
            self.supplier(img, t)
        # transition flash line
        if sup - 0.35 <= t < sup + 0.25:
            p = k(t, sup - 0.35, 0.6)
            y = H * (1 - eio(p))
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            d.rectangle([0, y, W, H], fill=(4, 4, 6, int(255 * (1 - k(t, sup, 0.25)))))
            d.line([(0, y), (W, y)], fill=VOLT + (255,), width=6)
            img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2)))
        headline(img, t, c['words'], c['breaks'], c['accent'])
        img.alpha_composite(VIGN)
        img.alpha_composite(GRAIN[int(t * FPS) % 4])
        if t < 0.12: img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(200 * (1 - t / 0.12)))))
        return img.convert('RGB')

    def outrage(self, img, t):
        c = self.c; T = c['t']
        cnt = T['count']
        # Vinted card
        if t < cnt + 0.5:
            e = eback(k(t, 0.0, 0.55), 1.1)
            out = eio(k(t, cnt - 0.1, 0.5))
            z = 1.0 + 0.012 * t
            sc = z * (0.9 + 0.1 * e) * (1 - 0.3 * out)
            cy = 1170 + (1 - e) * 300 + out * 700
            rot = (1 - e) * -6
            paste(img, self.card, 540, cy, sc, min(1, e * 1.5) * (1 - out), rot=rot)
            if out < 0.02 and e > 0.98:
                s = self.cs * sc
                ox = 540 - self.card.width * sc / 2 + self.cpad * sc
                oy = cy - self.card.height * sc / 2 + self.cpad * sc
                x0, y0, x1, y1 = c['price_box']
                draw_ring_box(img, t, ox + x0 * s, oy + y0 * s, ox + x1 * s, oy + y1 * s, t0=T['ring'])
        # counter
        if t >= cnt - 0.1:
            a = eo(k(t, cnt, 0.3))
            p = eio(k(t, cnt + 0.1, 1.0))
            v = int(round(c['price'] * p))
            punch = 1 + 0.06 * math.sin(math.pi * k(t, cnt + 1.1, 0.3))
            paste(img, glow_num(f'{v} €', 300, RED), 540, 880, punch * (0.9 + 0.1 * a), a)
            paste(img, PILL_VINTED, 540, 1090, 1.0, eo(k(t, cnt + 0.3, 0.3)))
            e = eo(k(t, cnt + 0.2, 0.6))
            place_product(img, self.prod_r, 540, 1680 + (1 - e) * 300, c.get('cnt_sc', 0.5), e)
        for ts, tx, sz, col in c.get('stamps', []):
            if ts <= t < T['sup']:
                p = eback(k(t, ts, 0.35), 2.0)
                paste(img, self.extra[tx], 540, 1300, 1.6 - 0.6 * min(1, p), min(1, p * 2), rot=-6)
        if T.get('bip') and T['bip'] <= t < T['bip'] + 0.6:
            p = eback(k(t, T['bip'], 0.2), 2.0)
            paste(img, word_img('#BIP', 150, RED), 540, 1420 if t >= cnt else 1500, p, min(1, p * 2), rot=-4)

    def supplier(self, img, t):
        c = self.c; T = c['t']
        if t < T['prod']:
            p = eo(k(t, T['sup'] + 0.05, 0.5))
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            r = 130 + 12 * math.sin(t * 6)
            d.ellipse([540 - r, 1100 - r, 540 + r, 1100 + r], outline=VOLT + (int(220 * p),), width=8)
            d.text((540, 1100), '?', font=font(160), fill=VOLT + (int(255 * p),), anchor='mm')
            g = lay.filter(ImageFilter.GaussianBlur(14)); img.alpha_composite(g); img.alpha_composite(lay)
        sp = T['split']
        if T['prod'] <= t < sp + 0.3:
            e = eback(k(t, T['prod'], 0.6), 1.0)
            out = eio(k(t, sp - 0.1, 0.35))
            place_product(img, self.prod_v, 540, 1620 + (1 - e) * 500 + out * 400 + math.sin(t * 1.4) * 6,
                          0.9 + 0.1 * e, min(1, e * 1.4) * (1 - out))
            y = 1760
            tw = PILL_AUTH.width + PILL_DEST.width + 24
            pa = eback(k(t, T['auth'], 0.4), 1.4); pd = eback(k(t, T['dest'], 0.4), 1.4)
            if t >= T['auth']:
                xa = 540 if t < T['dest'] else 540 + (-tw / 2 + PILL_AUTH.width / 2) * eo(k(t, T['dest'], 0.3))
                paste(img, PILL_AUTH, xa, y, pa, min(1, pa) * (1 - out))
            if t >= T['dest']:
                paste(img, PILL_DEST, 540 + tw / 2 - PILL_DEST.width / 2, y, pd, min(1, pd) * (1 - out))
        if sp - 0.1 <= t < T['cta'] + 0.2:
            out = eio(k(t, T['cta'] - 0.15, 0.3))
            a = eo(k(t, sp - 0.1, 0.3)) * (1 - out)
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            x0, x1, y0, hh = 110, 970, 900, 150
            split = eio(k(t, sp + 0.25, 0.35)); drop = eio(k(t, sp + 0.45, 0.5))
            segw = (x1 - x0 - 2 * 24 * split) / 3
            for i in range(3):
                sx = x0 + i * (segw + 24 * split)
                yy = y0 + (drop * 140 if i > 0 else 0)
                al = a * (1 - drop if i > 0 else 1)
                col = VOLT if (i == 0 and drop > 0.5) else WHITE
                d.rounded_rectangle([sx, yy, sx + segw, yy + hh], 26, fill=col + (int(255 * al),))
            if t < sp + 0.25:
                d.text((540, y0 + hh / 2 + 4), f"{c['price']} €", font=font(84), fill=INK + (int(255 * a),), anchor='mm')
            if t >= T['three']:
                d.text((x0 + segw / 2, y0 + hh / 2 + 4), '÷3', font=font(84),
                       fill=INK + (int(255 * a * eo(k(t, T['three'], 0.3))),), anchor='mm')
            g = lay.filter(ImageFilter.GaussianBlur(20)); img.alpha_composite(g); img.alpha_composite(lay)
            if t >= T['three']:
                paste(img, glow_num('3X', 360, VOLT), 540, 1480, 0.85 + 0.15 * eback(k(t, T['three'], 0.4)),
                      a * eo(k(t, T['three'], 0.3)))
            if t >= T['whisper']:
                dim = math.sin(math.pi * clamp((t - T['whisper']) / 1.0)) * 0.5
                img.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255 * dim))))
        if t >= T['cta'] - 0.15:
            e = eback(k(t, T['cta'] - 0.1, 0.55), 1.0)
            place_product(img, self.prod_vs, 420, 1560 + (1 - e) * 400 + math.sin(t * 1.4) * 6, 1.0, min(1, e * 1.4))
            pointer(img, t, T['ptr'])
            pb = eback(k(t, T['bio'], 0.4), 1.4)
            paste(img, PILL_BIO, 540, 1720, pb, min(1, pb))
            for ts, tx, bg, fg in c.get('pills', []):
                if t >= ts:
                    p = eback(k(t, ts, 0.4), 1.4)
                    paste(img, self.pills[tx], 540, 1840, p, min(1, p))

    def sfx(self, dur):
        T = self.c['t']
        n = int(dur * SR); out = np.zeros(n)
        def add(t0, sig, g):
            i = int(t0 * SR); j = min(n, i + len(sig)); out[i:j] += sig[:j - i] * g
        tt = lambda d: np.arange(int(d * SR)) / SR
        def whoosh(d=0.5):
            x = np.random.default_rng(1).standard_normal(int(d * SR))
            y = np.convolve(x, np.ones(40) / 40, 'same')
            return y * np.sin(np.pi * np.linspace(0, 1, len(y))) ** 2 * 3
        def impact():
            x = tt(0.7); return np.sin(2 * np.pi * (50 + 40 * np.exp(-x * 20)) * x) * np.exp(-x * 6)
        def tick():
            x = tt(0.03); return np.sin(2 * np.pi * 2200 * x) * np.exp(-x * 160)
        def bleep(d=0.45):
            x = tt(d); e = np.minimum(1, np.minimum(x / 0.01, (d - x) / 0.01)); return np.sin(2 * np.pi * 1000 * x) * e
        add(0.0, impact(), 0.55)
        if T.get('bip'): add(T['bip'], bleep(), 0.26)
        add(T['ring'], tick(), 0.2)
        add(T['count'], impact(), 0.4)
        for i in range(8): add(T['count'] + 0.1 + i * 0.11 * (1 + i * 0.07), tick(), 0.09)
        for ts, *_ in self.c.get('stamps', []): add(ts, impact(), 0.3)
        add(T['sup'] - 0.45, whoosh(0.6), 0.35)
        add(T['prod'], impact(), 0.28)
        add(T['split'] + 0.25, tick(), 0.2); add(T['split'] + 0.45, whoosh(0.4), 0.2)
        add(T['cta'] - 0.3, whoosh(0.5), 0.26)
        add(T['ptr'], tick(), 0.2)
        return out

    def run(self):
        c = self.c
        prev = os.environ.get('PREVIEW')
        name = c['name']
        if prev:
            ts = [float(x) for x in prev.split(',')]
            th = [self.render(x).resize((270, 480)) for x in ts]
            sh = Image.new('RGB', (270 * min(8, len(th)), 480 * math.ceil(len(th) / 8)))
            for i, im in enumerate(th): sh.paste(im, ((i % 8) * 270, (i // 8) * 480))
            p = os.path.join(SCR, f'preview_{name}.jpg'); sh.save(p); print('preview', p); return
        out = os.environ.get('OUT', os.path.join(SCR, name + '.mp4'))
        wav = os.path.join(SCR, name + '_sfx.wav')
        with wave.open(wav, 'wb') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes((np.clip(self.sfx(c['dur']), -1, 1) * 32767).astype(np.int16).tobytes())
        af = ('[1:a]volume=0.5[s];[2:a]apad[v];[v][s]amix=inputs=2:duration=first:normalize=0,'
              'loudnorm=I=-14:TP=-1.5:LRA=11[a]')
        cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
               '-i', '-', '-i', wav, '-i', c['vo'], '-filter_complex', af, '-map', '0:v', '-map', '[a]', '-t', str(c['dur']),
               '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
               '-movflags', '+faststart', out]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for i in range(int(c['dur'] * FPS)):
            p.stdin.write(self.render(i / FPS).tobytes())
        p.stdin.close(); p.wait(); print('done', out)

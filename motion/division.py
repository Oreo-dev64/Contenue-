"""Video 46 (~19.3 s): clean motion design - 'Putain, y'a vraiment encore des gros fils de [BIP] qui achetent
l'ensemble Nike Running Division a 280 balles ?!' Vinted screenshot hook, studio cut-outs, rolling price counter,
supplier side on black with the flat-lay cut-out, '3x moins cher' bar split, 'Discord en bio' CTA.
Light editorial palette, Inter Display type, very few soft sound effects."""
import math, os, subprocess, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SCR = '/tmp/claude-0/s/855199242303/scratchpad'
D = os.path.join(SCR, 'div')
VO = os.path.join(SCR, 'dl_vo13', 'division.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'division.mp4'))
W, H, FPS = 1080, 1920, 30
DUR = 19.3
SR = 44100

PAPER = (236, 234, 230)
INK = (14, 14, 16)
RED = (255, 52, 44)
VOLT = (212, 255, 58)
NIGHT = (10, 10, 12)
GREY = (150, 148, 144)
FD = '/usr/share/fonts/opentype/inter/'


@functools.lru_cache(None)
def font(sz, w='InterDisplay-Black'):
    return ImageFont.truetype(FD + w + '.otf', sz)


# ------------------------------------------------------------------ easing
def clamp(x): return max(0.0, min(1.0, x))
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def eio(x): x = clamp(x); return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2
def eback(x, s=1.6):
    x = clamp(x); return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2
def k(t, t0, d=0.45): return clamp((t - t0) / d)


# ------------------------------------------------------------------ assets
def shadowed(im, blur=38, off=(0, 34), a=0.42):
    pad = blur * 3
    out = Image.new('RGBA', (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    sh = Image.new('RGBA', out.size, (0, 0, 0, 0))
    m = Image.new('L', out.size, 0); m.paste(im.getchannel('A'), (pad + off[0], pad + off[1]))
    sh.putalpha(m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * a)))
    out.alpha_composite(sh); out.alpha_composite(im, (pad, pad))
    return out


def rounded(im, r):
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], r, fill=255)
    o = im.convert('RGBA'); o.putalpha(m); return o


def fit_w(im, w): return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
def fit_h(im, h): return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)


VIN_RAW = Image.open(os.path.join(D, 'vinted.png')).convert('RGB')
VIN = shadowed(rounded(fit_w(VIN_RAW.crop((0, 535, 1170, 2045)), 860), 34), 40, (0, 30), 0.35)
VIN_PAD = 120  # shadowed() pad for blur 40
# price box on the 860-wide crop: original x 60..680, y (1880..2000)-535
_s = 860 / 1170
PRICE_BOX = (60 * _s, (1870 - 535) * _s, 690 * _s, (2010 - 535) * _s)
TOP = shadowed(fit_h(Image.open(os.path.join(D, 'top.png')).convert('RGBA'), 700), 30, (0, 26), 0.45)
PANTS = shadowed(fit_h(Image.open(os.path.join(D, 'pants.png')).convert('RGBA'), 860), 30, (0, 26), 0.45)
FLAT = Image.open(os.path.join(D, 'flat_cut.png')).convert('RGBA')
FLAT_L = shadowed(fit_w(FLAT, 900), 40, (0, 30), 0.7)


def radial(size, c0, c1, cx=0.5, cy=0.42, r=0.85):
    w, h = size
    y, x = np.mgrid[0:h, 0:w]
    d = np.sqrt(((x / w - cx) / r) ** 2 + ((y / h - cy) / (r * w / h * 1.0)) ** 2)
    d = np.clip(d, 0, 1)[..., None]
    a = np.array(c0) * (1 - d) + np.array(c1) * d
    return Image.fromarray(a.astype(np.uint8), 'RGB').convert('RGBA')


BG_L = radial((W, H), (246, 245, 242), (214, 211, 205))
BG_D = radial((W, H), (32, 32, 36), (6, 6, 8))
rng = np.random.default_rng(3)
GRAIN = [Image.fromarray(np.dstack([np.full((H, W), 128, np.uint8)] * 3 + [rng.integers(0, 14, (H, W), dtype=np.uint8)]), 'RGBA')
         for _ in range(4)]
VGLOW = Image.new('RGBA', (W, H), (0, 0, 0, 0))
_g = Image.new('L', (W, H), 0); ImageDraw.Draw(_g).ellipse([140, 640, 940, 1480], fill=90)
VGLOW = Image.new('RGBA', (W, H), VOLT + (255,)); VGLOW.putalpha(_g.filter(ImageFilter.GaussianBlur(160)))


def paste(img, im, cx, cy, sc=1.0, a=1.0, rot=0.0):
    if sc <= 0.01 or a <= 0.01: return
    if abs(sc - 1) > 0.002: im = im.resize((max(1, round(im.width * sc)), max(1, round(im.height * sc))), Image.BICUBIC)
    if rot: im = im.rotate(rot, Image.BICUBIC, expand=True)
    if a < 0.999:
        im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * a)))
    img.alpha_composite(im, (round(cx - im.width / 2), round(cy - im.height / 2))) if (
        0 <= round(cx - im.width / 2) and 0 <= round(cy - im.height / 2) and
        round(cx - im.width / 2) + im.width <= W and round(cy - im.height / 2) + im.height <= H) else img.paste(
        im, (round(cx - im.width / 2), round(cy - im.height / 2)), im)


# ------------------------------------------------------------------ kinetic headline
WORDS = [(0.08, 'PUTAIN...'),
         (1.12, "Y'A"), (1.36, 'VRAIMENT'), (1.76, 'ENCORE'), (2.0, 'DES'), (2.16, 'GROS'), (2.44, 'FILS'), (2.68, 'DE'),
         (2.96, '#BIP'),
         (3.577, 'QUI'), (3.68, 'ACHÈTENT'), (3.947, "L'ENSEMBLE"), (4.48, 'NIKE'), (4.84, 'RUNNING'), (5.2, 'DIVISION'),
         (5.76, 'À'), (6.0, '280'), (6.72, 'BALLES ?!'),
         (9.187, 'ALORS'), (9.32, 'QUE'), (9.44, 'MON'), (9.56, 'FOURNISSEUR ?'),
         (10.373, 'LE'), (10.56, 'MÊME'), (10.96, 'ENSEMBLE.'),
         (11.44, 'AUTHENTIQUE.'), (12.24, 'EN'), (12.4, 'DÉSTOCKAGE.'),
         (13.32, 'TROIS'), (13.6, 'FOIS'), (13.84, 'MOINS'), (14.16, 'CHER.'),
         (14.72, 'TROIS'), (15.12, 'FOIS.'),
         (15.84, 'LE'), (16.04, 'DISCORD'), (16.32, 'EST'), (16.44, 'EN'), (16.6, 'BIO.'),
         (17.0, 'CEUX'), (17.2, 'QUI'), (17.4, 'SAVENT,'), (18.12, 'SAVENT.')]
BREAKS = [0.08, 1.12, 3.577, 5.76, 7.6, 9.187, 10.373, 11.44, 13.32, 14.72, 15.84, 17.0]
ACCENT = {'PUTAIN...': RED, '280': RED, 'BALLES ?!': RED, 'FOURNISSEUR ?': 'acc', 'MÊME': 'acc', 'CHER.': 'acc',
          'DISCORD': 'acc', 'BIO.': 'acc', 'SAVENT.': 'acc', 'DIVISION': RED, 'AUTHENTIQUE.': 'acc'}


@functools.lru_cache(None)
def word_img(w, sz, col):
    if w == '#BIP':
        f = font(int(sz * 0.62))
        tw = f.getlength('BIP')
        im = Image.new('RGBA', (int(tw + sz * 0.7), int(sz * 1.02)), (0, 0, 0, 0))
        d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, im.width - 1, im.height - 1], im.height // 2, fill=RED)
        d.text((im.width / 2, im.height / 2 + 2), 'BIP', font=f, fill=(255, 255, 255), anchor='mm')
        return im
    f = font(sz)
    l, tp, r, b = f.getbbox(w)
    im = Image.new('RGBA', (r + 8, int(sz * 1.2)), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, int(sz * 0.95)), w, font=f, fill=col, anchor='ls')
    return im


def headline(img, t, dark):
    seg = None
    for i, b in enumerate(BREAKS):
        if t >= b - 0.05: seg = i
    if seg is None: return
    t0 = BREAKS[seg]; t1 = BREAKS[seg + 1] if seg + 1 < len(BREAKS) else 99
    ws = [(ts, w) for ts, w in WORDS if t0 - 0.01 <= ts < t1 - 0.01]
    if not ws: return
    sz = 124 if len(ws) <= 3 else 104
    base = (255, 255, 255) if dark else INK
    acc = VOLT if dark else RED
    imgs = []
    for ts, w in ws:
        c = ACCENT.get(w, base)
        c = acc if c == 'acc' else c
        imgs.append((ts, word_img(w, sz, c)))
    gap = sz * 0.26
    lines, cur, cw = [], [], 0
    for ts, im in imgs:
        if cur and cw + gap + im.width > 960:
            lines.append((cur, cw)); cur, cw = [], 0
        cw += (gap if cur else 0) + im.width; cur.append((ts, im))
    lines.append((cur, cw))
    lh = sz * 1.12
    y = 300 - (len(lines) - 1) * lh / 2 + 30
    out_k = eo(k(t, t1 - 0.18, 0.18)) if t1 < 99 else 0
    for line, lw in lines:
        x = 540 - lw / 2
        for ts, im in line:
            p = eo(k(t, ts - 0.04, 0.26))
            if p > 0:
                dy = (1 - p) * 46 - out_k * 30
                a = p * (1 - out_k)
                paste(img, im, x + im.width / 2, y + dy + (sz * 0.1 if im.height < sz else 0), 1.0, a)
            x += im.width + gap
        y += lh


# ------------------------------------------------------------------ scenes
def draw_ring_box(img, t, x0, y0, x1, y1, t0, col=RED):
    p = eio(k(t, t0, 0.5))
    if p <= 0: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    pad = 14
    x0, y0, x1, y1 = x0 - pad, y0 - pad, x1 + pad, y1 + pad
    per = 2 * ((x1 - x0) + (y1 - y0)); L = per * p
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]
    acc = 0
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        seg = math.hypot(bx - ax, by - ay)
        if acc + seg <= L: d.line([(ax, ay), (bx, by)], fill=col, width=9); acc += seg
        else:
            f = (L - acc) / seg
            d.line([(ax, ay), (ax + (bx - ax) * f, ay + (by - ay) * f)], fill=col, width=9); break
    img.alpha_composite(lay)


def pill(text, sz, bg, fg, check=False, padx=None):
    f = font(sz, 'InterDisplay-Black')
    tx = ('✓  ' if False else '') + text
    tw = f.getlength(tx)
    ic = sz * 1.0 if check else 0
    padx = padx or sz * 0.75
    w, h = int(tw + 2 * padx + ic), int(sz * 1.85)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], h // 2, fill=bg)
    x = padx
    if check:
        cy = h / 2; s = sz * 0.36
        d.line([(x, cy), (x + s * 0.8, cy + s * 0.8), (x + s * 2.0, cy - s * 0.9)], fill=fg, width=max(4, sz // 7), joint='curve')
        x += ic
    d.text((x, h / 2 + 2), tx, font=f, fill=fg, anchor='lm')
    return im


PILL_AUTH = pill('AUTHENTIQUE', 42, VOLT, INK, check=True)
PILL_DEST = pill('DÉSTOCKAGE', 42, (255, 255, 255), INK, check=True)
PILL_VINTED = pill('PRIX REVENTE', 40, INK, (255, 255, 255))
PILL_BIO = pill('DISCORD EN BIO', 54, VOLT, INK)
GHOST = None


@functools.lru_cache(None)
def ghost_text(txt, sz):
    f = font(sz)
    l, tp, r, b = f.getbbox(txt)
    im = Image.new('RGBA', (r + 20, b + 20), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10, 10), txt, font=f, fill=(0, 0, 0, 0), stroke_width=3, stroke_fill=(0, 0, 0, 46))
    return im


@functools.lru_cache(None)
def big_num(txt, sz, col):
    f = font(sz)
    l, tp, r, b = f.getbbox(txt)
    im = Image.new('RGBA', (r - l + 20, b - tp + 20), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10 - l, 10 - tp), txt, font=f, fill=col)
    return im


def scene_light(img, t):
    # A: Vinted hook 0 -> 3.58
    if t < 4.0:
        out = eio(k(t, 3.5, 0.45))
        z = 1.0 + 0.035 * min(t, 3.5)
        enter = eback(k(t, 0.0, 0.5), 1.2)
        cy = 1180 + (1 - enter) * 500 + out * 900
        a = min(1, k(t, 0, 0.15) * 1.0)
        paste(img, VIN, 540, cy, z * (0.92 + 0.08 * enter), a * (1 - out * 0.3))
        # price ring (coords relative to card)
        cw = (VIN.width - 2 * VIN_PAD) * z * (0.92 + 0.08 * enter)
        s = cw / 860
        ox = 540 - VIN.width * z * (0.92 + 0.08 * enter) / 2 + VIN_PAD * s
        oy = cy - VIN.height * z * (0.92 + 0.08 * enter) / 2 + VIN_PAD * s
        bx = [ox + PRICE_BOX[0] * s, oy + PRICE_BOX[1] * s, ox + PRICE_BOX[2] * s, oy + PRICE_BOX[3] * s]
        if out < 0.05:
            draw_ring_box(img, t, *bx, t0=0.35)
    # B: products 3.58 -> 5.76 ; C: price 5.76 -> 9.19 (products shrink to bottom)
    if 3.5 <= t < 9.6:
        e_in = eo(k(t, 3.62, 0.6))
        to_c = eio(k(t, 5.7, 0.6))
        gx = ghost_text('DIVISION', 250)
        paste(img, gx, 540 + (1 - e_in) * 120 - t * 14, 1120, 1.0, e_in * (1 - to_c))
        sc = 1.0 - 0.38 * to_c
        y_top = 1130 + 420 * to_c + (1 - e_in) * 80
        y_p = 1150 + 400 * to_c + (1 - e_in) * 80
        x_top = 330 + (1 - e_in) * -520 + to_c * 60
        x_p = 790 + (1 - e_in) * 520 - to_c * 70
        fl = math.sin(t * 1.6) * 8
        paste(img, TOP, x_top, y_top + fl, sc, e_in)
        paste(img, PANTS, x_p, y_p - fl, sc, e_in)
    if 5.76 <= t < 9.6:
        p = eio(k(t, 5.9, 1.0))
        v = int(round(280 * p))
        punch = 1 + 0.07 * math.sin(math.pi * k(t, 7.72, 0.3)) + 0.05 * math.sin(math.pi * k(t, 8.24, 0.3))
        a = eo(k(t, 5.8, 0.25))
        num = big_num(f'{v} €', 300, RED)
        paste(img, num, 540, 900, punch * (0.9 + 0.1 * a), a)
        paste(img, PILL_VINTED, 540, 1130, 1.0, eo(k(t, 6.2, 0.3)))


def scene_dark(img, t):
    # D: supplier 9.19 -> 13.32
    img.alpha_composite(VGLOW if t < 13.3 or t >= 15.8 else Image.new('RGBA', (W, H), (0, 0, 0, 0)))
    if 9.19 <= t < 13.6:
        e = eback(k(t, 10.3, 0.6), 1.0)
        out = eio(k(t, 13.25, 0.35))
        paste(img, FLAT_L, 540, 1120 + (1 - e) * 600 - out * 160 + math.sin(t * 1.4) * 6, 0.86 * (0.9 + 0.1 * e), min(1, e * 1.4) * (1 - out))
        if t < 10.3:  # 'MON FOURNISSEUR ?' - box placeholder: subtle pulsing outline
            p = eo(k(t, 9.3, 0.5))
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            r = 120 + 12 * math.sin(t * 6)
            d.ellipse([540 - r, 1100 - r, 540 + r, 1100 + r], outline=VOLT + (int(200 * p),), width=8)
            d.text((540, 1100), '?', font=font(150), fill=VOLT + (int(255 * p),), anchor='mm')
            img.alpha_composite(lay)
        pa = eback(k(t, 11.44, 0.4), 1.4); pd = eback(k(t, 12.3, 0.4), 1.4)
        y = 1600 - out * 60
        paste(img, PILL_AUTH, 540 - PILL_DEST.width / 2 - 12 + 0, y, pa, min(1, pa) * (1 - out)) if t < 12.3 else None
        if t >= 12.3:
            gapx = 24
            tw = PILL_AUTH.width + PILL_DEST.width + gapx
            paste(img, PILL_AUTH, 540 - tw / 2 + PILL_AUTH.width / 2, y, 1.0, 1 - out)
            paste(img, PILL_DEST, 540 + tw / 2 - PILL_DEST.width / 2, y, pd, min(1, pd) * (1 - out))
    # E: price split 13.32 -> 15.8
    if 13.3 <= t < 16.0:
        out = eio(k(t, 15.7, 0.3))
        a = eo(k(t, 13.32, 0.3)) * (1 - out)
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        x0, x1, y0, hh = 110, 970, 960, 150
        split = eio(k(t, 13.6, 0.35))
        drop = eio(k(t, 13.9, 0.5))
        segw = (x1 - x0 - 2 * 24 * split) / 3
        for i in range(3):
            sx = x0 + i * (segw + 24 * split)
            yy = y0 + (drop * 140 if i > 0 else 0)
            al = a * (1 - drop if i > 0 else 1)
            col = (VOLT if (i == 0 and drop > 0.5) else (255, 255, 255))
            d.rounded_rectangle([sx, yy, sx + segw, yy + hh], 26, fill=col + (int(255 * al),))
        if split < 0.05:
            d.text((540, y0 + hh / 2 + 4), '280 €', font=font(84), fill=INK + (int(255 * a),), anchor='mm')
        lab = eo(k(t, 14.1, 0.35))
        d.text((x0 + segw / 2, y0 + hh / 2 + 4), '÷3', font=font(84), fill=INK + (int(255 * a * lab),), anchor='mm')
        img.alpha_composite(lay)
        big = big_num('3X', 360, VOLT)
        paste(img, big, 540, 1500, 0.85 + 0.15 * eback(k(t, 14.16, 0.4)), a * eo(k(t, 14.16, 0.3)))
        if t >= 14.64:  # whisper: dim
            dim = math.sin(math.pi * clamp((t - 14.64) / 1.1)) * 0.45
            img.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255 * dim))))
    # F: CTA 15.84 -> end
    if t >= 15.7:
        e = eback(k(t, 15.8, 0.55), 1.0)
        paste(img, FLAT_L, 430, 1130 + (1 - e) * 500 + math.sin(t * 1.4) * 6, 0.6, min(1, e * 1.4))
        pointer(img, t, 16.04)
        pb = eback(k(t, 16.6, 0.4), 1.4)
        paste(img, PILL_BIO, 540, 1640, pb, min(1, pb))


AV = (995, 1035)


def pointer(img, t, t0):
    if t < t0: return
    p = eback(k(t, t0, 0.4), 1.6)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    cx, cy = AV
    for j in range(2):
        ph = ((t - t0) * 0.9 + j / 2) % 1
        r = (66 + ph * 70) * p
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=VOLT + (int(220 * (1 - ph)),), width=6)
    r = 66 * p
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=VOLT + (255,), width=9)
    bx = 860 + math.sin((t - t0) * 6) * 14
    a = int(255 * min(1, p))
    d.line([(bx - 150, cy), (bx - 10, cy)], fill=VOLT + (a,), width=12)
    d.polygon([(bx + 8, cy), (bx - 44, cy - 34), (bx - 44, cy + 34)], fill=VOLT + (a,))
    img.alpha_composite(lay)


def wipe(img, t, t0, col, d=0.45):
    """Panel sweeping bottom -> top; returns True once the new scene should show beneath."""
    p = k(t, t0, d)
    return p


def render(t):
    dark = t >= 9.4
    img = (BG_D if dark else BG_L).copy()
    if not dark:
        scene_light(img, t)
    else:
        scene_dark(img, t)
    # transition light -> dark: black panel rises 9.0 -> 9.4 then the dark scene is revealed
    if 8.95 <= t < 9.4:
        p = eio(k(t, 8.95, 0.45))
        img.alpha_composite(Image.new('RGBA', (W, int(H * p) + 1), NIGHT + (255,)), (0, H - int(H * p) - 1))
    headline(img, t, dark)
    img.alpha_composite(GRAIN[int(t * FPS) % 4])
    if t < 0.12: img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(255 * (1 - t / 0.12)))))
    return img.convert('RGB')


# ------------------------------------------------------------------ audio (soft, minimal)
def sfx_track():
    n = int(DUR * SR); out = np.zeros(n)
    def add(t0, sig, g):
        i = int(t0 * SR); j = min(n, i + len(sig)); out[i:j] += sig[:j - i] * g
    tt = lambda d: np.arange(int(d * SR)) / SR
    def whoosh(d=0.5):
        x = np.random.default_rng(1).standard_normal(int(d * SR))
        # moving low-pass by cumulative average with varying window
        y = np.convolve(x, np.ones(40) / 40, 'same')
        env = np.sin(np.pi * np.linspace(0, 1, len(y))) ** 2
        return y * env * 3
    def impact():
        x = tt(0.6); return np.sin(2 * np.pi * (55 + 40 * np.exp(-x * 20)) * x) * np.exp(-x * 7)
    def bleep(d=0.48):
        x = tt(d); e = np.minimum(1, np.minimum(x / 0.01, (d - x) / 0.01))
        return np.sin(2 * np.pi * 1000 * x) * e
    def tick():
        x = tt(0.03); return np.sin(2 * np.pi * 2200 * x) * np.exp(-x * 160)
    add(0.0, impact(), 0.5)
    add(2.96, bleep(), 0.28)
    add(3.5, whoosh(0.5), 0.35)
    add(5.85, impact(), 0.45)
    for i in range(10): add(5.9 + i * 0.1 * (1 + i * 0.08), tick(), 0.12)
    add(8.9, whoosh(0.6), 0.4)
    add(10.3, impact(), 0.3)
    add(13.6, tick(), 0.25); add(13.9, whoosh(0.4), 0.25)
    add(15.6, whoosh(0.5), 0.3)
    add(16.04, tick(), 0.25)
    return out


def main():
    prev = os.environ.get('PREVIEW')
    if prev:
        ts = [float(x) for x in prev.split(',')]
        th = [render(x).resize((270, 480)) for x in ts]
        sh = Image.new('RGB', (270 * min(8, len(th)), 480 * math.ceil(len(th) / 8)))
        for i, im in enumerate(th): sh.paste(im, ((i % 8) * 270, (i // 8) * 480))
        p = os.path.join(SCR, 'preview_division.jpg'); sh.save(p); print('preview', p); return
    wav = os.path.join(SCR, 'division_sfx.wav')
    s = sfx_track()
    import wave
    with wave.open(wav, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(s, -1, 1) * 32767).astype(np.int16).tobytes())
    af = ('[1:a]volume=0.5[s];[2:a]apad[v];[v][s]amix=inputs=2:duration=first:normalize=0,'
          'loudnorm=I=-14:TP=-1.5:LRA=11[a]')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
           '-i', '-', '-i', wav, '-i', VO, '-filter_complex', af, '-map', '0:v', '-map', '[a]', '-t', str(DUR),
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
           '-movflags', '+faststart', OUT]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(render(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('done', OUT)


if __name__ == '__main__':
    main()

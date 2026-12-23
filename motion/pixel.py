"""Tiny pixel-art engine for the 8-bit videos (73, 74): low-res canvas 180x320 upscaled x6 with nearest
neighbour, a hand-made 5x7 bitmap font with French accents, pixelated product sprites, CRT scanlines and
chiptune-style sound effects."""
import functools, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from b3common import SCR, SR, run, mixer
from beat import PRODS

LW, LH, S = 180, 320, 6
W, H = LW * S, LH * S

# 5x7 glyphs, rows top->bottom, '#' = on
_RAW = {
    'A': '.###.|#...#|#...#|#####|#...#|#...#|#...#', 'B': '####.|#...#|#...#|####.|#...#|#...#|####.',
    'C': '.####|#....|#....|#....|#....|#....|.####', 'D': '####.|#...#|#...#|#...#|#...#|#...#|####.',
    'E': '#####|#....|#....|####.|#....|#....|#####', 'F': '#####|#....|#....|####.|#....|#....|#....',
    'G': '.####|#....|#....|#..##|#...#|#...#|.####', 'H': '#...#|#...#|#...#|#####|#...#|#...#|#...#',
    'I': '#####|..#..|..#..|..#..|..#..|..#..|#####', 'J': '....#|....#|....#|....#|....#|#...#|.###.',
    'K': '#...#|#..#.|#.#..|##...|#.#..|#..#.|#...#', 'L': '#....|#....|#....|#....|#....|#....|#####',
    'M': '#...#|##.##|#.#.#|#.#.#|#...#|#...#|#...#', 'N': '#...#|##..#|#.#.#|#..##|#...#|#...#|#...#',
    'O': '.###.|#...#|#...#|#...#|#...#|#...#|.###.', 'P': '####.|#...#|#...#|####.|#....|#....|#....',
    'Q': '.###.|#...#|#...#|#...#|#.#.#|#..#.|.##.#', 'R': '####.|#...#|#...#|####.|#.#..|#..#.|#...#',
    'S': '.####|#....|#....|.###.|....#|....#|####.', 'T': '#####|..#..|..#..|..#..|..#..|..#..|..#..',
    'U': '#...#|#...#|#...#|#...#|#...#|#...#|.###.', 'V': '#...#|#...#|#...#|#...#|#...#|.#.#.|..#..',
    'W': '#...#|#...#|#...#|#.#.#|#.#.#|##.##|#...#', 'X': '#...#|#...#|.#.#.|..#..|.#.#.|#...#|#...#',
    'Y': '#...#|#...#|.#.#.|..#..|..#..|..#..|..#..', 'Z': '#####|....#|...#.|..#..|.#...|#....|#####',
    '0': '.###.|#..##|#.#.#|#.#.#|#.#.#|##..#|.###.', '1': '..#..|.##..|..#..|..#..|..#..|..#..|.###.',
    '2': '.###.|#...#|....#|...#.|..#..|.#...|#####', '3': '####.|....#|....#|.###.|....#|....#|####.',
    '4': '#...#|#...#|#...#|#####|....#|....#|....#', '5': '#####|#....|#....|####.|....#|....#|####.',
    '6': '.###.|#....|#....|####.|#...#|#...#|.###.', '7': '#####|....#|...#.|..#..|..#..|..#..|..#..',
    '8': '.###.|#...#|#...#|.###.|#...#|#...#|.###.', '9': '.###.|#...#|#...#|.####|....#|....#|.###.',
    ' ': '.....|.....|.....|.....|.....|.....|.....', '!': '..#..|..#..|..#..|..#..|..#..|.....|..#..',
    '?': '.###.|#...#|....#|...#.|..#..|.....|..#..', '.': '.....|.....|.....|.....|.....|.....|..#..',
    ',': '.....|.....|.....|.....|.....|..#..|.#...', ':': '.....|..#..|.....|.....|.....|..#..|.....',
    "'": '..#..|..#..|.#...|.....|.....|.....|.....', '-': '.....|.....|.....|.###.|.....|.....|.....',
    '€': '..###|.#...|####.|.#...|####.|.#...|..###', '/': '....#|...#.|...#.|..#..|.#...|.#...|#....',
    '÷': '.....|..#..|.....|#####|.....|..#..|.....', '>': '.#...|..#..|...#.|....#|...#.|..#..|.#...',
    '<': '...#.|..#..|.#...|#....|.#...|..#..|...#.', '+': '.....|..#..|..#..|#####|..#..|..#..|.....',
    '=': '.....|.....|#####|.....|#####|.....|.....', '(': '...#.|..#..|.#...|.#...|.#...|..#..|...#.',
    ')': '.#...|..#..|...#.|...#.|...#.|..#..|.#...', '*': '.....|#.#.#|.###.|#####|.###.|#.#.#|.....',
    '♥': '.....|.#.#.|#####|#####|.###.|..#..|.....', '✓': '.....|....#|...#.|#.#..|.#...|.....|.....',
    '█': '#####|#####|#####|#####|#####|#####|#####', '_': '.....|.....|.....|.....|.....|.....|#####',
    '▶': '#....|##...|###..|####.|###..|##...|#....', '$': '..#..|.####|#.#..|.###.|..#.#|####.|..#..',
}
_G = {k: v.replace('|', '').replace('.', ' ') for k, v in _RAW.items()}
_ACC = {'É': ('E', 'acute'), 'È': ('E', 'grave'), 'Ê': ('E', 'circ'), 'À': ('A', 'grave'), 'Â': ('A', 'circ'),
        'Ç': ('C', 'ced'), 'Ô': ('O', 'circ'), 'Û': ('U', 'circ'), 'Î': ('I', 'circ'), 'Ù': ('U', 'grave')}


def _glyph(ch):
    """Return a 5x10 bool array: 2 rows for accents, 7 rows body, 1 row descender."""
    g = np.zeros((10, 5), bool)
    base, acc = (ch, None)
    if ch in _ACC: base, acc = _ACC[ch]
    s = _G.get(base, _G['?'])
    g[2:9] = np.array([c == '#' for c in s]).reshape(7, 5)
    if acc == 'acute': g[0, 3] = g[1, 2] = True
    if acc == 'grave': g[0, 1] = g[1, 2] = True
    if acc == 'circ': g[0, 2] = g[1, 1] = g[1, 3] = True
    if acc == 'ced': g[9, 2] = True
    return g


@functools.lru_cache(None)
def text_img(txt, col, scale=1, shadow=(0, 0, 0), spacing=1):
    txt = txt.upper()
    w = len(txt) * (5 + spacing) - spacing
    im = Image.new('RGBA', (w + 1, 11), (0, 0, 0, 0))
    a = np.zeros((11, w + 1, 4), np.uint8)
    for i, ch in enumerate(txt):
        g = _glyph(ch)
        x = i * (5 + spacing)
        if shadow is not None:
            m = a[1:11, x + 1:x + 6]
            m[g] = shadow + (255,)
        m = a[0:10, x:x + 5]
        m[g] = col + (255,)
    im = Image.fromarray(a, 'RGBA')
    if scale != 1: im = im.resize((im.width * scale, im.height * scale), Image.NEAREST)
    return im


def ptext(img, txt, x, y, col=(255, 255, 255), scale=1, anchor='m', shadow=(0, 0, 0)):
    im = text_img(txt, col, scale, shadow)
    if anchor == 'm': x -= im.width // 2
    elif anchor == 'r': x -= im.width
    img.alpha_composite(im, (int(round(x)), int(round(y - im.height // 2))))
    return im.width


def blit(img, im, x, y):
    """Paste centred at (x, y), clipping at the canvas edges."""
    x0, y0 = int(round(x - im.width / 2)), int(round(y - im.height / 2))
    cx0, cy0 = max(0, x0), max(0, y0)
    cx1, cy1 = min(img.width, x0 + im.width), min(img.height, y0 + im.height)
    if cx1 <= cx0 or cy1 <= cy0: return
    img.alpha_composite(im.crop((cx0 - x0, cy0 - y0, cx1 - x0, cy1 - y0)), (cx0, cy0))


@functools.lru_cache(None)
def sprite(name, h, outline=(10, 10, 14), colors=20, glow=None):
    """Pixelate a product cutout: nearest downscale, palette quantize, hard alpha, 1px outline."""
    path = os.path.join(SCR, dict((n, p) for n, _, p in PRODS)[name]) if name in dict((n, 0) for n, _, _ in PRODS) else name
    im = Image.open(path).convert('RGBA')
    bb = im.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()
    im = im.crop(bb)
    w = max(1, round(im.width * h / im.height))
    sm = im.resize((w, h), Image.BOX)
    a = np.array(sm.getchannel('A')) > 110
    rgb = sm.convert('RGB').quantize(colors, method=Image.Quantize.MEDIANCUT).convert('RGB')
    arr = np.array(rgb)
    out = np.zeros((h + 2, w + 2, 4), np.uint8)
    # outline
    pad = np.zeros((h + 2, w + 2), bool); pad[1:-1, 1:-1] = a
    grow = pad.copy()
    grow[1:, :] |= pad[:-1, :]; grow[:-1, :] |= pad[1:, :]; grow[:, 1:] |= pad[:, :-1]; grow[:, :-1] |= pad[:, 1:]
    out[grow & ~pad] = outline + (255,)
    body = out[1:-1, 1:-1]
    body[a] = np.dstack([arr, np.full(arr.shape[:2], 255, np.uint8)])[a]
    return Image.fromarray(out, 'RGBA')


def rect(img, x0, y0, x1, y1, col):
    if len(col) == 4 and col[3] < 255:
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
        ImageDraw.Draw(lay).rectangle([x0, y0, x1, y1], fill=col)
        img.alpha_composite(lay); return
    ImageDraw.Draw(img).rectangle([x0, y0, x1, y1], fill=col[:3] + (255,))


def box(img, x0, y0, x1, y1, fill=(16, 16, 40), border=(255, 255, 255), border2=(90, 90, 140)):
    """RPG dialog box with a double pixel border."""
    d = ImageDraw.Draw(img)
    d.rectangle([x0, y0, x1, y1], fill=border2 + (255,))
    d.rectangle([x0 + 1, y0 + 1, x1 - 1, y1 - 1], fill=border + (255,))
    d.rectangle([x0 + 2, y0 + 2, x1 - 2, y1 - 2], fill=fill + (255,))


def wrap(txt, maxc):
    lines, cur = [], ''
    for w in txt.split():
        if cur and len(cur) + 1 + len(w) > maxc: lines.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    if cur: lines.append(cur)
    return lines


def dialog(img, t, words, t0, t1, y0=258, y1=314, col=(255, 255, 255), accent=None, maxc=26):
    """Typewriter dialog box: words appear at their VO timestamp."""
    if not (t0 - 0.05 <= t < t1): return
    box(img, 6, y0, LW - 7, y1)
    shown = [w for ts, w in words if t0 - 0.05 <= ts <= t and ts < t1]
    lines = wrap(' '.join(shown), maxc)[-4:]
    for i, l in enumerate(lines):
        x = 13
        for w in l.split():
            c = (accent or {}).get(w, col)
            x += ptext(img, w, x, y0 + 10 + i * 12, c, 1, anchor='l') + 6
    if int(t * 4) % 2 == 0:
        ptext(img, '>', LW - 16, y1 - 8, (255, 220, 80), 1)


def upscale(img, t=0.0, shake=(0, 0), flash=None):
    im = img.convert('RGB')
    if flash:
        col, a = flash
        if a > 0: im = Image.blend(im, Image.new('RGB', im.size, col), min(1, a))
    big = im.resize((W, H), Image.NEAREST)
    if shake != (0, 0):
        big = big.transform(big.size, Image.AFFINE, (1, 0, -shake[0] * S, 0, 1, -shake[1] * S))
    big = big.convert('RGBA')
    big.alpha_composite(SCAN)
    big.alpha_composite(VIGN)
    return big.convert('RGB')


_sc = np.zeros((H, W, 4), np.uint8)
_sc[S - 1::S, :, 3] = 38
SCAN = Image.fromarray(_sc, 'RGBA')
_yy, _xx = np.mgrid[0:H, 0:W]
_r = np.sqrt(((_xx - W / 2) / (W * 0.62)) ** 2 + ((_yy - H / 2) / (H * 0.62)) ** 2)
VIGN = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (np.clip(_r - 0.55, 0, 1) * 330).clip(0, 200).astype(np.uint8)]), 'RGBA')


def stars(img, t, n=40, seed=3, speed=4, col=(255, 255, 255)):
    rng = np.random.default_rng(seed)
    pts = rng.random((n, 3))
    d = ImageDraw.Draw(img)
    for x, y, s in pts:
        xx = int((x * LW - t * speed * (0.3 + s)) % LW); yy = int(y * LH * 0.7)
        if (int(t * 3 + s * 10) % 5) != 0:
            d.point((xx, yy), fill=col + (int(120 + 135 * s),))


def particles(img, t, t0, x, y, n=18, col=(255, 210, 60), seed=1, life=1.0, spread=40, grav=60):
    if not (t0 <= t < t0 + life): return
    rng = np.random.default_rng(seed)
    dt = t - t0
    d = ImageDraw.Draw(img)
    for vx, vy in rng.normal(0, 1, (n, 2)):
        px = x + vx * spread * dt; py = y + (vy * spread - 30) * dt + grav * dt * dt
        a = int(255 * (1 - dt / life))
        d.rectangle([px, py, px + 1, py + 1], fill=col + (a,))


def ease(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


def kk(t, t0, d): return max(0.0, min(1.0, (t - t0) / d))


# ------------------------------------------------------------------ chiptune sfx
def _t(d): return np.arange(int(d * SR)) / SR


def square(f, d, duty=0.5, vol=1.0, decay=6.0):
    x = _t(d)
    ph = (x * f) % 1
    return np.where(ph < duty, 1.0, -1.0) * np.exp(-x * decay) * vol


def sweep(f0, f1, d, duty=0.5, decay=3.0):
    x = _t(d)
    f = f0 + (f1 - f0) * x / d
    ph = np.cumsum(f) / SR % 1
    return np.where(ph < duty, 1.0, -1.0) * np.exp(-x * decay)


def coin():
    return np.concatenate([square(988, 0.06, decay=2), square(1319, 0.22, decay=10)])


def blip(f=880):
    return square(f, 0.05, 0.25, decay=40)


def arp(notes, step=0.07, last=0.3, duty=0.5):
    return np.concatenate([square(f, step, duty, decay=4) for f in notes[:-1]] + [square(notes[-1], last, duty, decay=5)])


def noise_hit(d=0.3, seed=1):
    x = _t(d)
    n = np.random.default_rng(seed).choice([-1.0, 1.0], len(x))
    n = np.repeat(n[::6], 6)[:len(x)]
    return n * np.exp(-x * 14)


GAMEOVER_JINGLE = lambda: arp([523, 494, 466, 440, 415, 392, 370, 330], 0.1, 0.5, 0.5)
LEVEL_JINGLE = lambda: arp([523, 659, 784, 1047, 784, 1047, 1319], 0.08, 0.5, 0.25)

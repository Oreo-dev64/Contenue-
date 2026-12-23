"""Helpers for videos 78-80: the delivery photos sent back after a parcel (Drive, 12/12), as glowing story cards
or as a full-bleed camera that pans/zooms between regions, plus focus brackets."""
import functools
from kit20 import *

PH_DIR = os.path.join(SCR, 'avis2')  # 1080x1920 photos, foot in 8393 already blurred
PHOTOS = ['8391', '8395', '8396', '8392', '8389', '8394', '8393']
VO22 = os.path.join(SCR, 'dl_vo22')


@functools.lru_cache(None)
def photo(n):
    return Image.open(os.path.join(PH_DIR, n + '.jpg')).convert('RGB')


@functools.lru_cache(None)
def pcard(n, w, glow_col=None, glow=0.6):
    """Story card of photo n, w px wide (pad 90 around, see phone_card)."""
    return phone_card(grade(photo(n), 0.95, 1.06), w, 40, WHITE, glow_col, glow, 5)


def cam(n, cx, cy, cw):
    """9:16 crop of photo n (cw wide, centre clamped inside) scaled to the full frame; returns (img, map)."""
    ph = photo(n)
    ch = cw * 16 / 9
    cw = min(cw, 1080); ch = min(ch, 1920)
    cx = min(max(cx, cw / 2), 1080 - cw / 2); cy = min(max(cy, ch / 2), 1920 - ch / 2)
    box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    im = ph.transform((W, H), Image.EXTENT, box, Image.BICUBIC).convert('RGBA')
    s = W / cw
    return im, (lambda x, y: ((x - box[0]) * s, (y - box[1]) * s))


def lerp(a, b, p): return a + (b - a) * p


def camera_path(t, keys, move=0.45):
    """keys: [(t, photo, cx, cy, cw)]. Smooth pan between keys on the same photo, cut (whip) between photos.
    Returns (photo, cx, cy, cw, whip) where whip 0..1 peaks right at a photo change."""
    cur = keys[0]
    for i, kk in enumerate(keys):
        if t >= kk[0]: cur = kk; idx = i
    if t < keys[0][0]: return keys[0][1], keys[0][2], keys[0][3], keys[0][4], 0
    prev = keys[idx - 1] if idx > 0 else cur
    p = eio(k(t, cur[0], move))
    if prev[1] == cur[1]:
        return cur[1], lerp(prev[2], cur[2], p), lerp(prev[3], cur[3], p), lerp(prev[4], cur[4], p), 0
    whip = max(0, 1 - (t - cur[0]) / 0.18)
    return cur[1], cur[2], cur[3], cur[4] * (1 + 0.25 * (1 - eo(k(t, cur[0], 0.35)))), whip


def brackets(img, x0, y0, x1, y1, p, col, L=70, width=9):
    """Four corner brackets that slide in from outside (p 0..1)."""
    if p <= 0: return
    o = 60 * (1 - eo(p))
    x0 -= o; y0 -= o; x1 += o; y1 += o
    a = int(255 * min(1, p * 1.5))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for (x, y, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        d.line([(x, y + sy * L), (x, y), (x + sx * L, y)], fill=col + (a,), width=width, joint='curve')
    g = lay.filter(ImageFilter.GaussianBlur(10)); img.alpha_composite(g); img.alpha_composite(lay)


def darken(img, a, col=(0, 0, 0)):
    if a > 0: img.alpha_composite(Image.new('RGBA', (W, H), col + (int(255 * min(1, a)),)))


def spot(img, x0, y0, x1, y1, a):
    """Dim everything outside a rounded rectangle."""
    if a <= 0: return
    m = Image.new('L', (W, H), int(255 * a))
    ImageDraw.Draw(m).rounded_rectangle([x0, y0, x1, y1], 30, fill=0)
    m = m.filter(ImageFilter.GaussianBlur(26))
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 255)); sh.putalpha(m)
    img.alpha_composite(sh)

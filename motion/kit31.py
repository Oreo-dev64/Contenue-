"""Main account (sidorf.kv) native TikTok kit: real Vinted listing cards vs the supplier's destock footage.

Builds on kit30.Native (full-bleed stock, punch zoom, hook box, Anton captions, price stickers) and adds:
grid of six listing cards, single card, a row of cards, a left/right split (Vinted | destock), a price
counter that rolls between keyframes. No monkey badge on this account.
"""
import functools
import math
import os
from PIL import Image, ImageFilter
import kit30
from kit30 import *  # noqa: F401,F403

kit30.badge = lambda *a, **k: None

VDIR = os.path.join(SCR, 'vinted')
S = 1170 / 924
CW = 540
GREEN = (40, 200, 110)


@functools.lru_cache(None)
def logo():
    im = Image.open(os.path.join(VDIR, 'v1.png')).convert('RGB')
    return im.crop((int(22 * S), int(195 * S), int(210 * S), int(270 * S)))


@functools.lru_cache(None)
def card(i):
    """Listing card: Vinted logo, main photo, title and price. Thumbnails (hands) and seller left out."""
    ph = Image.open(os.path.join(VDIR, f'ph{i}.png')).convert('RGB')
    tt = Image.open(os.path.join(VDIR, f'tt{i}.png')).convert('RGB')
    pw = CW - 30
    crop_h = int(ph.width * 1.3)
    y0 = (ph.height - crop_h) // 2
    ph = ph.crop((0, y0, ph.width, y0 + crop_h)).resize((pw, int(pw * 1.3)), Image.LANCZOS)
    tt = tt.resize((pw, int(tt.height * pw / tt.width)), Image.LANCZOS)
    lg = logo()
    lg = lg.resize((int(lg.width * 64 / lg.height), 64), Image.LANCZOS)
    h = 15 + 64 + 12 + ph.height + 10 + tt.height + 12
    shadow = rrect(CW + 24, h + 24, (0, 0, 0), 40, 110).filter(ImageFilter.GaussianBlur(10))
    out = Image.new('RGBA', shadow.size, (0, 0, 0, 0))
    out.alpha_composite(shadow, (0, 8))
    c = rrect(CW, h, WHITE, 30).copy()
    c.paste(lg, (15, 15))
    c.paste(ph, (15, 91))
    c.paste(tt, (15, 91 + ph.height + 10))
    out.alpha_composite(c, (12, 4))
    return out


@functools.lru_cache(None)
def total_sticker(txt, col=RED):
    w = stroke_word(txt, 190, WHITE, 12)
    b = rrect(w.width + 80, w.height + 50, col, 34).copy()
    b.alpha_composite(w, (40, 25))
    return b


@functools.lru_cache(None)
def tag(txt, col):
    w = stroke_word(txt, 84, WHITE, 8)
    b = rrect(w.width + 50, w.height + 26, col, 22).copy()
    b.alpha_composite(w, (25, 13))
    return b


def euros(n):
    return f'{n // 1000} {n % 1000:03d} €' if n >= 1000 else f'{n} €'


GRID = [(1, 200, 735), (2, 540, 735), (3, 880, 735), (4, 200, 1225), (5, 540, 1225), (6, 880, 1225)]
ROT = (-4, 3, -2, 2, -3, 4)


class Main(Native):
    """Extra seg keys: grid (bool), card (i), cs (scale), row [(i, x, y, sc, t)], split (i),
    total [(t, value), ...] rolling counter, tp (counter pos)."""

    def __init__(self, name, dur, segs, top=None, cap_y=1540):
        super().__init__(name, dur, segs, top)
        self.caps = BigCaps(words(name), y=cap_y)

    def bg(self, img_t, t, t0, a):
        img = super().bg(img_t, t, t0, a)
        dt = t - t0
        lead = 0.3 if t0 == 0 else 0.0  # first frame already filled
        if a.get('grid'):
            z = 1 + 0.012 * t
            for j, (ci, x, y) in enumerate(GRID):
                s = spring(dt + lead - 0.04 * j, 12, 6) * 0.56 * z
                put(img, card(ci), 540 + (x - 540) * z, 980 + (y - 980) * z, s, ROT[j])
        if a.get('card'):
            put(img, card(a['card']), 540, a.get('cy', 965) + 8 * math.sin(2 * t),
                spring(dt + lead, 11, 6) * a.get('cs', 0.9), -2 + 1.5 * math.sin(1.4 * t))
        for j, (ci, x, y, sc, ts) in enumerate(a.get('row', [])):
            if t >= ts - lead:
                put(img, card(ci), x, y + 6 * math.sin(2 * t + j), spring(t - ts + lead, 12, 6) * sc, ROT[j])
        if a.get('split'):
            img.alpha_composite(Image.new('RGBA', (W // 2, H), (12, 12, 16, 235)), (0, 0))
            put(img, Image.new('RGBA', (8, H), WHITE + (255,)), 540, H // 2)
            put(img, card(a['split']), 270, 1010, spring(dt + lead, 11, 6) * 0.8, -2)
            put(img, tag('VINTED', RED), 270, 480, spring(dt + lead, 12, 7), -3)
            if t >= a.get('rt', 0):
                put(img, tag('DÉSTOCKAGE', GREEN), 810, 480, spring(t - a.get('rt', 0) + lead, 12, 7), 3)
        if a.get('total'):
            kf = a['total']
            if t < kf[0][0]:
                txt = '? €'
            else:
                prev = v = a.get('tfrom', 0)
                for tk, vk in kf:
                    if t >= tk:
                        v = prev + (vk - prev) * eo(min(1, (t - tk) / 0.5))
                        prev = vk
                txt = euros(int(round(v / 10) * 10) if v > 200 else int(round(v)))
            last = max(ta for ta, _ in kf)
            pulse = 1 + 0.1 * max(0, 1 - abs(t - last) / 0.15)
            px, py = a.get('tp', (540, 985))
            put(img, total_sticker(txt), px, py, min(1.0, 0.85 + dt * 0.6) * pulse, -6)
        return img

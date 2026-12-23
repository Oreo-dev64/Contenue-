"""Sidorf main account - 1 070 EUR: six Nike running pieces at Vinted prices, then the destock stock.

Hook: a grid of six real Vinted listings with a rolling total, then one listing per price,
then the supplier's stock footage with the same models. Comment-bait CTA (no Discord line).
"""
import functools
import math
import os
from PIL import Image, ImageDraw, ImageFilter
import kit30
from kit30 import *

kit30.badge = lambda *a, **k: None  # main account: no monkey badge

VDIR = os.path.join(SCR, 'vinted')
S = 1170 / 924
CW = 540  # card width


@functools.lru_cache(None)
def logo():
    im = Image.open(os.path.join(VDIR, 'v1.png')).convert('RGB')
    return im.crop((int(22 * S), int(195 * S), int(210 * S), int(270 * S)))


@functools.lru_cache(None)
def card(i):
    """White rounded card: Vinted logo, listing photo, title + price block (no hands, no seller)."""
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
    y = 15 + 64 + 12
    c.paste(ph, (15, y))
    y += ph.height + 10
    c.paste(tt, (15, y))
    out.alpha_composite(c, (12, 4))
    return out


@functools.lru_cache(None)
def total_sticker(txt):
    w = stroke_word(txt, 190, WHITE, 12)
    b = rrect(w.width + 80, w.height + 50, RED, 34).copy()
    b.alpha_composite(w, (40, 25))
    return b


GRID = [(1, 200, 735), (2, 540, 735), (3, 880, 735), (4, 200, 1225), (5, 540, 1225), (6, 880, 1225)]


class Vinted(Native):
    def bg(self, img_t, t, t0, a):
        img = super().bg(img_t, t, t0, a)
        dt = t - t0
        if a.get('grid'):
            z = 1 + 0.012 * t
            for j, (ci, x, y) in enumerate(GRID):
                s = spring(t + 0.3 - 0.04 * j, 12, 6) * 0.56 * z
                if 2.24 <= t < 2.6: s *= 1 + 0.06 * math.sin((t - 2.24) / 0.36 * math.pi)
                put(img, card(ci), 540 + (x - 540) * z, 980 + (y - 980) * z, s, (-4, 3, -2, 2, -3, 4)[j])
            tt = min(1.0, t / 0.8)
            n = int(round((480 + 590 * eo(tt)) / 10) * 10) if t < 0.8 else 1070
            txt = f'{n // 1000} {n % 1000:03d} €' if n >= 1000 else f'{n} €'
            put(img, total_sticker(txt), 540, 985, min(1.0, 0.85 + t * 0.6) * (1 + 0.08 * max(0, 1 - abs(t - 0.85) / 0.15)), -6)
        if a.get('card'):
            put(img, card(a['card']), 540, 900 + 8 * math.sin(2 * t), spring(dt, 11, 6) * a.get('cs', 0.98),
                -2 + 1.5 * math.sin(1.4 * t))
        return img


V = Vinted('s_vinted', 18.6, [
    (0, {'bg': 'blur:v8b', 'grid': True}),
    (4.08, {'bg': 'blur:v8b', 'card': 3, 'price': ('180 €', 'LE PANTALON', 4.1, None), 'pp': (800, 520)}),
    (6.4, {'bg': 'blur:v8a', 'card': 6, 'price': ('260 €', 'LA VESTE', 6.42, None), 'pp': (800, 520),
           'shake': [6.4]}),
    (8.48, {'bg': 'blur:v6vest', 'card': 1, 'price': ('150 €', None, 8.5, None), 'pp': (800, 520)}),
    (8.85, {'bg': 'blur:v6vest', 'card': 2, 'price': ('180 €', None, 8.87, None), 'pp': (800, 520)}),
    (9.2, {'bg': 'blur:v6vest', 'card': 4, 'price': ('170 €', None, 9.22, None), 'pp': (800, 520),
           'shake': [9.2]}),
    (9.55, {'bg': 'blur:v6vest', 'card': 5, 'price': ('130 €', None, 9.57, None), 'pp': (800, 520)}),
    (10.0, {'bg': 'clip:v8a', 'top': 'MOI, JE PRENDS|LES MÊMES MODÈLES', 'big': ('MÊMES', 10.88, YEL)}),
    (11.76, {'bg': 'clip:v6jog', 'top': 'MOI, JE PRENDS|LES MÊMES MODÈLES', 'big': ('NEUFS', 11.76, WHITE),
             'shake': [11.76]}),
    (12.4, {'bg': 'clip:v8c', 'top': 'EN DÉSTOCKAGE'}),
    (13.36, {'bg': 'clip:v8b', 'top': 'EN DÉSTOCKAGE', 'price': ('180 €', 'PRIX VINTED', 13.4, 14.72),
             'big': ('JAMAIS', 14.72, YEL), 'by': 1150, 'shake': [14.72]}),
    (15.32, {'bg': 'clip:v2lot', 'top': 'ÉCRIS « STOCK »|EN COMMENTAIRE', 'big': ('STOCK', 16.8, YEL)}),
], top='6 PIÈCES NIKE|SUR VINTED')
V.caps = BigCaps(words('s_vinted'), y=1560)

if __name__ == '__main__':
    V.run()

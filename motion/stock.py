"""Video 53 (~18 s): sneaker stock - dark 'rideau métallique' concept. A steel shutter flies up on the shout
'REGARDE-MOI ÇA !' to reveal the supplier's warehouse footage, a 'PRIX BOUTIQUE' hang tag gets a 'GROS FLOCO' stamp,
the bin is crossed out ('les invendus finissent pas à la poubelle'), the tag is cut into three on 'trois fois moins
cher', and the shutter slowly comes down again on 'ça va pas durer' -> Discord en bio sprayed on it."""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from dark import stage2, glow_num, pointer, headline, stamp, RED, WHITE, PILL_DEST
from division import W, H, INK, clamp, eo, eio, eback, k, paste, pill, font, rounded
from b3common import Clip, grade, mixer, whoosh, impact, tick, finish, run, SCR, tt

ACC = (255, 120, 50)
DUR = 17.9
VO = os.path.join(SCR, 'dl_vo17', 'stock.mp3')
CLIP = Clip('v4.mp4')
WX0, WY0, WX1, WY1 = 70, 500, 1010, 1760
WW, WH = WX1 - WX0, WY1 - WY0

# ---------- shutter
def make_shutter():
    im = Image.new('RGBA', (WW, WH + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sl = 56
    for y in range(0, WH + 40, sl):
        for j in range(sl):
            v = 48 + int(26 * math.sin(j / sl * math.pi)) - (10 if j > sl - 6 else 0)
            d.line([(0, y + j), (WW, y + j)], fill=(v, v, v + 4, 255))
        d.line([(0, y + sl - 2), (WW, y + sl - 2)], fill=(16, 16, 18, 255), width=3)
    d.rectangle([0, WH + 10, WW, WH + 40], fill=(28, 28, 30, 255))
    d.rounded_rectangle([WW / 2 - 70, WH + 16, WW / 2 + 70, WH + 34], 8, fill=(90, 90, 96, 255))
    return im


SHUT = make_shutter()
BIN_PILL = pill('DES CENTAINES DE BOÎTES', 40, ACC, INK)
PILL_NIKE = pill('NIKE · EN DÉSTOCKAGE', 40, WHITE, INK)
PILL_FOUR = pill('MON FOURNISSEUR', 44, ACC, INK)
PILL_BIO = pill('DISCORD EN BIO', 58, ACC, INK)


def footage(t, s, zoom=1.0):
    fr = grade(CLIP.at(s), 0.9, 1.08)
    ar = WW / WH
    ch = 720 / ar
    z = zoom
    cw2, ch2 = 720 / z, ch / z
    y0 = (1280 - ch2) / 2
    x0 = (720 - cw2) / 2
    return fr.crop((int(x0), int(y0), int(x0 + cw2), int(y0 + ch2))).resize((WW, WH), Image.BICUBIC)


def window(img, t, s, shutter_open, a=1.0, zoom=1.0, cx=540, cy=None, sc=1.0):
    """Footage window with the shutter covering (1 - shutter_open) of it."""
    win = Image.new('RGBA', (WW, WH), (0, 0, 0, 255))
    if shutter_open > 0.01:
        win.paste(footage(t, s, zoom), (0, 0))
    sy = int(-shutter_open * (WH + 40))
    win.alpha_composite(SHUT, (0, sy)) if sy > -(WH + 40) else None
    win = rounded(win, 36)
    pad = 60
    fr = Image.new('RGBA', (WW + 2 * pad, WH + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(fr)
    d.rounded_rectangle([pad - 4, pad - 4, pad + WW + 4, pad + WH + 4], 40, outline=ACC + (255,), width=4)
    fr = Image.alpha_composite(fr.filter(ImageFilter.GaussianBlur(18)), fr)
    fr.alpha_composite(win, (pad, pad))
    cy = cy if cy is not None else (WY0 + WY1) / 2
    paste(img, fr, cx, cy, sc, a)


# ---------- hang tag
def make_tag():
    w, h = 420, 620
    im = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pts = [(20 + 90, 20), (20 + w - 90, 20), (20 + w, 20 + 110), (20 + w, 20 + h), (20, 20 + h), (20, 20 + 110)]
    d.polygon(pts, fill=(245, 244, 240, 255))
    d.ellipse([20 + w / 2 - 26, 20 + 60, 20 + w / 2 + 26, 20 + 112], fill=(0, 0, 0, 0))
    d.text((20 + w / 2, 20 + 220), 'PRIX', font=font(64), fill=INK, anchor='mm')
    d.text((20 + w / 2, 20 + 300), 'BOUTIQUE', font=font(64), fill=INK, anchor='mm')
    d.text((20 + w / 2, 20 + 450), '€€€', font=font(130), fill=RED, anchor='mm')
    return im


TAG = make_tag()
STAMP = stamp('GROS FLOCO', 92, RED)


def tag_pieces():
    n = 3; w = TAG.width
    out = []
    for i in range(n):
        m = Image.new('L', TAG.size, 0)
        ImageDraw.Draw(m).rectangle([i * w / n, 0, (i + 1) * w / n, TAG.height], fill=255)
        p = TAG.copy(); p.putalpha(Image.fromarray(np.minimum(np.array(TAG.getchannel('A')), np.array(m))))
        out.append(p)
    return out


PIECES = tag_pieces()


def swinging_tag(img, t, t0, cx, cy, a=1.0):
    p = eback(k(t, t0, 0.5), 1.0)
    sw = math.sin((t - t0) * 5) * 10 * math.exp(-(t - t0) * 1.2)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.line([(cx, cy - 700), (cx, cy - 330)], fill=(200, 200, 200, int(220 * a * min(1, p))), width=4)
    img.alpha_composite(lay)
    paste(img, TAG, cx, cy - (1 - p) * 600, 1.35, a * min(1, p * 2), rot=sw)


def bin_icon(img, t, t0, cx, cy, a=1.0):
    p = eo(k(t, t0, 0.35))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    al = int(255 * p * a); c = WHITE + (al,)
    d.rounded_rectangle([cx - 150, cy - 140, cx + 150, cy + 200], 26, outline=c, width=14)
    d.line([(cx - 190, cy - 180), (cx + 190, cy - 180)], fill=c, width=14)
    d.rounded_rectangle([cx - 50, cy - 230, cx + 50, cy - 180], 12, outline=c, width=12)
    for x in (-70, 0, 70):
        d.line([(cx + x, cy - 90), (cx + x, cy + 150)], fill=c, width=12)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10))); img.alpha_composite(lay)
    if t >= 11.4:
        q = eo(k(t, 11.4, 0.25))
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        r = 260
        d.line([(cx - r, cy - r), (cx - r + 2 * r * q, cy - r + 2 * r * q)], fill=RED + (int(255 * a),), width=26)
        if q > 0.5:
            q2 = (q - 0.5) * 2
            d.line([(cx + r, cy - r), (cx + r - 2 * r * q2, cy - r + 2 * r * q2)], fill=RED + (int(255 * a),), width=26)
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(14))); img.alpha_composite(lay)


WORDS = [(0.336, 'REGARDE-MOI'), (0.8, 'ÇA !'), (1.726, 'DES'), (1.84, 'CENTAINES'), (2.44, 'DE'), (2.56, 'BOÎTES.'),
         (3.28, 'DES'), (3.52, 'NIKE,'), (3.96, 'PARTOUT...'), (4.6, 'EN'), (4.72, 'DÉSTOCKAGE.'),
         (5.6, 'ET'), (5.8, 'TOI,'), (6.12, 'ESPÈCE'), (6.4, 'DE'), (6.52, 'GROS'), (6.8, 'FLOCO,'),
         (7.28, 'TU'), (7.4, 'PAIES'), (7.72, 'ENCORE'), (8.04, 'LE'), (8.16, 'PRIX'), (8.32, 'BOUTIQUE ?!'),
         (9.84, 'LES'), (10.0, 'INVENDUS,'), (10.64, 'ILS'), (10.8, 'FINISSENT'), (11.08, 'PAS'), (11.2, 'À'),
         (11.307, 'LA'), (11.413, 'POUBELLE.'), (11.96, 'ILS'), (12.16, 'FINISSENT'), (12.44, 'CHEZ'), (12.56, 'MON'),
         (12.68, 'FOURNISSEUR.'), (13.56, 'TROIS'), (13.84, 'FOIS'), (14.04, 'MOINS'), (14.24, 'CHER.'),
         (14.94, 'ET'), (15.0, 'ÇA'), (15.12, 'VA'), (15.32, 'PAS'), (15.44, 'DURER.'),
         (16.24, 'LE'), (16.44, 'DISCORD'), (16.76, 'EST'), (16.88, 'EN'), (17.04, 'BIO.')]
BREAKS = [0.336, 1.726, 3.28, 5.6, 7.28, 9.84, 11.96, 13.56, 14.94, 16.24]
AC = {'ÇA !': ACC, 'CENTAINES': ACC, 'NIKE,': ACC, 'DÉSTOCKAGE.': ACC, 'FLOCO,': RED, 'BOUTIQUE ?!': RED,
      'POUBELLE.': RED, 'FOURNISSEUR.': ACC, 'CHER.': ACC, 'DURER.': ACC, 'DISCORD': ACC, 'BIO.': ACC}


def render(t):
    img = stage2(t, RED if 5.6 <= t < 11.9 else ACC, 0.7)
    # S1 + S2: shutter flies up, footage plays (0 - 5.6)
    if t < 5.75:
        op = 0.16 + 0.84 * eio(k(t, 0.3, 0.55))
        out = eio(k(t, 5.5, 0.25))
        shake = math.sin(t * 70) * 10 * (1 - k(t, 0.85, 0.4)) if 0.75 < t < 1.3 else 0
        window(img, t, 0.2 + t * 0.95, op, 1 - out, zoom=1.12 - 0.1 * k(t, 0.3, 5), cx=540 + shake,
               sc=1 - 0.25 * out)
        if t >= 1.84:
            p = eback(k(t, 1.84, 0.35), 1.5)
            paste(img, BIN_PILL, 540, 1650, p, min(1, p) * (1 - out))
        if t >= 3.52:
            p = eback(k(t, 3.52, 0.35), 1.5)
            paste(img, PILL_NIKE, 540, 1560, p, min(1, p) * (1 - out))
    # S3 price tag + GROS FLOCO (5.6 - 9.8)
    if 5.55 <= t < 9.95:
        out = eio(k(t, 9.7, 0.25))
        swinging_tag(img, t, 5.6, 540, 1180, 1 - out)
        if t >= 6.8:
            p = eback(k(t, 6.8, 0.25), 2.4)
            paste(img, STAMP, 540, 1250, 1.6 - 0.6 * p, min(1, p * 2) * (1 - out), rot=-12)
    # S4 bin crossed out (9.84 - 11.96)
    if 9.8 <= t < 12.1:
        out = eio(k(t, 11.9, 0.2))
        bin_icon(img, t, 9.84, 540, 1180, 1 - out)
    # S5 supplier + tag cut in three (11.96 - 14.9)
    if 11.9 <= t < 15.0:
        e = eback(k(t, 11.96, 0.45), 1.0)
        out = eio(k(t, 14.8, 0.2))
        if t < 13.5:
            window(img, t, 3.0 + (t - 11.96) * 0.9, 1.0, min(1, e * 1.4) * (1 - out), zoom=1.05, sc=0.62 + 0.08 * e,
                   cy=1180)
            if t >= 12.56:
                p = eback(k(t, 12.56, 0.35), 1.5)
                paste(img, PILL_FOUR, 540, 1690, p, min(1, p))
        else:
            sp = eo(k(t, 13.56, 0.5))
            for i, pc in enumerate(PIECES):
                dx = (i - 1) * 190 * sp
                dy = (abs(i - 1) * 60 + 40) * sp
                rot = (i - 1) * -16 * sp
                paste(img, pc, 540 + dx * 1.35, 1180 + dy, 1.35, (1 - out) * (1 - 0.5 * sp), rot=rot)
            if t >= 13.56:
                lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
                q = eo(k(t, 13.56, 0.15)); a = int(255 * (1 - k(t, 13.7, 0.3)))
                for x in (540 - 70, 540 + 70):
                    d.line([(x, 840), (x, 840 + 700 * q)], fill=WHITE + (a,), width=6)
                img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6))); img.alpha_composite(lay)
            if t >= 14.04:
                p = eback(k(t, 14.04, 0.4), 1.8)
                paste(img, glow_num('÷3', 330, ACC), 540, 1180, p, min(1, p * 2) * (1 - out))
    # S6 shutter comes down (14.9 - end)
    if t >= 14.85:
        e = eo(k(t, 14.85, 0.35))
        close = eio(k(t, 14.94, 1.6))
        window(img, t, 5.0 + (t - 14.9) * 0.9, 1 - close, min(1, e * 1.4), zoom=1.0)
        if t >= 16.3:
            p = eback(k(t, 16.44, 0.4), 1.6)
            paste(img, PILL_BIO, 540, 1130, p, min(1, p), rot=-4)
            pointer(img, t, 16.5, ACC)
    headline(img, t, WORDS, BREAKS, AC)
    return finish(img, t)


def sfx():
    out, add = mixer(DUR)
    # shutter rattle up
    rng = np.random.default_rng(7)
    r = np.zeros(int(0.6 * 48000 / 48000 * 44100)) if False else None
    def rattle(d):
        n = int(d * 44100); s = np.zeros(n)
        for _ in range(int(d * 60)):
            i = int(rng.uniform(0, d - 0.01) * 44100)
            s[i:i + 300] += rng.standard_normal(300) * np.exp(-np.arange(300) / 50)
        return s * np.sin(np.pi * np.linspace(0, 1, n)) * 0.6
    add(0.3, rattle(0.6), 0.25); add(0.82, impact(), 0.55)
    add(5.5, whoosh(0.45, 2), 0.22)
    add(6.8, impact(), 0.4)
    add(9.75, whoosh(0.4, 3), 0.18)
    add(11.4, tick(1800), 0.2); add(11.55, tick(1600), 0.2)
    add(11.9, whoosh(0.45, 4), 0.2)
    x = tt(0.18); snip = np.random.default_rng(9).standard_normal(len(x)) * np.exp(-x * 40)
    add(13.56, snip, 0.25); add(13.66, snip, 0.25)
    add(14.04, impact(), 0.3)
    add(14.94, rattle(1.6), 0.18); add(16.5, impact(), 0.3)
    return out


if __name__ == '__main__':
    run('stock', render, sfx, VO, DUR)

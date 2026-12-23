"""Video 54 (~17 s): AirPods / iPhone stock - dark 'mosaic + ticket de caisse' concept. One AirPods clip zooms out
into a wall of hundreds of tiles on the shout 'DES CENTAINES D'AIRPODS ?!', 'c'est pas un Apple Store' (struck label),
the supplier's iPhone cartons in a framed window, a till receipt prints 'TOTAL : PLEIN POT' for the gros fils de [BIP],
the receipt falls away for the supplier, a stock bar drains on 'les stocks partent vite', Discord en bio."""
import math, os, functools
from PIL import Image, ImageDraw, ImageFilter
from dark import stage2, glow_num, pointer, headline, RED, WHITE
from division import W, H, INK, clamp, eo, eio, eback, k, paste, pill, font, rounded
from b3common import Clip, grade, mixer, whoosh, impact, tick, bleep, pop, finish, run, SCR

ICE = (150, 205, 255)
DUR = 17.1
VO = os.path.join(SCR, 'dl_vo17', 'apple.mp3')
AIR = Clip('v1.mp4')
IPH = Clip('v3.mp4')
TW, TH = 135, 240


@functools.lru_cache(maxsize=400)
def thumb(i):
    return grade(AIR.frame(i), 0.85).resize((TW, TH), Image.BILINEAR)


def mosaic(img, t, z, a=1.0, dim=1.0):
    """Tile wall of the AirPods clip, zoom z (1 = whole wall on screen); the centre tile plays in full res."""
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    tw, th = TW * z, TH * z
    base = int(t * 30)
    for r in range(-9, 10):
        for c in range(-9, 10):
            x0 = 540 + (c - 0.5) * tw; y0 = 960 + (r - 0.5) * th
            if x0 > W or y0 > H or x0 + tw < 0 or y0 + th < 0: continue
            idx = (base + (c * 37 + r * 91) % 250) % AIR.n
            if c == 0 and r == 0 and z > 2.5:
                im = grade(AIR.frame(base % AIR.n), 0.9).resize((int(tw), int(th)), Image.BILINEAR)
            else:
                im = thumb(idx)
                if abs(tw - TW) > 1: im = im.resize((max(1, int(tw)), max(1, int(th))), Image.BILINEAR)
            g = max(2, int(3 * z))
            lay.paste(im.crop((g, g, im.width - g, im.height - g)), (int(x0) + g, int(y0) + g))
    if dim < 1 or a < 1:
        lay.putalpha(lay.getchannel('A').point(lambda v: int(v * a)))
        if dim < 1:
            dk = Image.new('RGBA', (W, H), (0, 0, 0, int(255 * (1 - dim))))
            lay.alpha_composite(dk)
            lay.putalpha(lay.getchannel('A').point(lambda v: int(v * a)))
    img.alpha_composite(lay)


def window(img, clip, s, cx, cy, w, h, a=1.0, sc=1.0, zoom=1.0):
    fr = grade(clip.at(s), 0.92, 1.05)
    ar = w / h
    cw, ch = 720 / zoom, 720 / ar / zoom
    fr = fr.crop((int((720 - cw) / 2), int((1280 - ch) / 2), int((720 + cw) / 2), int((1280 + ch) / 2))).resize((w, h), Image.BICUBIC)
    win = rounded(fr.convert('RGBA'), 38)
    pad = 60
    out = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
    d.rounded_rectangle([pad - 4, pad - 4, pad + w + 4, pad + h + 4], 42, outline=ICE + (255,), width=4)
    out = Image.alpha_composite(out.filter(ImageFilter.GaussianBlur(20)), out)
    out.alpha_composite(win, (pad, pad))
    paste(img, out, cx, cy, sc, a)


def struck_label(img, t, t0, cx, cy):
    p = eback(k(t, t0, 0.35), 1.5)
    lab = pill('APPLE STORE', 96, (30, 30, 36), WHITE)
    paste(img, lab, cx, cy, p, min(1, p))
    if t >= t0 + 0.35:
        q = eo(k(t, t0 + 0.35, 0.25))
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        x0 = cx - lab.width / 2 - 30
        d.line([(x0, cy + 30), (x0 + (lab.width + 60) * q, cy + 30 - 60 * q)], fill=RED + (255,), width=22)
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10))); img.alpha_composite(lay)


# ---------- receipt
RW = 640
LINES = [('TICKET DE CAISSE', 'c', INK, 46), ('', 'sep', INK, 0), ('AIRPODS', 'PRIX FORT', INK, 40),
         ('IPHONE', 'PRIX FORT', INK, 40), ('', 'sep', INK, 0), ('TOTAL', 'PLEIN POT', RED, 52)]
LINE_T = [8.56, 8.8, 9.04, 9.6, 10.3, 10.52]


def receipt(t):
    lh = 96
    h = 60 + lh * len(LINES) + 40
    im = Image.new('RGBA', (RW, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    # zig-zag bottom edge
    pts = [(0, 0), (RW, 0), (RW, h - 20)]
    for x in range(RW, -1, -32):
        pts.append((x, h - (20 if (x // 32) % 2 == 0 else 0)))
    pts.append((0, h - 20))
    d.polygon(pts, fill=(246, 244, 238, 255))
    y = 50
    for (a, b, col, sz), lt in zip(LINES, LINE_T):
        if t >= lt:
            if b == 'c':
                d.text((RW / 2, y + 30), a, font=font(sz), fill=col, anchor='mm')
            elif b == 'sep':
                for x in range(40, RW - 40, 24):
                    d.line([(x, y + 40), (x + 12, y + 40)], fill=(120, 120, 120, 255), width=4)
            else:
                f = font(sz, 'InterDisplay-Bold')
                d.text((40, y + 30), a, font=f, fill=col, anchor='lm')
                d.text((RW - 40, y + 30), b, font=f, fill=col, anchor='rm')
                wa, wb = f.getlength(a), f.getlength(b)
                for x in range(int(40 + wa + 16), int(RW - 40 - wb - 16), 18):
                    d.ellipse([x, y + 40, x + 5, y + 45], fill=(150, 150, 150, 255))
        y += lh
    return im


def stock_bar(img, t, t0, cy):
    p = eo(k(t, t0, 0.3))
    lvl = 1 - 0.88 * eio(k(t, t0 + 0.2, 1.2))
    x0, x1 = 110, 970
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    a = int(255 * p)
    d.text((x0, cy - 120), 'STOCK', font=font(84), fill=WHITE + (a,), anchor='lm')
    d.text((x1, cy - 120), f'{int(round(lvl * 100))} %', font=font(84), fill=(RED if lvl < 0.4 else ICE) + (a,), anchor='rm')
    d.rounded_rectangle([x0, cy - 46, x1, cy + 46], 46, fill=(30, 30, 36, a))
    col = RED if lvl < 0.4 else ICE
    blink = 1 if lvl > 0.2 else (0.5 + 0.5 * (int(t * 6) % 2))
    d.rounded_rectangle([x0 + 6, cy - 38, x0 + 6 + (x1 - x0 - 12) * lvl, cy + 38], 38, fill=col + (int(a * blink),))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(14))); img.alpha_composite(lay)


PILL_CART = pill('CARTONS ENTIERS', 42, ICE, INK)
PILL_BOX = pill('ENCORE DANS LEURS BOÎTES', 40, WHITE, INK, check=True)
PILL_DEST = pill('EN DÉSTOCKAGE', 42, ICE, INK, check=True)
PILL_FOUR = pill('MON FOURNISSEUR', 46, ICE, INK)
PILL_BIO = pill('DISCORD EN BIO', 58, ICE, INK)

WORDS = [(0.08, 'DES'), (0.4, 'CENTAINES'), (0.84, "D'AIRPODS ?!"), (1.92, 'ET'), (2.08, 'NON,'), (2.48, "C'EST"),
         (2.68, 'PAS'), (2.8, 'UN'), (2.88, 'APPLE'), (3.2, 'STORE.'), (3.84, 'DES'), (4.0, 'CARTONS'),
         (4.56, 'ENTIERS'), (4.96, "D'IPHONE,"), (5.68, 'ENCORE'), (6.027, 'DANS'), (6.16, 'LEURS'), (6.32, 'BOÎTES,'),
         (6.8, 'EN'), (6.96, 'DÉSTOCKAGE.'), (8.56, 'PENDANT'), (8.84, 'QUE'), (8.92, 'LES'), (9.04, 'GROS'),
         (9.32, 'FILS'), (9.56, 'DE'), (9.92, '#BIP'), (10.309, 'PAIENT'), (10.52, 'PLEIN'), (10.8, 'POT'),
         (10.92, 'EN'), (11.08, 'BOUTIQUE...'), (11.84, 'TOI,'), (12.32, 'TU'), (12.48, 'PASSES'), (12.72, 'PAR'),
         (12.84, 'MON'), (12.96, 'FOURNISSEUR.'), (13.92, 'LES'), (14.08, 'STOCKS'), (14.4, 'PARTENT'),
         (14.68, 'VITE.'), (15.504, 'LE'), (15.6, 'DISCORD'), (16.0, 'EST'), (16.12, 'EN'), (16.28, 'BIO.')]
BREAKS = [0.08, 1.92, 3.84, 5.68, 8.56, 10.309, 11.84, 13.92, 15.504]
AC = {"D'AIRPODS ?!": ICE, 'CENTAINES': ICE, 'STORE.': RED, 'APPLE': RED, 'CARTONS': ICE, "D'IPHONE,": ICE,
      'DÉSTOCKAGE.': ICE, '#BIP': RED, 'PLEIN': RED, 'POT': RED, 'FOURNISSEUR.': ICE, 'VITE.': RED,
      'DISCORD': ICE, 'BIO.': ICE}


def render(t):
    img = stage2(t, RED if 8.4 <= t < 11.8 else ICE, 0.6)
    # S1 hook: zoom out of one tile into the wall (0 - 3.8)
    if t < 3.95:
        z = 8.0 * (1 / 8.0) ** eio(k(t, 0.15, 1.5))
        out = eio(k(t, 3.7, 0.25))
        dim = 1 - 0.45 * eo(k(t, 1.9, 0.4))
        mosaic(img, t, z, 1 - out, dim)
        if t >= 2.88:
            struck_label(img, t, 2.88, 540, 1150)
    # S2 iPhone cartons (3.84 - 8.4)
    if 3.75 <= t < 8.6:
        e = eback(k(t, 3.84, 0.5), 1.0)
        out = eio(k(t, 8.35, 0.25))
        window(img, IPH, 0.3 + (t - 3.84) * 1.0, 540, 1170 + (1 - e) * 400, 860, 1150, min(1, e * 1.5) * (1 - out),
               1 - 0.2 * out, zoom=1.08)
        for t0, pl, y in ((4.0, PILL_CART, 1560), (6.0, PILL_BOX, 1660), (6.96, PILL_DEST, 1760)):
            if t >= t0:
                p = eback(k(t, t0, 0.35), 1.5)
                paste(img, pl, 540, y, p, min(1, p) * (1 - out))
    # S3 receipt (8.4 - 11.9)
    if 8.35 <= t < 12.3:
        rc = receipt(t)
        e = eo(k(t, 8.45, 0.4))
        fall = eio(k(t, 11.84, 0.45))
        cy = 1150 - (1 - e) * 1100 + fall * 1300
        paste(img, rc, 540, cy, 1.3, 1.0, rot=fall * -25)
        if t >= 10.52 and fall < 0.5:
            p = eback(k(t, 10.6, 0.25), 2.2)
            paste(img, pill('GROS FLOCO', 60, RED, WHITE), 700, cy + rc.height * 0.65 + 70, p, min(1, p * 2), rot=-10)
    # S4 supplier (11.84 - 13.9)
    if 11.84 <= t < 14.1:
        e = eback(k(t, 11.9, 0.5), 1.0)
        out = eio(k(t, 13.85, 0.25))
        window(img, IPH, 8.0 + (t - 11.84), 540, 1150 + (1 - e) * 500, 860, 1150, min(1, e * 1.5) * (1 - out),
               1 - 0.2 * out, zoom=1.05)
        if t >= 12.84:
            p = eback(k(t, 12.84, 0.35), 1.5)
            paste(img, PILL_FOUR, 540, 1700, p, min(1, p) * (1 - out))
    # S5 stock draining (13.9 - 15.5)
    if 13.85 <= t < 15.6:
        out = eio(k(t, 15.4, 0.2))
        mosaic(img, t, 1.0, 0.8 * (1 - out) * eo(k(t, 13.9, 0.3)), 0.25)
        if out < 1:
            tmp = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            stock_bar(tmp, t, 13.92, 1150)
            tmp.putalpha(tmp.getchannel('A').point(lambda v: int(v * (1 - out))))
            img.alpha_composite(tmp)
    # S6 CTA
    if t >= 15.4:
        e = eback(k(t, 15.45, 0.5), 1.0)
        window(img, AIR, 2.0 + (t - 15.4), 420, 1250 + (1 - e) * 400, 560, 760, min(1, e * 1.4), 1.0)
        pointer(img, t, 15.6, ICE)
        pb = eback(k(t, 15.9, 0.4), 1.4)
        paste(img, PILL_BIO, 540, 1760, pb, min(1, pb))
    headline(img, t, WORDS, BREAKS, AC)
    return finish(img, t)


def sfx():
    out, add = mixer(DUR)
    add(0.1, whoosh(1.4, 2), 0.25); add(0.84, impact(), 0.5)
    add(3.3, tick(1500), 0.2)
    add(3.75, whoosh(0.45, 3), 0.2)
    for t0 in (4.0, 6.0, 6.96): add(t0, pop(), 0.15)
    for lt in LINE_T: add(lt, tick(3000), 0.12)
    add(9.92, bleep(0.36), 0.26)
    add(10.6, impact(), 0.3)
    add(11.84, whoosh(0.45, 4), 0.22)
    for i in range(6): add(14.1 + i * 0.2, tick(1200 - i * 80), 0.14)
    add(15.4, whoosh(0.45, 5), 0.2)
    return out


if __name__ == '__main__':
    run('apple', render, sfx, VO, DUR)

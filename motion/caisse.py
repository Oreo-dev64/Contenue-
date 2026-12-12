"""Video 55 (~21.7 s): Nike Running arrivage - dark 'passage en caisse' concept. The five pieces of the arrivage ride
a checkout belt through a laser scanner; each scan adds its Vinted price to a glowing LED total (120 -> 780 €), the
total turns red 'pour les gros flocos', then gets divided: 'chez mon fournisseur ? trois fois moins'. Supplier price
is never shown, only ÷3."""
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from dark import stage2, rimlit, glow_num, pointer, headline, stamp, RED, WHITE, PILL_DEST
from division import W, H, INK, clamp, eo, eio, eback, k, paste, pill, font
from b3common import mixer, whoosh, impact, tick, pop, finish, run, SCR, tt
import numpy as np

LED = (90, 255, 150)
DUR = 21.7
VO = os.path.join(SCR, 'dl_vo18', 'caisse.mp3')
MONO = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', 150)
MONO_S = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', 40)
BELT_Y = 1520
SCAN_X = 540


def cut(p):
    return Image.open(os.path.join(SCR, p)).convert('RGBA')


# (file, height, name, price, name time, price time)
ITEMS = [('poumon/front.png', 470, 'VESTE POUMON', 120, 4.4, 5.15),
         ('div/flat_cut.png', 520, 'ENSEMBLE DIVISION', 160, 6.24, 7.01),
         ('tokyo/pant_cut.png', 560, 'TOKYO', 120, 8.08, 8.83),
         ('aero/cut.png', 560, 'AEROSWIFT', 130, 9.47, 10.45),
         ('berlin/cut.png', 580, 'BERLIN', 250, 11.36, 12.08)]
PROD = [rimlit(cut(f), h, LED) for f, h, *_ in ITEMS]
TOTALS = np.cumsum([it[3] for it in ITEMS])
STAMP = stamp('GROS FLOCOS', 96, RED)
PILL_AUTH = pill('AUTHENTIQUE', 42, LED, INK, check=True)
PILL_BIO = pill('DISCORD EN BIO', 58, LED, INK)
PILL_VIN = pill('PRIX VINTED', 36, RED, WHITE)


def total_at(t):
    v = 0.0
    for (_, _, _, price, _, ts), tot in zip(ITEMS, TOTALS):
        if t >= ts:
            v = tot - price + price * eo(k(t, ts, 0.45))
    return v


def display(img, t, a, mode='sum'):
    """LED till display: running Vinted total, then '780 € ÷ 3'."""
    x0, y0, x1, y1 = 70, 470, 1010, 790
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    al = int(255 * a)
    d.rounded_rectangle([x0, y0, x1, y1], 34, fill=(8, 10, 9, int(240 * a)), outline=(60, 70, 64, al), width=4)
    col = LED
    red = 14.3 <= t < 16.44
    if red: col = RED
    lab = 'TOTAL VINTED' if t < 16.44 else 'CHEZ MON FOURNISSEUR'
    d.text((x0 + 40, y0 + 30), lab, font=MONO_S, fill=col + (al,))
    if t < 16.44:
        txt = f'{int(round(total_at(t))):>4d} €'
        d.text((x1 - 40, y1 - 40), txt, font=MONO, fill=col + (al,), anchor='rs')
    else:
        d.text((x1 - 40, y1 - 40), '780 € ÷3', font=MONO, fill=LED + (al,), anchor='rs')
        p = eo(k(t, 17.55, 0.3))
        if p > 0:
            d.line([(x0 + 80, y1 - 100), (x0 + 80 + 520 * p, y1 - 100)], fill=WHITE + (int(al * 0.0),), width=0)
    g = lay.filter(ImageFilter.GaussianBlur(16))
    img.alpha_composite(g); img.alpha_composite(lay)


def belt(img, t, a=1.0, speed=1.0):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    al = int(255 * a)
    d.rectangle([0, BELT_Y, W, BELT_Y + 70], fill=(22, 22, 26, al))
    off = (t * 260 * speed) % 60
    for x in range(-60, W + 60, 60):
        xx = x - off
        d.line([(xx, BELT_Y + 6), (xx + 20, BELT_Y + 64)], fill=(44, 44, 50, al), width=6)
    d.line([(0, BELT_Y), (W, BELT_Y)], fill=(90, 90, 100, al), width=3)
    # scanner glass + laser
    d.rounded_rectangle([SCAN_X - 120, BELT_Y + 70, SCAN_X + 120, BELT_Y + 120], 12, fill=(30, 34, 32, al))
    img.alpha_composite(lay)
    flick = 0.7 + 0.3 * math.sin(t * 40)
    las = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(las)
    d.line([(SCAN_X, BELT_Y - 640), (SCAN_X, BELT_Y + 60)], fill=RED + (int(150 * a * flick),), width=4)
    img.alpha_composite(las.filter(ImageFilter.GaussianBlur(8))); img.alpha_composite(las)


def item_x(t, tn, ts):
    """Enter from right before name time, stop under scanner at price time, leave left after."""
    if t < tn - 0.5: return None
    if t < ts:
        return SCAN_X + 720 * (1 - eo(clamp((t - (tn - 0.5)) / (ts - tn + 0.5))))
    if t < ts + 0.55: return SCAN_X
    q = eio(k(t, ts + 0.55, 0.55))
    return SCAN_X - 760 * q if q < 1 else None


def price_tag(img, t, ts, x, y, price):
    p = eback(k(t, ts, 0.3), 2.0)
    if p <= 0: return
    im = glow_num(f'{price} €', 110, LED)
    paste(img, im, x, y - 40 * p, p, min(1, p * 2))


WORDS = [(0.08, 'ARRIVAGE'), (0.72, 'NIKE'), (1.04, 'RUNNING !'), (2.0, 'ON'), (2.133, 'PASSE'), (2.32, 'TOUT'),
         (2.48, 'EN'), (2.6, 'CAISSE,'), (3.08, 'AUX'), (3.2, 'PRIX'), (3.44, 'VINTED.'),
         (4.24, 'LA'), (4.4, 'POUMON'), (5.787, "L'ENSEMBLE"), (6.24, 'DIVISION'), (7.96, 'LE'), (8.08, 'TOKYO'),
         (9.467, "L'AEROSWIFT"), (11.24, 'LE'), (11.36, 'BERLIN'),
         (13.88, 'TOTAL :'), (14.373, '780'), (15.12, 'BALLES'), (15.4, 'POUR'), (15.52, 'LES'), (15.64, 'GROS'),
         (15.84, 'FLOCOS.'), (16.44, 'CHEZ'), (16.56, 'MON'), (16.68, 'FOURNISSEUR ?'), (17.547, 'TROIS'),
         (17.76, 'FOIS'), (18.0, 'MOINS.'), (18.52, 'AUTHENTIQUE,'), (19.16, 'EN'), (19.28, 'DÉSTOCKAGE.'),
         (20.12, 'LE'), (20.28, 'DISCORD'), (20.6, 'EST'), (20.72, 'EN'), (20.8, 'BIO.')]
BREAKS = [0.08, 2.0, 4.24, 5.787, 7.96, 9.467, 11.24, 13.88, 16.44, 17.547, 18.52, 20.12]
AC = {'RUNNING !': LED, 'CAISSE,': LED, 'VINTED.': RED, 'POUMON': LED, 'DIVISION': LED, 'TOKYO': LED,
      "L'AEROSWIFT": LED, 'BERLIN': LED, '780': RED, 'BALLES': RED, 'FLOCOS.': RED, 'FOURNISSEUR ?': LED,
      'MOINS.': LED, 'AUTHENTIQUE,': LED, 'DÉSTOCKAGE.': LED, 'DISCORD': LED, 'BIO.': LED}


def render(t):
    red = 14.3 <= t < 16.44
    img = stage2(t, RED if red else LED, 0.65)
    # S1 hook: the five pieces slam in as a line-up (visible from frame 0)
    if t < 2.2:
        out = eio(k(t, 1.95, 0.25))
        for i, pr in enumerate(PROD):
            p = eback(k(t, -0.1 + i * 0.06, 0.35), 1.6)
            x = 140 + i * 200
            paste_prod(img, pr, x, 1450 + (1 - p) * 500, 0.68, min(1, p * 1.5) * (1 - out))
    # S2 belt + display (2.0 - 13.9)
    if t >= 1.95:
        a = eo(k(t, 2.0, 0.4))
        display(img, t, a)
        if t < 16.6:
            belt(img, t, a * (1 - eio(k(t, 16.3, 0.3))))
        if 3.2 <= t < 13.9:
            p = eback(k(t, 3.3, 0.35), 1.5)
            paste(img, PILL_VIN, 540, 850, p, min(1, p) * (1 - eio(k(t, 13.7, 0.2))))
        for pr, (f, h, name, price, tn, ts) in zip(PROD, ITEMS):
            x = item_x(t, tn, ts)
            if x is None: continue
            paste_prod(img, pr, x, BELT_Y, 1.0, 1.0)
            if ts <= t < ts + 0.9:
                price_tag(img, t, ts, x + 250, 1040, price)
    # S3 total for the gros flocos (13.9 - 16.44)
    if 15.84 <= t < 16.6:
        p = eback(k(t, 15.84, 0.25), 2.4)
        paste(img, STAMP, 540, 1250, 1.6 - 0.6 * p, min(1, p * 2) * (1 - eio(k(t, 16.4, 0.2))), rot=-10)
    if 14.37 <= t < 16.5:
        p = eback(k(t, 14.37, 0.35), 2.0)
        paste(img, glow_num('780 €', 230, RED), 540, 1120 if t < 15.84 else 1050, p, min(1, p * 2) * (1 - eio(k(t, 16.3, 0.2))))
    # S4 ÷3 (16.44 - 20.1)
    if 16.44 <= t < 20.2:
        out = eio(k(t, 20.0, 0.2))
        if t >= 17.547:
            p = eback(k(t, 17.547, 0.4), 1.8)
            paste(img, glow_num('÷3', 360, LED), 540, 1180, p, min(1, p * 2) * (1 - out))
        y = 1600
        tw = PILL_AUTH.width + PILL_DEST.width + 24
        if t >= 18.52:
            pa = eback(k(t, 18.52, 0.4), 1.4)
            xa = 540 if t < 19.28 else 540 + (-tw / 2 + PILL_AUTH.width / 2) * eo(k(t, 19.28, 0.3))
            paste(img, PILL_AUTH, xa, y, pa, min(1, pa) * (1 - out))
        if t >= 19.28:
            pd = eback(k(t, 19.28, 0.4), 1.4)
            paste(img, PILL_DEST, 540 + tw / 2 - PILL_DEST.width / 2, y, pd, min(1, pd) * (1 - out))
    # S5 CTA
    if t >= 20.0:
        e = eback(k(t, 20.05, 0.5), 1.0)
        for i, pr in enumerate(PROD):
            paste_prod(img, pr, 120 + i * 150, 1560 + (1 - e) * 400, 0.45, min(1, e * 1.4))
        pointer(img, t, 20.2, LED)
        pb = eback(k(t, 20.4, 0.4), 1.4)
        paste(img, PILL_BIO, 540, 1720, pb, min(1, pb))
    headline(img, t, WORDS, BREAKS, AC)
    return finish(img, t)


def paste_prod(img, prod, cx, foot_y, sc, a):
    im, pad, h = prod
    cy = foot_y - (pad + h) * sc + im.height * sc / 2
    paste(img, im, cx, cy, sc, a)


def sfx():
    out, add = mixer(DUR)
    for i in range(5): add(i * 0.12, pop(), 0.18)
    add(0.08, impact(), 0.45)
    add(2.0, whoosh(0.5, 2), 0.18)
    x = tt(0.12); beep = np.sin(2 * np.pi * 2200 * x) * np.minimum(1, (0.12 - x) / 0.01)
    for *_, ts in ITEMS: add(ts, beep, 0.2)
    add(14.37, impact(), 0.4)
    add(15.84, impact(), 0.3)
    add(17.547, impact(), 0.35)
    add(20.0, whoosh(0.45, 4), 0.2)
    return out


if __name__ == '__main__':
    run('caisse', render, sfx, VO, DUR)

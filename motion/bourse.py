"""Video 56 (~21 s): 'la bourse des flocos' - dark trading-app concept. Nike Running pieces are plotted by their
Vinted price, cheapest to dearest, so the red line 'monte, monte' up to the Berlin at 250 €; the gros fils de [BIP]
flash; then 'chez mon fournisseur la courbe s'écrase': the whole line collapses to a third and turns green, ÷3,
'achète bas' on a buy button that becomes 'Discord en bio'. No supplier price is printed, only ÷3."""
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from dark import stage2, rimlit, glow_num, pointer, headline, RED, WHITE
from division import W, H, INK, clamp, eo, eio, eback, k, paste, pill, font
from b3common import mixer, whoosh, impact, tick, bleep, pop, finish, run, SCR, tt
import numpy as np

GRN = (60, 235, 140)
DUR = 21.0
VO = os.path.join(SCR, 'dl_vo18', 'bourse.mp3')
MONO = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', 34)
PTS = [('POUMON', 120, 'poumon/front.png'), ('TOKYO', 120, 'tokyo/pant_cut.png'), ('AEROSWIFT', 130, 'aero/cut.png'),
       ('UA', 149, 'ua/ua_cut.png'), ('DIVISION', 160, 'div/flat_cut.png'), ('ZABUZA', 180, 'zab/cut.png'),
       ('BERLIN', 250, 'berlin/cut.png')]
X0, X1, YB, YT = 150, 950, 1420, 760
PT_T = [3.0, 3.9, 4.6, 5.6, 7.6, 8.6, 9.32]  # when each point is drawn
PROD_S = [rimlit(Image.open(os.path.join(SCR, f)).convert('RGBA'), 170, RED) for _, _, f in PTS]
PROD_L = {n: rimlit(Image.open(os.path.join(SCR, f)).convert('RGBA'), 520, RED) for n, _, f in PTS if n in ('DIVISION', 'BERLIN')}
BUY = pill('ACHETER', 64, GRN, INK)
PILL_BIO = pill('DISCORD EN BIO', 58, GRN, INK)


def py(price):
    return YB - (price - 30) / (260 - 30) * (YB - YT)


def px(i):
    return X0 + i * (X1 - X0) / (len(PTS) - 1)


def chart(img, t, a):
    crash = eio(k(t, 15.28, 1.0))
    col = tuple(int(RED[j] + (GRN[j] - RED[j]) * crash) for j in range(3))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    al = int(255 * a)
    d.rounded_rectangle([60, 600, 1020, 1560], 36, fill=(10, 11, 14, int(235 * a)), outline=(50, 52, 60, al), width=3)
    d.text((100, 630), 'FLOCO INDEX', font=font(44), fill=WHITE + (al,))
    d.text((100, 684), 'Nike Running · prix Vinted' if crash < 0.5 else 'Chez mon fournisseur', font=MONO,
           fill=(150, 150, 160, al))
    for gy in range(int(YT), int(YB) + 1, 110):
        d.line([(X0 - 30, gy), (X1 + 30, gy)], fill=(255, 255, 255, int(14 * a)), width=2)
    # line
    n_vis = sum(1 for tt_ in PT_T if t >= tt_)
    pts = []
    for i in range(n_vis):
        price = PTS[i][1] * (1 - crash * 2 / 3)
        pts.append((px(i), py(price)))
    if n_vis < len(PTS) and n_vis > 0:  # segment being drawn
        i = n_vis
        q = eo(k(t, PT_T[i] - 0.35, 0.35))
        x0, y0 = pts[-1]
        x1, y1 = px(i), py(PTS[i][1] * (1 - crash * 2 / 3))
        if q > 0: pts.append((x0 + (x1 - x0) * q, y0 + (y1 - y0) * q))
    if len(pts) >= 2:
        # area fill
        poly = pts + [(pts[-1][0], YB), (pts[0][0], YB)]
        fill = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fd = ImageDraw.Draw(fill)
        fd.polygon(poly, fill=col + (int(60 * a),))
        lay.alpha_composite(fill.filter(ImageFilter.GaussianBlur(6)))
        d.line(pts, fill=col + (al,), width=10, joint='curve')
    for i, (x, y) in enumerate(pts[:n_vis]):
        d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=col + (al,))
        d.text((x, YB + 40), PTS[i][0], font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', 22),
               fill=(160, 160, 170, al), anchor='mm')
    g = lay.filter(ImageFilter.GaussianBlur(14))
    img.alpha_composite(g); img.alpha_composite(lay)
    # price labels (Vinted prices only; fade on crash)
    for i, (x, y) in enumerate(pts[:n_vis]):
        la = a * (1 - crash) * eo(k(t, PT_T[i], 0.25))
        if la > 0.01:
            im = glow_num(f'{PTS[i][1]}€', 48, RED)
            paste(img, im, x, y - 60, 1.0, la)
    return pts, n_vis


def render(t):
    red = t < 15.3 and not (2.9 <= t < 3.9)
    img = stage2(t, RED if t < 15.4 else GRN, 0.6)
    # S1 hook: line rockets up through all points in the shout (0 - 2.8), visible from frame 0
    if t < 2.9:
        out = eio(k(t, 2.7, 0.2))
        tmp = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        global PT_T
        saved = PT_T
        PT_T = [0.0 + i * 0.26 for i in range(len(PTS))]
        chart(tmp, t, 1.0)
        PT_T = saved
        if out > 0: tmp.putalpha(tmp.getchannel('A').point(lambda v: int(v * (1 - out))))
        sh = math.sin(t * 60) * 10 * (1 - k(t, 1.2, 0.8)) if t > 1.2 else 0
        img.alpha_composite(tmp, (int(sh), 0))
    # S2 chart builds (2.9 - 15.2)
    if t >= 2.9:
        a = eo(k(t, 2.93, 0.4))
        out = eio(k(t, 19.2, 0.3))
        pts, n_vis = chart(img, t, a * (1 - out))
        # product thumbs above newly drawn points
        for i in range(n_vis):
            ta = PT_T[i]
            if t < ta + 1.4 and t < 11.0:
                p = eback(k(t, ta, 0.35), 1.6) * (1 - eo(k(t, ta + 1.1, 0.3)))
                x, y = pts[i]
                paste_prod(img, PROD_S[i], x, y - 110, 1.0, min(1, p))
        # big products on named prices
        for name, t0, t1 in (('DIVISION', 7.6, 9.2), ('BERLIN', 9.32, 11.0)):
            if t0 <= t < t1 + 0.2:
                p = eback(k(t, t0, 0.4), 1.2) * (1 - eio(k(t, t1, 0.2)))
                paste_prod(img, PROD_L[name], 830, 1500, 0.8, min(1, p))
    # S3 fils de BIP flash (11.8 - 13.76)
    if 12.9 <= t < 13.8:
        f = 1 - k(t, 13.04, 0.7)
        img.alpha_composite(Image.new('RGBA', (W, H), RED + (int(60 * f),)))
    # S4 crash (13.76 - 18.2)
    if 16.88 <= t < 19.2:
        p = eback(k(t, 16.88, 0.4), 1.8)
        paste(img, glow_num('÷3', 300, GRN), 540, 1000, p, min(1, p * 2) * (1 - eio(k(t, 19.0, 0.2))))
    # S5 buy button (18.24 - end)
    if t >= 18.24:
        p = eback(k(t, 18.24, 0.4), 1.6)
        pulse = 1 + 0.04 * math.sin(t * 8)
        btn = BUY if t < 19.5 else PILL_BIO
        y = 1700 if t < 19.5 else 1300 - 0 * eo(k(t, 19.5, 0.4))
        paste(img, btn, 540, y, p * pulse * (1.25 if t >= 19.5 else 1.0), min(1, p))
        if t >= 19.5:
            pointer(img, t, 19.6, GRN)
            e = eback(k(t, 19.5, 0.5), 1.0)
            for i, pr in enumerate(PROD_S):
                paste_prod(img, pr, 150 + i * 130, 1700 + (1 - e) * 300, 1.3, min(1, e * 1.4))
    headline(img, t, WORDS, BREAKS, AC)
    return finish(img, t)


def paste_prod(img, prod, cx, foot_y, sc, a):
    im, pad, h = prod
    cy = foot_y - (pad + h) * sc + im.height * sc / 2
    paste(img, im, cx, cy, sc, a)


WORDS = [(0.208, 'LES'), (0.28, 'FLOCOS'), (0.72, 'ONT'), (0.88, 'FAIT'), (1.2, 'EXPLOSER'), (1.84, 'LES'),
         (1.96, 'PRIX !'), (2.928, 'REGARDE'), (3.16, 'LA'), (3.28, 'COURBE.'), (3.92, 'NIKE'), (4.32, 'RUNNING'),
         (4.56, 'SUR'), (4.72, 'VINTED :'), (5.467, 'ÇA'), (5.6, 'MONTE,'), (6.32, 'ÇA'), (6.48, 'MONTE...'),
         (7.6, 'DIVISION :'), (8.213, '160 €'), (9.32, 'BERLIN :'), (9.893, '250 €'),
         (11.84, 'ESPÈCES'), (12.32, 'DE'), (12.48, 'GROS'), (12.76, 'FILS'), (13.04, 'DE'), (13.25, '#BIP'),
         (13.76, 'ET'), (14.08, 'CHEZ'), (14.24, 'MON'), (14.373, 'FOURNISSEUR ?'), (15.173, 'LA'), (15.28, 'COURBE,'),
         (15.8, 'ELLE'), (16.0, "S'ÉCRASE."), (16.88, 'TROIS'), (17.12, 'FOIS'), (17.36, 'MOINS'), (17.64, 'CHER.'),
         (18.24, 'ACHÈTE'), (18.64, 'BAS.'), (19.424, 'LE'), (19.52, 'DISCORD'), (19.92, 'EST'), (20.04, 'EN'),
         (20.2, 'BIO.')]
BREAKS = [0.208, 2.928, 3.92, 5.467, 7.6, 9.32, 11.84, 13.76, 15.173, 16.88, 18.24, 19.424]
AC = {'FLOCOS': RED, 'EXPLOSER': RED, 'PRIX !': RED, 'COURBE.': RED, 'VINTED :': RED, 'MONTE,': RED,
      'MONTE...': RED, '160 €': RED, '250 €': RED, '#BIP': RED, 'FOURNISSEUR ?': GRN, "S'ÉCRASE.": GRN,
      'CHER.': GRN, 'BAS.': GRN, 'DISCORD': GRN, 'BIO.': GRN}


def sfx():
    out, add = mixer(DUR)
    x = tt(1.6); rise = np.sin(2 * np.pi * (200 * x + 260 * x * x)) * np.minimum(1, x * 4) * np.exp(-np.maximum(0, x - 1.4) * 20)
    add(0.1, rise, 0.12); add(1.84, impact(), 0.5)
    add(2.9, whoosh(0.4, 2), 0.18)
    for t0 in PT_T: add(t0, tick(2000), 0.15)
    add(7.6, impact(), 0.25); add(9.32, impact(), 0.3)
    add(13.25, bleep(0.4), 0.26)
    x = tt(1.0); fall = np.sin(2 * np.pi * (900 * x - 380 * x * x)) * np.exp(-x * 2) * 0.6
    add(15.28, fall, 0.15); add(16.2, impact(), 0.4)
    add(16.88, impact(), 0.3)
    add(18.24, pop(), 0.2)
    add(19.5, whoosh(0.45, 4), 0.2)
    return out


if __name__ == '__main__':
    run('bourse', render, sfx, VO, DUR)

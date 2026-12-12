"""Video 57 (~17 s): 'la balance' - dark concept. The Berlin (250 € on Vinted) slams on the left plate of a glowing
scale on the shout, then the Poumon jacket, the Division top and the Tokyo pants drop one by one on the supplier
side until the beam is level: 'trois pièces pour le prix d'une, gros floco' -> ÷3, authentique, déstockage,
Discord en bio."""
import math, os
from PIL import Image, ImageDraw, ImageFilter
from dark import stage2, rimlit, glow_num, pointer, headline, stamp, RED, WHITE, PILL_DEST
from division import W, H, INK, clamp, eo, eio, eback, k, paste, pill, font
from b3common import mixer, whoosh, impact, tick, pop, finish, run, SCR, tt
import numpy as np

VIO = (175, 130, 255)
DUR = 17.1
VO = os.path.join(SCR, 'dl_vo18', 'balance.mp3')
PX, PY, ARM, HANG = 540, 960, 285, 330


def cut(p):
    return Image.open(os.path.join(SCR, p)).convert('RGBA')


BERLIN = rimlit(cut('berlin/cut.png'), 430, RED)
RIGHT = [(rimlit(cut('poumon/front.png'), 250, VIO), 6.8, -80),
         (rimlit(cut('div/top.png'), 250, VIO), 7.76, 0),
         (rimlit(cut('tokyo/pant_cut.png'), 300, VIO), 8.64, 80)]
STAMP = stamp('GROS FLOCO', 80, RED)
PILL_VIN = pill('SUR VINTED', 40, RED, WHITE)
PILL_FOUR = pill('MON FOURNISSEUR', 40, VIO, INK)
PILL_AUTH = pill('AUTHENTIQUE', 42, VIO, INK, check=True)
PILL_BIO = pill('DISCORD EN BIO', 58, VIO, INK)


def angle(t):
    """Beam angle in degrees, positive = left plate down."""
    a = 0.0
    land = eback(k(t, 0.25, 0.5), 2.2)
    a = 16 * land
    for i, (_, t0, _) in enumerate(RIGHT):
        a -= 16 / 3 * eback(k(t, t0 + 0.1, 0.5), 2.0)
    return a


def ends(th):
    r = math.radians(th)
    lx, ly = PX - ARM * math.cos(r), PY + ARM * math.sin(r)
    rx, ry = PX + ARM * math.cos(r), PY - ARM * math.sin(r)
    return (lx, ly), (rx, ry)


def scale(img, t, a, col_l, col_r):
    th = angle(t)
    (lx, ly), (rx, ry) = ends(th)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    al = int(255 * a)
    metal = (200, 200, 214, al)
    # stand
    d.polygon([(PX - 20, PY), (PX + 20, PY), (PX + 34, 1640), (PX - 34, 1640)], fill=(70, 70, 82, al))
    d.rounded_rectangle([PX - 200, 1630, PX + 200, 1670], 18, fill=(60, 60, 70, al))
    # beam
    d.line([(lx, ly), (rx, ry)], fill=metal, width=16)
    d.ellipse([PX - 26, PY - 26, PX + 26, PY + 26], fill=(230, 230, 240, al))
    # needle
    r = math.radians(th)
    d.line([(PX, PY), (PX + 120 * math.sin(r), PY - 120 * math.cos(r))], fill=WHITE + (al,), width=6)
    plates = []
    for (ex, ey), col in (((lx, ly), col_l), ((rx, ry), col_r)):
        pyy = ey + HANG
        for dx in (-130, 130):
            d.line([(ex, ey), (ex + dx, pyy)], fill=(150, 150, 160, al), width=4)
        d.ellipse([ex - 165, pyy - 18, ex + 165, pyy + 18], fill=col + (al,))
        plates.append((ex, pyy))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(14))); img.alpha_composite(lay)
    return plates


def on_plate(img, prod, cx, plate_y, sc, a, drop=0.0):
    im, pad, h = prod
    foot = plate_y - 14 - drop
    cy = foot - (pad + h) * sc + im.height * sc / 2
    # crop reflection: paste only the body part
    body = im.crop((0, 0, im.width, pad + h + 6))
    paste(img, body, cx, cy - (im.height - body.height) * sc / 2, sc, a)


WORDS = [(0.08, 'UN'), (0.24, 'SEUL'), (0.48, 'JOGGING'), (0.88, 'À'), (1.04, '250'), (1.76, 'BALLES ?!'),
         (2.56, 'LE'), (2.84, 'BERLIN,'), (3.28, 'SUR'), (3.44, 'VINTED.'), (4.16, 'METS-LE'), (4.4, 'SUR'),
         (4.52, 'LA'), (4.76, 'BALANCE.'), (5.36, 'DE'), (5.44, "L'AUTRE"), (5.72, 'CÔTÉ :'), (6.373, 'LA'),
         (6.48, 'VESTE'), (6.8, 'POUMON,'), (7.48, 'LE'), (7.6, 'HAUT'), (7.76, 'DIVISION,'), (8.52, 'LE'),
         (8.64, 'TOKYO.'), (10.0, 'TROIS'), (10.24, 'PIÈCES'), (10.56, 'POUR'), (10.68, 'LE'), (10.8, 'PRIX'),
         (11.013, "D'UNE,"), (11.253, 'GROS'), (11.44, 'FLOCO.'), (12.053, "C'EST"), (12.24, 'ÇA,'), (12.64, 'TROIS'),
         (12.88, 'FOIS'), (13.04, 'MOINS'), (13.32, 'CHER.'), (13.84, 'AUTHENTIQUE,'), (14.52, 'EN'),
         (14.64, 'DÉSTOCKAGE.'), (15.52, 'LE'), (15.72, 'DISCORD'), (16.04, 'EST'), (16.16, 'EN'), (16.32, 'BIO.')]
BREAKS = [0.08, 2.56, 4.16, 5.36, 6.373, 7.48, 8.52, 10.0, 11.253, 12.053, 13.84, 15.52]
AC = {'250': RED, 'BALLES ?!': RED, 'BERLIN,': RED, 'VINTED.': RED, 'BALANCE.': VIO, 'POUMON,': VIO,
      'DIVISION,': VIO, 'TOKYO.': VIO, 'TROIS': VIO, "D'UNE,": VIO, 'FLOCO.': RED, 'CHER.': VIO,
      'AUTHENTIQUE,': VIO, 'DÉSTOCKAGE.': VIO, 'DISCORD': VIO, 'BIO.': VIO}


def render(t):
    img = stage2(t, RED if t < 5.3 else VIO, 0.6)
    cta = t >= 15.4
    sc_all = 1.0
    a = 1.0
    plates = scale(img, t, a, RED, VIO)
    (lx, lpy), (rx, rpy) = plates
    # Berlin slams on the left plate (visible from frame 0, falling)
    p = eio(k(t, 0.0, 0.3))
    on_plate(img, BERLIN, lx, lpy, 1.0, 1.0, drop=(1 - p) * 700)
    # 250 € tag above Berlin
    if t >= 1.04:
        q = eback(k(t, 1.04, 0.35), 2.0)
        paste(img, glow_num('250 €', 120 if t < 2.6 else 90, RED), lx, lpy - 560, q, min(1, q * 2))
    if t >= 2.84:
        q = eback(k(t, 2.84, 0.35), 1.5)
        paste(img, PILL_VIN, lx, lpy + 70, q, min(1, q))
    # right side items
    if t >= 5.36:
        q = eback(k(t, 5.4, 0.35), 1.5)
        paste(img, PILL_FOUR, rx, rpy + 70, q, min(1, q))
    for prod, t0, dx in RIGHT:
        if t >= t0 - 0.3:
            pp = eio(k(t, t0 - 0.3, 0.4))
            on_plate(img, prod, rx + dx, rpy, 0.88, min(1, pp * 2), drop=(1 - pp) * 700)
    # level: "3 = 1"
    if 10.0 <= t < 12.6:
        q = eback(k(t, 10.0, 0.35), 1.8)
        paste(img, glow_num('3 = 1', 150, VIO), 540, 1500, q, min(1, q * 2) * (1 - eio(k(t, 12.4, 0.2))))
    if 11.44 <= t < 12.7:
        q = eback(k(t, 11.44, 0.25), 2.4)
        paste(img, STAMP, lx + 80, lpy - 250, 1.5 - 0.5 * q, min(1, q * 2) * (1 - eio(k(t, 12.5, 0.2))), rot=-12)
    if 12.64 <= t < 15.5:
        q = eback(k(t, 12.64, 0.4), 1.8)
        paste(img, glow_num('÷3', 200, VIO), 540, 1500, q, min(1, q * 2) * (1 - eio(k(t, 15.3, 0.2))))
    y = 1760
    tw = PILL_AUTH.width + PILL_DEST.width + 24
    if 13.84 <= t < 15.6:
        out = eio(k(t, 15.4, 0.2))
        pa = eback(k(t, 13.84, 0.4), 1.4)
        xa = 540 if t < 14.64 else 540 + (-tw / 2 + PILL_AUTH.width / 2) * eo(k(t, 14.64, 0.3))
        paste(img, PILL_AUTH, xa, y, pa, min(1, pa) * (1 - out))
        if t >= 14.64:
            pd = eback(k(t, 14.64, 0.4), 1.4)
            paste(img, PILL_DEST, 540 + tw / 2 - PILL_DEST.width / 2, y, pd, min(1, pd) * (1 - out))
    if cta:
        pointer(img, t, 15.6, VIO)
        pb = eback(k(t, 15.8, 0.4), 1.4)
        paste(img, PILL_BIO, 540, 1760, pb, min(1, pb))
    headline(img, t, WORDS, BREAKS, AC)
    return finish(img, t)


def sfx():
    out, add = mixer(DUR)
    add(0.25, impact(), 0.6)
    x = tt(0.5); creak = np.sin(2 * np.pi * (300 + 80 * np.sin(x * 30)) * x) * np.exp(-x * 6) * 0.4
    add(0.35, creak, 0.15)
    add(2.84, pop(), 0.15)
    add(5.4, pop(), 0.15)
    for _, t0, _ in RIGHT: add(t0 + 0.1, impact(), 0.25); add(t0 + 0.15, creak, 0.1)
    for i in range(3): add(10.0 + i * 0.08, tick(2600), 0.12)
    add(11.44, impact(), 0.3)
    add(12.64, impact(), 0.3)
    add(15.4, whoosh(0.45, 4), 0.2)
    return out


if __name__ == '__main__':
    run('balance', render, sfx, VO, DUR)

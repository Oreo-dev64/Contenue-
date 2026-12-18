"""Video 70 (~13.2 s): 'POURQUOI C'EST TROIS FOIS MOINS CHER ?!' - an animated flow chart: DÉSTOCKAGE (fins de
série) -> CARTONS ENTIERS (warehouse footage) -> MON FOURNISSEUR -> TOI, a light pulse travelling down the line;
the side branch REVENDEUR / PRIX VINTED gets crossed out. Authentique, Discord en bio."""
from kit20 import *
from vo20 import POURQUOI as WORDS

DUR = 13.17
COL = TEAL
CLIP = Clip('v4.mp4')
BREAKS = [0.08, 2.48, 3.627, 5.76, 7.28, 8.92, 10.12, 11.2, 11.96]
AC = {'POURQUOI': COL, 'TROIS': GREEN, 'FOIS': GREEN, 'MOINS': GREEN, 'CHER ?!': GREEN, 'DÉSTOCKAGE :': COL,
      'SÉRIE': COL, 'CARTONS': COL, 'ENTIERS.': COL, 'FOURNISSEUR': GREEN, 'TOI,': GREEN, 'DIRECT.': GREEN,
      'REVENDEUR': RED, 'VINTED.': RED, 'AUTHENTIQUE.': GREEN, 'DISCORD': GREEN, 'BIO.': GREEN}
Q = glow_num('÷3 ?', 300, GREEN)
NODES = [  # label, y, t0, col
    ('DÉSTOCKAGE', 720, 2.56, COL),
    ('CARTONS ENTIERS', 1000, 4.76, COL),
    ('MON FOURNISSEUR', 1360, 5.88, GREEN),
    ('TOI', 1660, 7.44, GREEN),
]
NIMG = [pill(l, 60, c, INK) for l, _, _, c in NODES]
SIDE = [('REVENDEUR', 1180, 9.12, 9.7), ('PRIX VINTED', 1510, 10.32, 10.9)]
SIMG = [pill(l, 50, (60, 60, 66), WHITE) for l, *_ in SIDE]
P_AUTH = pill('AUTHENTIQUE', 60, GREEN, INK, check=True)
P_DIRECT = pill('DIRECT', 48, GREEN, INK)
DIV3 = glow_num('÷3', 280, GREEN)
NX = 330
SX = 790


def line(img, x0, y0, x1, y1, p, col, w=8):
    if p <= 0: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.line([(x0, y0), (x0 + (x1 - x0) * p, y0 + (y1 - y0) * p)], fill=col + (255,), width=w)
    if p >= 1:
        d.polygon([(x1, y1 + 6), (x1 - 20, y1 - 26), (x1 + 20, y1 - 26)] if y1 > y0 else
                  [(x1 + 6, y1), (x1 - 26, y1 - 20), (x1 - 26, y1 + 20)], fill=col + (255,))
    g = lay.filter(ImageFilter.GaussianBlur(8)); img.alpha_composite(g); img.alpha_composite(lay)


def render(t):
    img = stage2(t, GREEN if t >= 5.76 else COL, 0.6)
    if t < 2.6:
        pop_in(img, Q, t, 0.08, 540, 1100, t_out=2.3, s=2.0, rot=-6)
    flow_out = eio(k(t, 11.0, 0.35))
    a = 1 - flow_out
    if t >= 2.48 and a > 0:
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        # warehouse window next to 'cartons entiers'
        if t >= 4.76:
            p = eo(k(t, 4.76, 0.4))
            paste(lay, window(CLIP, 0.3 + (t - 4.76), 420, 300, COL), 810, 940, 0.9 + 0.1 * p, p)
        # links
        for i in range(3):
            y0 = NODES[i][1] + 52; y1 = NODES[i + 1][1] - 58
            line(lay, NX, y0, NX, y1, eo(k(t, NODES[i + 1][2] - 0.35, 0.35)), NODES[i + 1][3])
        # pulse travelling down the chain once the chain is complete
        if t >= 7.6:
            ph = ((t - 7.6) * 0.6) % 1
            y = NODES[0][1] + (NODES[3][1] - NODES[0][1]) * ph
            dd = ImageDraw.Draw(lay)
            dd.ellipse([NX - 18, y - 18, NX + 18, y + 18], fill=(255, 255, 255, 255))
        for im, (l, y, t0, c) in zip(NIMG, NODES):
            pop_in(lay, im, t, t0, NX, y, s=1.6)
        # 'direct' tag on the last link
        pop_in(lay, P_DIRECT, t, 8.44, NX - 190, (NODES[2][1] + NODES[3][1]) / 2)
        # side branch: crossed out
        for im, (l, y, t0, tx) in zip(SIMG, SIDE):
            if t >= t0:
                line(lay, NX + 30, y, SX - im.width / 2 - 20, y, eo(k(t, t0, 0.3)), (90, 90, 96), 6)
                pop_in(lay, im, t, t0 + 0.15, SX, y)
                if t >= tx:
                    strike(lay, SX, y, im.width * 1.05, eo(k(t, tx, 0.15)), RED, 12)
                    xmark(lay, SX, y, 40, eo(k(t, tx, 0.25)), RED, 14)
        paste(img, lay, 540, 960, 1 - 0.15 * flow_out, a)
    if t >= 11.2:
        pop_in(img, DIV3, t, 11.2, 540, 1000, t_out=11.9, rot=-6, s=2.0)
    cta(img, t, 11.96, GREEN, y=1600, extra=(P_AUTH,))
    if 11.2 <= t < 11.96: pop_in(img, P_AUTH, t, 11.25, 540, 1410)
    headline(img, t, WORDS, BREAKS, AC, y_top=290)
    cues = [0.08, 2.56, 4.76, 5.88, 7.44, 9.7, 10.9, 11.2]
    return finish(zoom(img, punch(t, cues, 0.025) + 0.05 * (1 - eo(k(t, 0, 0.5)))), t)


def sfx():
    return light_sfx(DUR, impacts=[0.08], whooshes=[4.76, 11.0],
                     pops=[2.56, 5.88, 7.44, 8.44, 11.2, 12.0], ticks=[9.7, 10.9])


if __name__ == '__main__':
    run('pourquoi', render, sfx, vo('pourquoi'), DUR)

"""Video 99 (~7.6 s): 'LE CADEAU PARFAIT POUR UN RUNNER ?' A wrapped gift box shakes in the dark; on 'ouvre' the lid
flies off, light bursts out and the Running Division set rises from the box, name on the box, AUTHENTIQUE /
DÉSTOCKAGE pills, Discord CTA."""
from kit24 import *

NAME = 'cadeau'
DUR = 7.6
WS = words(NAME)
T_OPEN = at(WS, 'OUVRE.')
T_NAME = at(WS, "L'ENSEMBLE")
T_AUTH = at(WS, 'AUTHENTIQUE,')
T_DEST = at(WS, 'DÉSTOCKAGE.')
T_CTA = at(WS, 'DISCORD') - 0.12
BREAKS = [0.0, T_OPEN, T_NAME, T_AUTH, at(WS, 'EN'), T_CTA - 0.05]
ACC = {'CADEAU': RED, 'PARFAIT': GOLD, 'OUVRE.': GOLD, 'AUTHENTIQUE,': GREEN, 'DÉSTOCKAGE.': GREEN,
       'DISCORD': GREEN, 'BIO.': GREEN, 'DIVISION,': GREEN}
HL = WS
BX, BTOP, BW, BH = 540, 1020, 620, 470
RED_BOX = (178, 24, 36)
RIB = (236, 190, 70)


@functools.lru_cache(None)
def box_front():
    im = Image.new('RGBA', (BW, BH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, BW - 1, BH - 1], 18, fill=RED_BOX + (255,))
    d.rectangle([BW / 2 - 40, 0, BW / 2 + 40, BH], fill=RIB + (255,))
    g = Image.new('L', (BW, BH), 0); ImageDraw.Draw(g).rectangle([0, 0, BW * 0.35, BH], fill=50)
    sh = Image.new('RGBA', (BW, BH), (255, 255, 255, 255)); sh.putalpha(ImageChops.multiply(
        g.filter(ImageFilter.GaussianBlur(50)), im.getchannel('A')))
    im.alpha_composite(sh)
    return im


@functools.lru_cache(None)
def box_inside():
    im = Image.new('RGBA', (BW, 90), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(0, 90), (40, 0), (BW - 40, 0), (BW, 90)], fill=(70, 10, 16, 255))
    return im


@functools.lru_cache(None)
def lid():
    w, h = BW + 50, 130
    im = Image.new('RGBA', (w, h + 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 120, w - 1, 120 + h - 1], 18, fill=(196, 30, 44, 255))
    d.rectangle([w / 2 - 40, 120, w / 2 + 40, 120 + h], fill=RIB + (255,))
    # bow
    c = w / 2
    d.ellipse([c - 150, 20, c - 10, 130], outline=RIB + (255,), width=26)
    d.ellipse([c + 10, 20, c + 150, 130], outline=RIB + (255,), width=26)
    d.ellipse([c - 30, 90, c + 30, 140], fill=RIB + (255,))
    return im


@functools.lru_cache(None)
def hero(lit):
    top = flat('rd_top', 400, GREEN if lit else (255, 214, 140), 0.5)
    pants = flat('rd_pants', 620, GREEN if lit else (255, 214, 140), 0.5)
    out = Image.new('RGBA', (top.width + pants.width - 150, pants.height), (0, 0, 0, 0))
    out.alpha_composite(top, (0, 60))
    out.alpha_composite(pants, (top.width - 150, 0))
    return out


@functools.lru_cache(None)
def burst():
    s = 1300
    lay = Image.new('L', (s, s), 0); d = ImageDraw.Draw(lay)
    c = s / 2
    for i in range(14):
        a = -math.pi / 2 + (i - 6.5) * 0.12
        d.polygon([(c, c), (c + c * math.cos(a - 0.03), c + c * math.sin(a - 0.03)),
                   (c + c * math.cos(a + 0.03), c + c * math.sin(a + 0.03))], fill=110)
    lay = lay.filter(ImageFilter.GaussianBlur(14))
    im = Image.new('RGBA', (s, s), (255, 226, 160, 255)); im.putalpha(lay)
    return im


NAME_P = pill('RUNNING DIVISION', 50, WHITE, INK)
P_AUTH = pill('AUTHENTIQUE', 68, GREEN, INK, check=True)
P_DEST = pill('DÉSTOCKAGE', 68, WHITE, INK, check=True)


def render(t):
    lit = t >= T_AUTH
    img = stage2(t, GREEN if lit else (120, 36, 44), 0.55)
    shake = 0
    if t < T_OPEN:
        shake = 6 * math.sin(t * 40) * (0.4 + 0.6 * (int(t * 2) % 2))
    q = eo(k(t, 0.0, 0.4))
    by = BTOP + 120 * (1 - q)
    op = k(t, T_OPEN, 0.5)
    # light burst
    if t >= T_OPEN:
        a = eo(k(t, T_OPEN, 0.3)) * (0.7 + 0.3 * math.sin(t * 3))
        b = burst().rotate(4 * math.sin(t), resample=Image.BICUBIC)
        paste(img, b, BX, by, 1, a * (0.6 if lit else 1))
    paste(img, box_inside(), BX + shake, by - 40, 1, q)
    # hero rising
    if t >= T_OPEN + 0.1:
        p = eback(k(t, T_OPEN + 0.1, 0.6), 1.2)
        hy = by + 300 - 640 * min(1.05, p)
        paste(img, hero(lit), BX, hy, 0.8 + 0.2 * min(1, p), 1)
    paste(img, box_front(), BX + shake, by + BH / 2, 1, q)
    # lid
    if t < T_OPEN + 0.8:
        e = eio(op)
        lx = BX + shake + 520 * e
        ly = by - 30 - 700 * e + 900 * e * e
        paste(img, lid(), lx, ly - 60, 1, q * (1 - k(t, T_OPEN + 0.5, 0.3)), -35 * e)
    if T_OPEN <= t < T_OPEN + 0.2: flash(img, 0.45 * (1 - k(t, T_OPEN, 0.2)), (255, 230, 170))
    if lit and t < T_AUTH + 0.2: flash(img, 0.25 * (1 - k(t, T_AUTH, 0.2)), GREEN)
    pop_in(img, NAME_P, t, T_NAME, BX, by + 220, s=1.8, t_out=T_CTA - 0.15)
    pop_in(img, P_AUTH, t, T_AUTH - 0.05, 540, 1640, rot=-3, s=1.8, t_out=T_CTA - 0.15)
    pop_in(img, P_DEST, t, T_DEST - 0.05, 540, 1770, rot=2, s=1.8, t_out=T_CTA - 0.15)
    headline(img, t, HL, BREAKS, ACC, y_top=300)
    cta(img, t, T_CTA, GREEN, y=1720)
    cues = [T_OPEN, T_NAME, T_AUTH, T_DEST, T_CTA]
    return finish(zoom(img, punch(t, cues, 0.03)), t)


def sfx():
    ticks = [0.3 + j * 0.25 for j in range(int((T_OPEN - 0.3) / 0.25))]
    return light_sfx(DUR, impacts=[T_OPEN], whooshes=[T_OPEN + 0.1, T_CTA], ticks=ticks,
                     pops=[T_NAME, T_AUTH, T_DEST])


if __name__ == '__main__':
    run(NAME, render, sfx, vo24(NAME), DUR)

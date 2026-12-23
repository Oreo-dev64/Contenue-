"""Video 93 (~8.7 s): 'REGARDE DE PLUS PRÈS.' The Berlin pants fill the frame, dimmed; a magnifying glass glides
over them and stops on each detail as it is named (orange swoosh, patch, Berlin print), showing it magnified with a
label. 'Tout est authentique': the glass flies off, the pants light up green, AUTHENTIQUE / DÉSTOCKAGE, CTA."""
from kit24 import *

NAME = 'loupe'
DUR = 8.7
WS = words(NAME)
T_PTS = [at(WS, 'LE'), at(WS, 'LE', 2.5), at(WS, 'LE', 3.5)]
T_ALL = at(WS, 'TOUT')
T_AUTH = at(WS, 'AUTHENTIQUE,')
T_DEST = at(WS, 'DÉSTOCKAGE.')
T_CTA = at(WS, 'DISCORD') - 0.12
BREAKS = [0.0, T_PTS[0], T_PTS[1], T_PTS[2], T_ALL, T_CTA - 0.05]
ACC = {'PRÈS.': GOLD, 'ORANGE.': (255, 140, 40), 'PATCH.': GREEN, 'BERLIN.': GREEN, 'AUTHENTIQUE,': GREEN,
       'DÉSTOCKAGE.': GREEN, 'DISCORD': GREEN, 'BIO.': GREEN}
HL = WS

PTS = [(0.30, 0.76), (0.83, 0.42), (0.40, 0.225)]
LABELS = ['SWOOSH ORANGE', 'PATCH', 'PRINT BERLIN']
PH = 1150
SRC = cut('berlin')
SD = PH / SRC.height
PW = round(SRC.width * SD)
PX0, PY0 = 540 - PW / 2, 1090 - PH / 2
R = 205
Z = 2.4
BG = (16, 16, 20)


@functools.lru_cache(None)
def product(lit):
    im = flat('berlin', PH, GREEN if lit else None, 0.45)
    if lit: return im
    rgb = Image.eval(im.convert('RGB'), lambda v: int(v * 0.5))
    rgb.putalpha(im.getchannel('A'))
    return rgb


@functools.lru_cache(None)
def src_bg():
    pad = 400
    out = Image.new('RGBA', (SRC.width + 2 * pad, SRC.height + 2 * pad), BG + (255,))
    out.alpha_composite(SRC, (pad, pad))
    return out, pad


@functools.lru_cache(None)
def lens_mask():
    s = 2 * R
    m = Image.new('L', (s * 2, s * 2), 0)
    ImageDraw.Draw(m).ellipse([0, 0, s * 2 - 1, s * 2 - 1], fill=255)
    return m.resize((s, s), Image.LANCZOS)


def scr(u, v):
    return PX0 + u * PW, PY0 + v * PH


def loupe_pos(t):
    if t < T_PTS[0] - 0.35:
        p = eo(k(t, 0.0, 0.6))
        x = 540 + 200 * math.sin(t * 2.2) ; y = 1100 + 120 * math.cos(t * 1.7)
        return x + 700 * (1 - p), y + 500 * (1 - p)
    for j in range(2, -1, -1):
        if t >= T_PTS[j] - 0.35:
            x1, y1 = scr(*PTS[j])
            if j == 0:
                x0, y0 = 540 + 200 * math.sin((T_PTS[0] - 0.35) * 2.2), 1100 + 120 * math.cos((T_PTS[0] - 0.35) * 1.7)
            else:
                x0, y0 = scr(*PTS[j - 1])
            p = eio(k(t, T_PTS[j] - 0.35, 0.45))
            x, y = x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
            if j == 2 and t >= T_ALL - 0.15:
                q = eio(k(t, T_ALL - 0.15, 0.4))
                x += 900 * q; y -= 700 * q
            return x + 6 * math.sin(t * 5), y + 6 * math.cos(t * 4)


def draw_loupe(img, t):
    lx, ly = loupe_pos(t)
    if lx > W + R: return
    a = 1.0
    sc_src = SD * Z
    sx, sy = (lx - PX0) / SD, (ly - PY0) / SD
    big, pad = src_bg()
    r_src = R / sc_src
    crop = big.crop((int(sx + pad - r_src), int(sy + pad - r_src), int(sx + pad + r_src), int(sy + pad + r_src)))
    lens = crop.resize((2 * R, 2 * R), Image.LANCZOS)
    lens.putalpha(lens_mask())
    # shadow + lens
    sh = Image.new('RGBA', (2 * R + 120, 2 * R + 120), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([60, 70, 60 + 2 * R, 70 + 2 * R], fill=(0, 0, 0, 170))
    paste(img, sh.filter(ImageFilter.GaussianBlur(24)), lx, ly + 10, 1, a)
    # handle
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    hx0, hy0 = lx + R * 0.72, ly + R * 0.72
    hx1, hy1 = hx0 + 150, hy0 + 150
    d.line([(hx0, hy0), (hx1, hy1)], fill=(70, 70, 80, 255), width=44)
    d.line([(hx0 + 60, hy0 + 60), (hx1, hy1)], fill=(35, 35, 42, 255), width=48)
    img.alpha_composite(lay)
    paste(img, lens, lx, ly, 1, a)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse([lx - R - 8, ly - R - 8, lx + R + 8, ly + R + 8], outline=(235, 235, 240, 255), width=16)
    d.arc([lx - R + 26, ly - R + 26, lx + R - 26, ly + R - 26], 200, 250, fill=(255, 255, 255, 120), width=10)
    glow_layer(img, lay, 8)


TAGS = [pill(l, 50, GREEN if i else (255, 140, 40), INK) for i, l in enumerate(LABELS)]
P_AUTH = pill('AUTHENTIQUE', 70, GREEN, INK, check=True)
P_DEST = pill('DÉSTOCKAGE', 70, WHITE, INK, check=True)


def render(t):
    lit = t >= T_ALL
    img = stage2(t, GREEN if lit else (70, 70, 85), 0.6 if lit else 0.4)
    q = eo(k(t, 0.0, 0.4))
    paste(img, product(False), 540, 1090 + 40 * (1 - q), 1, q)
    if lit:
        paste(img, product(True), 540, 1090, 1, eo(k(t, T_ALL, 0.3)))
        flash(img, 0.25 * (1 - k(t, T_ALL, 0.2)), GREEN)
    if t < T_ALL + 0.4:
        draw_loupe(img, t)
    for j in range(3):
        t0 = T_PTS[j] + 0.1
        t1 = T_PTS[j + 1] - 0.3 if j < 2 else T_ALL - 0.2
        x, y = scr(*PTS[j])
        tx = min(max(x, 260), 820)
        ty = y - R - 70 if y - R - 70 > 450 else y + R + 70
        pop_in(img, TAGS[j], t, t0, tx, ty, s=1.8, t_out=t1)
    pop_in(img, P_AUTH, t, T_AUTH - 0.05, 540, 1600, rot=-3, s=1.8, t_out=T_CTA - 0.15)
    pop_in(img, P_DEST, t, T_DEST - 0.05, 540, 1730, rot=2, s=1.8, t_out=T_CTA - 0.15)
    headline(img, t, HL, BREAKS, ACC, y_top=300)
    cta(img, t, T_CTA, GREEN, y=1700)
    cues = T_PTS + [T_ALL, T_DEST, T_CTA]
    return finish(zoom(img, punch(t, cues, 0.022)), t)


def sfx():
    return light_sfx(DUR, impacts=[T_ALL], whooshes=[p - 0.35 for p in T_PTS] + [T_ALL - 0.15, T_CTA],
                     pops=[p + 0.1 for p in T_PTS] + [T_AUTH, T_DEST])


if __name__ == '__main__':
    run(NAME, render, sfx, vo24(NAME), DUR)

"""Video 92 (~10.9 s): 'LANCE LA MACHINE.' A slot machine: the lever drops, three reels of Drive pieces spin and
stop one by one on Aeroswift, Tokyo, Berlin. 'Jackpot': bulbs flash, win line, AUTHENTIQUE / DÉSTOCKAGE pills.
'Ici, à tous les coups': the reels spin again and land on three other authentic pieces. Discord CTA."""
from kit24 import *

NAME = 'machine'
DUR = 10.9
WS = words(NAME)
ORDER = ['aero', 'tokyo', 'berlin', 'rd_pants', 'zab']
N = len(ORDER)
T_PULL = 0.15
T_STOP1 = [at(WS, 'AEROSWIFT.'), at(WS, 'TOKYO.'), at(WS, 'BERLIN.')]
T_JACK = at(WS, 'JACKPOT :')
T_AUTH = at(WS, 'AUTHENTIQUE,')
T_DEST = at(WS, 'DÉSTOCKAGE.')
T_RE = at(WS, 'ICI,')
T_STOP2 = [at(WS, 'COUPS,'), at(WS, 'DU', 8.5), at(WS, 'VRAI.')]
T_CTA = at(WS, 'DISCORD') - 0.12
BASE = [4, 3, 0]
LAND1 = [0, 1, 2]
LAND2 = [3, 0, 1]
BREAKS = [0.0, T_STOP1[0], T_STOP1[1], T_STOP1[2], T_JACK, at(WS, 'QUE'), T_RE, T_CTA - 0.05]
ACC = {'MACHINE.': GOLD, 'JACKPOT :': GOLD, 'AUTHENTIQUE,': GREEN, 'DÉSTOCKAGE.': GREEN, 'VRAI.': GREEN,
       'DISCORD': GREEN, 'BIO.': GREEN, 'NIKE': GREEN}
HL = WS

CX, CY = 520, 1010
WIN_W, WIN_H, CELL = 260, 600, 540
WX = [CX - 275, CX, CX + 275]
CAB = (CX - 440, CY - 380, CX + 440, CY + 380)


def reel_pos(j, t):
    """Reel position in item units (index at the window centre) and speed."""
    def spin(s0, idx, ta, tb, t):
        if t <= ta: return s0, 0.0
        turns = max(2, int(math.ceil(5 * (tb - ta))))
        F = N * turns + ((idx - s0) % N)
        if t >= tb:
            # small settle bounce after the stop
            b = 0.06 * math.sin(k(t, tb, 0.3) * math.pi) * (1 - k(t, tb, 0.3))
            return s0 + F - b, 0.0
        u = (t - ta) / (tb - ta)
        e = 1 - (1 - u) ** 2.4
        return s0 + F * e, F * 2.4 * (1 - u) ** 1.4 / (tb - ta)
    s, v = spin(BASE[j], LAND1[j], T_PULL + 0.2, T_STOP1[j], t)
    if t > T_RE:
        s2, v = spin(LAND1[j] % N, LAND2[j], T_RE + 0.05 * j, T_STOP2[j], t)
        s = s2
    return s, v


@functools.lru_cache(None)
def thumb(key):
    im = cut(key)
    sc = min((WIN_W - 30) / im.width, (CELL - 50) / im.height)
    return im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)


@functools.lru_cache(None)
def win_shade():
    a = np.zeros((WIN_H, WIN_W), np.uint8)
    y = np.abs(np.arange(WIN_H) - WIN_H / 2) / (WIN_H / 2)
    a[:] = (np.clip((y - 0.45) / 0.55, 0, 1) ** 1.5 * 230).astype(np.uint8)[:, None]
    im = Image.new('RGBA', (WIN_W, WIN_H), (8, 8, 10, 255)); im.putalpha(Image.fromarray(a))
    return im


def reel(j, t):
    s, v = reel_pos(j, t)
    lay = Image.new('RGBA', (WIN_W, WIN_H), (238, 238, 240, 255))
    base = math.floor(s)
    for o in range(-2, 3):
        idx = base + o
        y = WIN_H / 2 + (idx - s) * CELL
        th = thumb(ORDER[idx % N])
        lay.alpha_composite(th, (int((WIN_W - th.width) / 2), int(y - th.height / 2)))
    if v > 4:
        f = max(1, min(18, int(v / 4)))
        lay = lay.resize((WIN_W, max(8, WIN_H // f)), Image.BILINEAR).resize((WIN_W, WIN_H), Image.BILINEAR)
    lay.alpha_composite(win_shade())
    return rounded(lay, 26)


def cabinet(img, t, won):
    x0, y0, x1, y1 = CAB
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    edge = GREEN if won else GOLD
    d.rounded_rectangle([x0, y0, x1, y1], 56, fill=(22, 22, 28, 255), outline=edge + (255,), width=8)
    # bulbs around the frame
    n = 13
    for i in range(n):
        for yy in (y0 + 38, y1 - 38):
            x = x0 + 60 + i * (x1 - x0 - 120) / (n - 1)
            on = (i + int(t * (14 if won else 4)) + (yy > CY)) % 2 == 0
            c = (GREEN if i % 2 else GOLD) if won else GOLD
            a = 255 if on else 70
            d.ellipse([x - 11, yy - 11, x + 11, yy + 11], fill=c + (a,))
    glow_layer(img, lay, 12)
    # lever
    p = math.sin(math.pi * k(t, T_PULL, 0.45))
    p2 = math.sin(math.pi * k(t, T_RE - 0.2, 0.4))
    pp = max(p, p2)
    lx = x1 + 34
    ly_top = CY - 180 + 330 * pp
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([x1 - 4, CY - 30, lx + 10, CY + 60], 16, fill=(60, 60, 70, 255))
    d.line([(lx, CY + 10), (lx, ly_top)], fill=(170, 170, 180, 255), width=16)
    d.ellipse([lx - 34, ly_top - 34, lx + 34, ly_top + 34], fill=RED + (255,))
    img.alpha_composite(lay)


@functools.lru_cache(None)
def name_tag(key, green):
    return pill(NAMES[key] if key != 'rd_pants' else 'DIVISION', 34, GREEN if green else WHITE, INK)


P_AUTH = pill('AUTHENTIQUE', 66, GREEN, INK, check=True)
P_DEST = pill('DÉSTOCKAGE', 66, WHITE, INK, check=True)


def render(t):
    won = (T_JACK <= t < T_RE) or t >= T_STOP2[2]
    img = stage2(t, GREEN if won else (95, 75, 30), 0.6)
    cabinet(img, t, won)
    for j in range(3):
        paste(img, reel(j, t), WX[j], CY, 1, 1)
    if won:
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).line([(CAB[0] + 30, CY), (CAB[2] - 30, CY)], fill=GREEN + (150,), width=6)
        glow_layer(img, lay, 10)
    # name tags under the reels when each lands
    for j in range(3):
        if T_STOP1[j] <= t < T_RE:
            pop_in(img, name_tag(ORDER[LAND1[j]], t >= T_JACK), t, T_STOP1[j], WX[j], CY + 445, s=1.8, t_out=T_RE - 0.2)
        if t >= T_STOP2[j]:
            pop_in(img, name_tag(ORDER[LAND2[j]], True), t, T_STOP2[j], WX[j], CY + 445, s=1.8)
    pop_in(img, P_AUTH, t, T_AUTH - 0.05, 540, 1580, rot=-3, s=1.8, t_out=T_RE - 0.15)
    pop_in(img, P_DEST, t, T_DEST - 0.05, 540, 1710, rot=2, s=1.8, t_out=T_RE - 0.15)
    for c in [T_JACK, T_STOP2[2]]:
        if c <= t < c + 0.2: flash(img, 0.3 * (1 - (t - c) / 0.2), GREEN)
    headline(img, t, HL, BREAKS, ACC, y_top=300)
    cta(img, t, T_CTA, GREEN, y=1650)
    cues = T_STOP1 + [T_JACK, T_AUTH, T_DEST] + T_STOP2 + [T_CTA]
    return finish(zoom(img, punch(t, cues, 0.025)), t)


def sfx():
    ticks = []
    for ta, tb in ((T_PULL + 0.2, T_STOP1[2]), (T_RE, T_STOP2[2])):
        tt = ta
        while tt < tb - 0.1:
            ticks.append(tt); tt += 0.09
    return light_sfx(DUR, impacts=[T_JACK, T_STOP2[2]], whooshes=[T_PULL, T_RE - 0.2, T_CTA],
                     ticks=ticks, pops=T_STOP1[:2] + T_STOP2[:2] + [T_AUTH, T_DEST])


if __name__ == '__main__':
    run(NAME, render, sfx, vo24(NAME), DUR)

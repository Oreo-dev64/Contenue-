"""Video 89 (~9.2 s): 'CHOISIS TON FIT.' A 3D ring of five Drive pieces turns and snaps each named one to the
front (Aeroswift, Tokyo, Berlin, Running Division) with its name; on 'tout est authentique / en déstockage' it
spins fast with AUTHENTIQUE / DÉSTOCKAGE pills, slows down on 'choisis', lands, CTA."""
from kit24 import *

NAME = 'carrousel'
DUR = 9.2
WS = words(NAME)
ORDER = ['aero', 'tokyo', 'berlin', 'rd_pants', 'zab']
LABELS = ['AEROSWIFT', 'TOKYO', 'BERLIN', 'RUNNING DIVISION', 'ZABUZA']
T_NAMES = [at(WS, 'AEROSWIFT ?'), at(WS, 'TOKYO ?'), at(WS, 'BERLIN ?'), at(WS, 'RUNNING')]
T_SPIN = at(WS, 'TOUT')
T_AUTH = at(WS, 'AUTHENTIQUE,')
T_DEST = at(WS, 'DÉSTOCKAGE.')
T_SLOW = at(WS, 'CHOISIS,')
T_CTA = at(WS, 'DISCORD') - 0.1
HL = [(a, w) for a, w in WS if a < T_NAMES[0] - 0.05 or a >= T_SPIN]
BREAKS = [0.0, T_NAMES[0] - 0.05, T_SPIN, at(WS, 'TOUT', 5.5), T_SLOW, T_CTA]
ACC = {'FIT.': GREEN, 'AUTHENTIQUE,': GREEN, 'DÉSTOCKAGE.': GREEN, 'DISCORD': GREEN, 'BIO.': GREEN}

N = len(ORDER)
CX, CY, RX, RY = 540, 1010, 400, 120
H0 = 600
LAND = T_SLOW + 0.7          # ring settles on Aeroswift again
SPIN_TURNS = 3               # extra full turns during the spin


def rot(t):
    """Ring position in item units: item r is at the front."""
    if t < T_NAMES[0]:
        return -0.9 + 0.9 * eo(k(t, 0.0, T_NAMES[0] - 0.05))
    if t < T_SPIN:
        r = 0.0
        for j in range(1, 4):
            r += eback(k(t, T_NAMES[j] - 0.3, 0.38), 1.2)
        return r
    # spin from 3 to (N * SPIN_TURNS + N): accelerate then decelerate, land on item 0 (= multiple of N)
    a, b = 3.0, float(N * (SPIN_TURNS + 1))
    u = k(t, T_SPIN, LAND - T_SPIN)
    return a + (b - a) * (u * u * (3 - 2 * u)) ** 1.15 if u < 1 else b


@functools.lru_cache(None)
def item(j, lvl):
    """lvl 0..10: brightness; 11 = front with green halo."""
    if lvl == 11: return flat(ORDER[j], H0, GREEN, 0.5)
    im = flat(ORDER[j], H0, None).copy()
    f = 0.25 + 0.75 * lvl / 10
    rgb = Image.eval(im.convert('RGB'), lambda v: int(v * f))
    rgb.putalpha(im.getchannel('A'))
    return rgb


TAG = {l: pill(l, 64, WHITE, INK) for l in LABELS}
TAG_G = {l: pill(l, 64, GREEN, INK, check=True) for l in LABELS}
P_AUTH = pill('AUTHENTIQUE', 66, GREEN, INK, check=True)
P_DEST = pill('DÉSTOCKAGE', 66, WHITE, INK, check=True)


def floor_ring(img, a):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    fy = CY + H0 * 0.5 + 30
    d.ellipse([CX - RX - 140, fy - RY - 30, CX + RX + 140, fy + RY + 30], outline=GREEN + (int(110 * a),), width=4)
    glow_layer(img, lay, 12)


def render(t):
    spinning = T_SPIN <= t < LAND
    img = stage2(t, GREEN if t >= T_AUTH else (70, 70, 85), 0.6)
    r = rot(t)
    floor_ring(img, 0.4 + 0.6 * (t >= T_AUTH))
    blur_amt = 0
    if spinning:
        u = k(t, T_SPIN, LAND - T_SPIN)
        blur_amt = math.sin(math.pi * u) ** 2
    draws = []
    for j in range(N):
        a = (j - r) * 2 * math.pi / N
        z = math.cos(a)
        x = CX + RX * math.sin(a)
        y = CY - 90 * (1 - z)
        sc = 0.4 + 0.6 * ((z + 1) / 2) ** 1.4
        draws.append((z, j, x, y, sc))
    q = eo(k(t, 0.0, 0.4))
    for z, j, x, y, sc in sorted(draws):
        front = z > 0.97 and not spinning
        lvl = 11 if front and t >= T_NAMES[0] - 0.1 else int(round(10 * (z + 1) / 2))
        im = item(j, lvl)
        if blur_amt > 0.05 and not front:
            im = im.filter(ImageFilter.BoxBlur(int(1 + 10 * blur_amt)))
        paste(img, im, x, y, sc * (0.9 + 0.1 * q), q)
    # name tag of the front piece
    for j in range(4):
        t0 = T_NAMES[j]; t1 = T_NAMES[j + 1] if j < 3 else T_SPIN
        if t0 - 0.05 <= t < t1 + 0.2:
            pop_in(img, TAG_G[LABELS[j]] if j == 0 or True else TAG[LABELS[j]], t, t0 - 0.05, 540, 1500,
                   s=1.8, t_out=t1 - 0.12)
    pop_in(img, P_AUTH, t, T_AUTH - 0.05, 540, 1480, rot=-3, s=1.8, t_out=T_CTA - 0.25)
    pop_in(img, P_DEST, t, T_DEST - 0.05, 540, 1620, rot=2, s=1.8, t_out=T_CTA - 0.25)
    if t >= LAND: flash(img, 0.22 * (1 - k(t, LAND, 0.18)), GREEN)
    headline(img, t, HL, BREAKS, ACC, y_top=300)
    cta(img, t, T_CTA, GREEN, y=1560)
    cues = T_NAMES + [T_AUTH, T_DEST, LAND, T_CTA]
    return finish(zoom(img, punch(t, cues, 0.022)), t)


def sfx():
    spin_ticks = []
    tt = T_SPIN
    while tt < LAND:  # one tick per item passing the front
        spin_ticks.append(tt)
        r0 = math.floor(rot(tt))
        while tt < LAND and math.floor(rot(tt)) == r0: tt += 1 / 60
    return light_sfx(DUR, impacts=[LAND], whooshes=T_NAMES + [T_CTA], ticks=spin_ticks[1:], pops=[T_AUTH, T_DEST])


if __name__ == '__main__':
    run(NAME, render, sfx, vo24(NAME), DUR)

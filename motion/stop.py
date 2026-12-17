"""Video 76 (~13.7 s): 'STOP ! Si t'achètes du Nike running sur Vinted, regarde ça.' - a glitched red STOP, then a
3D carousel of five pieces orbiting in the dark; each name brings its piece to the front with its Vinted price,
then 'TOUT ÇA' spins the carousel and every tag flips to ÷3. Authentique / déstockage / 3x moins cher, Discord en bio."""
from kit20 import *
from vo21 import STOP as WORDS

DUR = 13.7
VO = os.path.join(SCR, 'dl_vo21', 'stop.mp3')
COL = (255, 70, 90)
NAMES = [('POUMON', 120, 4.187), ('AEROSWIFT', 130, 4.8), ('DIVISION', 160, 5.84), ('ZABUZA', 180, 6.72), ('BERLIN', 250, 7.6)]
PR = {n: product(n, 470, WHITE) for n, *_ in NAMES}
PRG = {n: product(n, 470, GREEN) for n, *_ in NAMES}
TAGS = {n: pill(f'{p} €', 56, RED, WHITE) for n, p, _ in NAMES}
TAGG = pill('÷3', 60, GREEN, INK)
LBL = {n: pill('NIKE ' + n, 40, WHITE, INK) for n, *_ in NAMES}
BREAKS = [1.013, 3.04, 4.187, 4.8, 5.84, 6.72, 7.6, 8.32, 9.04, 10.64, 12.52]
AC = {"T'ACHÈTES": WHITE, 'NIKE': COL, 'RUNNING': COL, 'VINTED,': RED, 'REGARDE': WHITE, 'ÇA.': COL,
      'POUMON.': GOLD, 'AEROSWIFT.': GOLD, 'DIVISION.': GOLD, 'ZABUZA.': GOLD, 'BERLIN.': GOLD, 'TOUT': GREEN,
      'ÇA :': GREEN, 'AUTHENTIQUE,': GREEN, 'DÉSTOCKAGE,': GREEN, 'TROIS': GREEN, 'FOIS': GREEN, 'MOINS': GREEN,
      'CHER': GREEN, 'FOURNISSEUR.': GREEN, 'DISCORD': GREEN, 'BIO.': GREEN}
P_AUTH = pill('AUTHENTIQUE', 56, GREEN, INK, check=True)
P_DEST = pill('DÉSTOCKAGE', 56, WHITE, INK, check=True)
P_3X = pill('3X MOINS CHER', 64, GREEN, INK)
CX, CY, RX = 540, 1230, 360
STEP = 360 / len(NAMES)


def stop_word(t):
    f = font(330)
    lay = Image.new('RGBA', (W, 600), (0, 0, 0, 0))
    for dx, c in ((-14, (255, 0, 60)), (14, (0, 220, 255)), (0, (255, 255, 255))):
        tl = Image.new('RGBA', lay.size, (0, 0, 0, 0))
        ImageDraw.Draw(tl).text((540 + dx * (1 + math.sin(t * 40)), 300), 'STOP', font=f, fill=c + (255 if dx == 0 else 170,), anchor='mm')
        lay.alpha_composite(tl)
    # glitch slices
    rng = np.random.default_rng(int(t * 30))
    arr = np.array(lay)
    for _ in range(5):
        y = int(rng.integers(0, 560)); h = int(rng.integers(6, 40)); s = int(rng.integers(-60, 60))
        arr[y:y + h] = np.roll(arr[y:y + h], s, axis=1)
    lay = Image.fromarray(arr)
    g = lay.filter(ImageFilter.GaussianBlur(24))
    out = Image.new('RGBA', lay.size, (0, 0, 0, 0)); out.alpha_composite(g); out.alpha_composite(g); out.alpha_composite(lay)
    return out


def base_angle(t):
    """Carousel rotation (degrees). Free spin, then each name snaps its piece to the front, then a fast spin."""
    if t < NAMES[0][2]: return t * 50
    keys = [(NAMES[0][2] - 0.01, NAMES[0][2] * 50)]
    ang = NAMES[0][2] * 50
    for i, (_, _, ti) in enumerate(NAMES):
        target = -i * STEP
        while target < ang - 180: target += 360
        while target > ang + 180: target -= 360
        keys.append((ti, target)); ang = target
    a = keys[0][1]
    for (t0, a0), (t1, a1) in zip(keys, keys[1:]):
        if t >= t1: a = a1
        elif t >= t0:
            a = a0 + (a1 - a0) * eio(k(t, t1 - 0.05, 0.4)); break
    a = a
    if t >= 8.32: a += 720 * eio(k(t, 8.32, 1.3)) + max(0, t - 9.62) * 25
    return a


def carousel(img, t, a_all):
    base = base_angle(t)
    items = []
    for i, (n, p, ti) in enumerate(NAMES):
        th = math.radians(base + i * STEP)
        z = math.cos(th)
        x = CX + RX * math.sin(th)
        y = CY - 40 * z
        sc = 0.36 + 0.62 * ((z + 1) / 2) ** 1.4
        items.append((z, i, n, x, y, sc))
    items.sort()
    flip0 = 8.6
    for z, i, n, x, y, sc in items:
        a = (0.2 + 0.8 * ((z + 1) / 2) ** 2) * a_all
        green = t >= flip0 + 0.1 * i + 0.15
        place_product(img, PRG[n] if green else PR[n], x, y + 200 * sc, sc, a)
        # tag with a card flip
        fp = k(t, flip0 + 0.1 * i, 0.3)
        sx = abs(math.cos(math.pi * fp))
        tag = TAGG if fp >= 0.5 else TAGS[n]
        show = (z > 0.75) if t < flip0 else True
        if sx > 0.05 and a > 0.1 and show:
            tg = tag.resize((max(1, int(tag.width * sx * sc * 1.2)), int(tag.height * sc * 1.2)))
            paste(img, tg, x, y + 260 * sc, 1, a)
    # front label
    for n, p, ti in NAMES:
        nxt = [x[2] for x in NAMES if x[2] > ti]
        t1 = nxt[0] if nxt else 8.32
        pop_in(img, LBL[n], t, ti + 0.1, CX, 780, t_out=t1 - 0.15)


def render(t):
    img = stage2(t, GREEN if t >= 8.6 else COL, 0.8 if t >= 1.0 else 0.3)
    if t < 1.05:
        strobe = 0.25 if int(t * 12) % 2 else 0
        flash(img, strobe * (1 - k(t, 0.8, 0.25)), RED)
        p = eback(k(t, 0.08, 0.25), 2.5); out = eio(k(t, 0.85, 0.2))
        paste(img, stop_word(t), 540, 1000, (1.5 - 0.5 * min(1, p)) * (1 + 0.6 * out), min(1, p * 2) * (1 - out))
    if t >= 0.9:
        a = eo(k(t, 0.9, 0.6)) * (1 - eio(k(t, 12.3, 0.3)) * 0.85)
        carousel(img, t, a)
    if 9.0 <= t < 12.5:
        pop_in(img, P_AUTH, t, 9.04, 540, 1640, t_out=12.3)
        pop_in(img, P_DEST, t, 9.84, 540, 1770, t_out=12.3)
        pop_in(img, P_3X, t, 10.64, 540, 780, t_out=12.3, s=2.0)
    cta(img, t, 12.52, GREEN, extra=(P_3X,))
    headline(img, t, WORDS, BREAKS, AC)
    flashes(img, t, [0.08], RED, 0.5)
    flashes(img, t, [8.6], GREEN, 0.3)
    cues = [0.08, 1.013] + [n[2] for n in NAMES] + [8.32, 10.64]
    sh = math.sin(t * 90) * 14 if t < 0.5 else 0
    return finish(zoom(img, punch(t, cues, 0.03) + 0.05 * (1 - eo(k(t, 0, 0.5))), 540 + sh, 960), t)


def sfx():
    out = light_sfx(DUR, impacts=[0.08], whooshes=[1.0, 8.32] + [n[2] for n in NAMES],
                    pops=[9.04, 9.84, 10.64, 12.55], ticks=[8.6 + 0.1 * i for i in range(5)])
    o2, add = mixer(DUR)
    add(0.08, bleep(0.25, 220), 0.25)
    return out + o2 * 0.5


if __name__ == '__main__':
    run('stop', render, sfx, VO, DUR)

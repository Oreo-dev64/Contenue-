"""Video 85 (~12.2 s): 'ÉTEINS LA LUMIÈRE.' Pitch-black stock room; a flashlight circle searches, then lands on
each authentic piece as it is named (Aeroswift, Tokyo, Berlin, ensemble Running Division) and leaves a name tag.
On 'l'authentique' the lights snap on: the four pieces glow, AUTHENTIQUE / DÉSTOCKAGE pills, Discord CTA."""
from kit24 import *

NAME = 'torche'
DUR = 12.2
WS = words(NAME)
T_LOOK = at(WS, 'REGARDE')
T_ITEMS = [at(WS, 'AEROSWIFT.'), at(WS, 'TOKYO.'), at(WS, 'BERLIN.'), at(WS, "L'ENSEMBLE")]
T_ON = at(WS, "L'AUTHENTIQUE,") - 0.12
T_DEST = at(WS, 'DÉSTOCKAGE.')
T_CTA = at(WS, 'DISCORD') - 0.1
BREAKS = [0.0, T_LOOK, T_ITEMS[0], T_ON - 0.3, T_CTA]
ACC = {'LUMIÈRE.': GOLD, 'STOCK.': GOLD, "L'AUTHENTIQUE,": GREEN, 'DÉSTOCKAGE.': GREEN, 'DISCORD': GREEN, 'BIO.': GREEN}
HL = [(a, w) for a, w in WS if a < T_ITEMS[0] - 0.05 or a >= T_ON - 0.3]

# grid of pieces: (key, centre x, centre y, height)
SPOTS = [('aero', 290, 720, 520), ('tokyo', 790, 720, 520), ('berlin', 290, 1290, 520), ('rd', 790, 1290, 520)]
LABELS = ['AEROSWIFT', 'TOKYO', 'BERLIN', 'RUNNING DIVISION']
R = 300


@functools.lru_cache(None)
def piece(i, lit):
    key, _, _, h = SPOTS[i]
    col = GREEN if lit else None
    if key == 'rd':
        top = flat('rd_top', int(h * 0.55), col, 0.45)
        pants = flat('rd_pants', int(h * 0.8), col, 0.45)
        out = Image.new('RGBA', (max(top.width, pants.width) + 60, top.height + pants.height - 140), (0, 0, 0, 0))
        out.alpha_composite(pants, ((out.width - pants.width) // 2 + 40, top.height - 140))
        out.alpha_composite(top, ((out.width - top.width) // 2 - 40, 0))
        return out
    return flat(key, h, col, 0.45)


TAGS = [pill(l, 40, WHITE, INK) for l in LABELS]
TAGS_G = [pill(l, 40, GREEN, INK, check=True) for l in LABELS]
P_AUTH = pill('AUTHENTIQUE', 70, GREEN, INK, check=True)
P_DEST = pill('DÉSTOCKAGE', 70, WHITE, INK, check=True)


@functools.lru_cache(None)
def hole():
    """Darkness mask cut-out: 0 at the centre (lit), 255 outside, soft edge."""
    s = 2 * R + 160
    y, x = np.mgrid[0:s, 0:s]
    d = np.hypot(x - s / 2, y - s / 2) / R
    a = np.clip((d - 0.72) / 0.42, 0, 1) ** 1.3
    return Image.fromarray((a * 255).astype(np.uint8)), s


def torch_pos(t):
    if t < T_ITEMS[0] - 0.25:
        # searching wobble across the room
        return 540 + 330 * math.sin(t * 1.9), 1080 + 380 * math.sin(t * 1.3 + 0.8)
    for j in range(3, -1, -1):
        if t >= T_ITEMS[j] - 0.25:
            _, x1, y1, _ = SPOTS[j]
            if j == 0:
                ts = T_ITEMS[0] - 0.25
                x0, y0 = 540 + 330 * math.sin(ts * 1.9), 1080 + 380 * math.sin(ts * 1.3 + 0.8)
            else:
                _, x0, y0, _ = SPOTS[j - 1]
            p = eio(k(t, T_ITEMS[j] - 0.25, 0.35))
            jit = 6 * math.sin(t * 7)
            return x0 + (x1 - x0) * p + jit, y0 + (y1 - y0) * p + jit * 0.6
    return 540, 1080


def render(t):
    on = eo(k(t, T_ON, 0.18))
    img = stage2(t, GREEN, 0.7) if on > 0 else dark_bg(t)
    lit = on > 0
    for i, (key, cx, cy, h) in enumerate(SPOTS):
        sc = 1.0 + (0.04 * math.sin(t * 2 + i) if lit else 0)
        paste(img, piece(i, lit), cx, cy, sc, 1)
    if on < 1:
        hm, s = hole()
        tx, ty = torch_pos(t)
        flick = 1.0 if t > 0.35 else (0.0 if int(t * 20) % 3 == 0 else 1.0)  # torch flickers on
        m = Image.new('L', (W, H), 250)
        if flick: m.paste(ImageChops.darker(m.crop((int(tx - s / 2), int(ty - s / 2), int(tx + s / 2), int(ty + s / 2))), hm),
                          (int(tx - s / 2), int(ty - s / 2)))
        m = m.point(lambda v: int(v * (1 - on)))
        dark = Image.new('RGBA', (W, H), (4, 4, 6, 255)); dark.putalpha(m)
        img.alpha_composite(dark)
        if flick:  # warm beam tint
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            d.ellipse([tx - R * 0.9, ty - R * 0.9, tx + R * 0.9, ty + R * 0.9], fill=(255, 230, 170, int(46 * (1 - on))))
            img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(40)))
    for i, (key, cx, cy, h) in enumerate(SPOTS):
        if t >= T_ITEMS[i] + 0.1:
            tag = TAGS_G[i] if lit else TAGS[i]
            pop_in(img, tag, t, T_ITEMS[i] + 0.1, cx, cy + h / 2 + 10, s=1.8)
    if lit:
        flash(img, max(0, 0.8 * (1 - (t - T_ON) / 0.25)))
        pop_in(img, P_AUTH, t, T_ON + 0.1, 540, 1700, s=1.8, t_out=T_CTA)
        pop_in(img, P_DEST, t, T_DEST, 540, 1820, s=1.8, t_out=T_CTA)
    headline(img, t, HL, BREAKS, ACC, y_top=300)
    cta(img, t, T_CTA, GREEN, y=1720)
    return finish(zoom(img, punch(t, [T_LOOK] + T_ITEMS + [T_ON, T_CTA], 0.03)), t)


def sfx():
    return light_sfx(DUR, impacts=[T_ON], whooshes=T_ITEMS + [T_CTA], ticks=[0.05, 0.2, 0.32], pops=[T_DEST])


if __name__ == '__main__':
    run(NAME, render, sfx, vo24(NAME), DUR)

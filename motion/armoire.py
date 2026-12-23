"""Video 94 (~10.9 s): 'TON ARMOIRE RUNNING EST VIDE ?' An open wardrobe with empty swaying hangers; 'on la
remplit': the inside light turns on and each authentic piece slides onto a hanger as it is named (Aeroswift, Tokyo,
Berlin, ensemble Running Division). 'Que de l'authentique': the wardrobe glows green, pulls back, pills, CTA."""
from kit24 import *
from dark import radial_glow as _rg


@functools.lru_cache(None)
def rglow(col, a):
    return _rg(540, FY0 + 40, 520, 380, col, a)

NAME = 'armoire'
DUR = 10.9
WS = words(NAME)
T_ON = at(WS, 'ON')
T_ITEMS = [at(WS, 'AEROSWIFT.'), at(WS, 'TOKYO.'), at(WS, 'BERLIN.'), at(WS, "L'ENSEMBLE")]
T_END = at(WS, 'QUE')
T_DEST = at(WS, 'DÉSTOCKAGE.')
T_CTA = at(WS, 'LE', 9.0) + 0.05
BREAKS = [0.0, T_ON, T_ITEMS[0], T_ITEMS[1], T_ITEMS[2], T_ITEMS[3], T_END, T_CTA - 0.05]
ACC = {'VIDE ?': RED, 'REMPLIT.': GREEN, "L'AUTHENTIQUE,": GREEN, 'DÉSTOCKAGE.': GREEN, 'DISCORD': GREEN,
       'BIO.': GREEN, 'AEROSWIFT.': GREEN, 'TOKYO.': GREEN, 'BERLIN.': GREEN, 'DIVISION.': GREEN}
HL = WS

FX0, FY0, FX1, FY1 = 110, 480, 970, 1720
RAILS = [600, 1150]
SLOTS = [(330, 0), (750, 0), (330, 1), (750, 1)]
KEYS = ['aero', 'tokyo', 'berlin', 'rd']
LABELS = ['AEROSWIFT', 'TOKYO', 'BERLIN', 'RUNNING DIVISION']
IH = 470


@functools.lru_cache(None)
def item(i):
    key = KEYS[i]
    if key == 'rd':
        top = flat('rd_top', int(IH * 0.6), None)
        pants = flat('rd_pants', int(IH * 0.95), None)
        out = Image.new('RGBA', (top.width + pants.width - 160, max(top.height, pants.height)), (0, 0, 0, 0))
        out.alpha_composite(pants, (top.width - 160, 0))
        out.alpha_composite(top, (0, 0))
        return out
    return flat(key, IH, None)


TAGS = [pill(l, 34, GREEN, INK, check=True) for l in LABELS]
P_AUTH = pill('AUTHENTIQUE', 68, GREEN, INK, check=True)
P_DEST = pill('DÉSTOCKAGE', 68, WHITE, INK, check=True)


def hanger(d, x, y, rot, col):
    """Hook on the rail at (x, y), bar below; rot in radians tilts the bar."""
    c, s = math.cos(rot), math.sin(rot)
    def R(px, py): return (x + px * c - py * s, y + px * s + py * c)
    d.arc([x - 16, y - 18, x + 16, y + 14], 180, 40, fill=col, width=7)
    d.line([R(0, 10), R(0, 34)], fill=col, width=7)
    d.line([R(0, 34), R(-120, 84)], fill=col, width=8)
    d.line([R(0, 34), R(120, 84)], fill=col, width=8)
    d.line([R(-120, 84), R(120, 84)], fill=col, width=8)


def closet(t):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    light = eo(k(t, T_ON + 0.25, 0.15)) if t >= T_ON else 0
    flick = 1 if t < T_ON + 0.25 or t > T_ON + 0.5 else (0.3 if int(t * 30) % 2 else 1)
    light *= flick
    green = eo(k(t, T_END, 0.4))
    # doors (open, in perspective)
    d.polygon([(FX0, FY0), (FX0 - 95, FY0 - 50), (FX0 - 95, FY1 + 50), (FX0, FY1)], fill=(34, 31, 29, 255))
    d.polygon([(FX1, FY0), (FX1 + 95, FY0 - 50), (FX1 + 95, FY1 + 50), (FX1, FY1)], fill=(34, 31, 29, 255))
    d.rectangle([FX0 - 18, FY0 - 18, FX1 + 18, FY1 + 18], fill=(44, 40, 37, 255))
    inner = tuple(int(14 + (a - 14) * light) for a in (40, 36, 32))
    inner = tuple(int(c0 + (c1 - c0) * green) for c0, c1 in zip(inner, (16, 46, 28)))
    d.rectangle([FX0, FY0, FX1, FY1], fill=inner + (255,))
    # shelf between rows
    d.rectangle([FX0, RAILS[1] - 80, FX1, RAILS[1] - 62], fill=(52, 47, 43, 255))
    lay2 = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if light > 0:
        g = round(green * 4) / 4
        col = tuple(int(a + (b - a) * g) for a, b in zip((255, 236, 200), GREEN))
        lay2 = rglow(col, int(70 * round(light * 5) / 5))
    lay.alpha_composite(lay2)
    d = ImageDraw.Draw(lay)
    for ry in RAILS:
        d.rounded_rectangle([FX0 + 20, ry - 9, FX1 - 20, ry + 9], 9, fill=(170, 170, 178, 255))
    return lay, d


def render(t):
    img = stage2(t, GREEN if t >= T_END else (70, 64, 56), 0.5)
    lay, d = closet(t)
    for i, (x, row) in enumerate(SLOTS):
        ry = RAILS[row]
        t0 = T_ITEMS[i] - 0.1
        p = eback(k(t, t0, 0.5), 1.3)
        sway = 0.07 * math.sin(t * 2.4 + i) if t < t0 else 0.12 * math.sin((t - t0) * 9) * math.exp(-(t - t0) * 3.5)
        xx = x + 760 * (1 - min(1, p)) if t >= t0 else x
        hanger(d, xx, ry, sway, (200, 200, 208, 255))
        if t >= t0:
            im = item(i)
            paste(lay, im, xx, ry + 60 + im.height / 2 - 70, 1, min(1, p * 2), -math.degrees(sway))
    for i, (x, row) in enumerate(SLOTS):
        if t >= T_ITEMS[i] + 0.1:
            pop_in(lay, TAGS[i], t, T_ITEMS[i] + 0.15, x, RAILS[row] + 470, s=1.8)
    # pull back at the end to make room for pills and CTA
    z = 1 - 0.2 * eio(k(t, T_END, 0.5))
    if z < 1:
        sm = lay.resize((int(W * z), int(H * z)), Image.BILINEAR)
        img.alpha_composite(sm, (int(540 * (1 - z)), int(560 * (1 - z))))
    else:
        img.alpha_composite(lay)
    if t >= T_END: flash(img, 0.2 * (1 - k(t, T_END, 0.2)), GREEN)
    pop_in(img, P_AUTH, t, at(WS, "L'AUTHENTIQUE,") - 0.05, 540, 1560, rot=-3, s=1.8, t_out=T_CTA - 0.15)
    pop_in(img, P_DEST, t, T_DEST - 0.05, 540, 1690, rot=2, s=1.8, t_out=T_CTA - 0.15)
    headline(img, t, HL, BREAKS, ACC, y_top=300)
    cta(img, t, T_CTA, GREEN, y=1660)
    cues = [T_ON + 0.25] + T_ITEMS + [T_END, T_DEST, T_CTA]
    return finish(zoom(img, punch(t, cues, 0.022)), t)


def sfx():
    return light_sfx(DUR, impacts=[T_END], whooshes=[x - 0.1 for x in T_ITEMS] + [T_CTA],
                     ticks=[T_ON + 0.25, T_ON + 0.33], pops=[x + 0.15 for x in T_ITEMS] + [T_DEST])


if __name__ == '__main__':
    run(NAME, render, sfx, vo24(NAME), DUR)

"""Video 90 (~7.6 s): a three-line manifesto in kinetic type. 'PAS DE 1:1.' / 'PAS DE FLOCO.' / 'PAS DE PRIX PLEIN
POT.' each slam in over dim, blurred product silhouettes, get a red strike and drop away. Then 'JUSTE DU NIKE
AUTHENTIQUE, EN DÉSTOCKAGE.' in green with the Running Division set rising in, DÉSTOCKAGE pill, CTA."""
from kit24 import *

NAME = 'manifeste'
DUR = 7.6
WS = words(NAME)
T_LINES = [0.0, at(WS, 'PAS', 1.0), at(WS, 'PAS', 2.0)]
T_JUSTE = at(WS, 'JUSTE')
T_AUTH = at(WS, 'AUTHENTIQUE,')
T_DEST = at(WS, 'DÉSTOCKAGE.')
T_CTA = at(WS, 'DISCORD') - 0.12
BIG = ['1:1', 'FLOCO', 'PLEIN POT']
SMALL = ['PAS DE', 'PAS DE', 'PAS DE PRIX']
HL = [(a, w) for a, w in WS if a >= T_JUSTE - 0.05]
BREAKS = [T_JUSTE - 0.05, T_CTA]
ACC = {'NIKE': GREEN, 'AUTHENTIQUE,': GREEN, 'DÉSTOCKAGE.': GREEN, 'DISCORD': GREEN, 'BIO.': GREEN}
TY = 900


@functools.lru_cache(None)
def line_img(i):
    sm = text(SMALL[i], 96, (200, 200, 210))
    bg = glow_text(BIG[i], 230 if len(BIG[i]) < 6 else 170, WHITE)
    w = max(sm.width, bg.width)
    out = Image.new('RGBA', (w, sm.height + bg.height - 10), (0, 0, 0, 0))
    out.alpha_composite(sm, ((w - sm.width) // 2, 0))
    out.alpha_composite(bg, ((w - bg.width) // 2, sm.height - 30))
    return out, sm.height - 30 + bg.height / 2, bg.width - 60


@functools.lru_cache(None)
def ghost(key, h):
    im = flat(key, h, None)
    rgb = Image.eval(im.convert('RGB'), lambda v: int(v * 0.35))
    rgb.putalpha(im.getchannel('A').point(lambda v: int(v * 0.3)))
    return rgb.filter(ImageFilter.GaussianBlur(10))


@functools.lru_cache(None)
def hero():
    top = flat('rd_top', 420, GREEN, 0.5)
    pants = flat('rd_pants', 640, GREEN, 0.5)
    out = Image.new('RGBA', (top.width + pants.width - 120, max(top.height, pants.height)), (0, 0, 0, 0))
    out.alpha_composite(top, (0, 70))
    out.alpha_composite(pants, (top.width - 120, 0))
    return out


P_DEST = pill('DÉSTOCKAGE', 70, WHITE, INK, check=True)
GHOSTS = [('aero', 180, 620, 700), ('tokyo', 900, 1240, 640), ('berlin', 820, 520, 560), ('zab', 220, 1380, 420)]


def render(t):
    end = t >= T_JUSTE - 0.1
    img = stage2(t, GREEN if end else (90, 28, 32), 0.55 if end else 0.4)
    # ghosts drift behind the statements, fade at the turn
    ga = 1 - eio(k(t, T_JUSTE - 0.2, 0.4))
    if ga > 0:
        for j, (key, x, y, h) in enumerate(GHOSTS):
            paste(img, ghost(key, h), x + 25 * math.sin(t * 0.7 + j), y - 30 * t, 1, ga)
    # statements
    for i, t0 in enumerate(T_LINES):
        t1 = T_LINES[i + 1] if i < 2 else T_JUSTE
        if not (t0 <= t < t1 + 0.05): continue
        im, cy_off, sw = line_img(i)
        p = k(t, t0, 0.22)
        sc = 1.35 - 0.35 * eo(p)
        drop = eio(k(t, t1 - 0.28, 0.3))
        y = TY + 600 * drop ** 1.6
        paste(img, im, 540, y, sc * (1 - 0.15 * drop), min(1, p * 3) * (1 - drop), rot=8 * drop * (1 if i % 2 else -1))
        if drop < 0.5:
            sp = k(t, t1 - 0.62, 0.22)
            if sp > 0:
                strike(img, 540, y - im.height / 2 + cy_off, sw, sp, RED, 22)
        if t0 <= t < t0 + 0.12: flash(img, 0.18 * (1 - (t - t0) / 0.12), WHITE)
    # hero
    if end:
        q = eback(k(t, T_JUSTE, 0.55), 1.3)
        paste(img, hero(), 540, 1010 + 260 * (1 - min(1, q)), 0.85 + 0.15 * min(1, q), min(1, q * 2))
        pop_in(img, P_DEST, t, T_DEST - 0.05, 540, 1470, rot=-3, s=1.8, t_out=T_CTA - 0.1)
    headline(img, t, HL, BREAKS, ACC, y_top=320)
    cta(img, t, T_CTA, GREEN, y=1560)
    cues = T_LINES + [T_JUSTE, T_DEST, T_CTA]
    return finish(zoom(img, punch(t, cues, 0.03)), t)


def sfx():
    strikes = [(T_LINES[i + 1] if i < 2 else T_JUSTE) - 0.62 for i in range(3)]
    return light_sfx(DUR, impacts=T_LINES + [T_JUSTE], whooshes=[T_CTA], ticks=strikes, pops=[T_DEST])


if __name__ == '__main__':
    run(NAME, render, sfx, vo24(NAME), DUR)

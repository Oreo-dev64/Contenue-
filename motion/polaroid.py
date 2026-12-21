"""Video 97 (~9.6 s): 'CLIC.' Each 'clic' fires a camera flash and an instant photo drops onto the dark table and
develops (Aeroswift, Tokyo, Berlin). 'Trois pièces, toutes authentiques': green check stickers on the three photos,
AUTHENTIQUE / DÉSTOCKAGE pills, Discord CTA."""
from kit24 import *

NAME = 'polaroid'
DUR = 9.6
WS = words(NAME)
T_CLIC = [0.0, at(WS, 'CLIC.', 1.5), at(WS, 'CLIC.', 3.0)]
T_ALL = at(WS, 'TROIS')
T_AUTH = at(WS, 'AUTHENTIQUES,')
T_DEST = at(WS, 'DÉSTOCKAGE.')
T_CTA = at(WS, 'DISCORD') - 0.12
BREAKS = [0.0, T_CLIC[1], T_CLIC[2], T_ALL, T_AUTH, T_CTA - 0.05]
ACC = {'CLIC.': GOLD, "L'AEROSWIFT.": GREEN, 'TOKYO.': GREEN, 'BERLIN.': GREEN, 'AUTHENTIQUES,': GREEN,
       'DÉSTOCKAGE.': GREEN, 'DISCORD': GREEN, 'BIO.': GREEN}
HL = WS
KEYS = ['aero', 'tokyo', 'berlin']
POS = [(300, 850, -8), (785, 890, 7), (540, 1250, -3)]
PW, PH = 460, 580
PHOTO = (24, 24, 420, 470)  # x0, y0, w, h


@functools.lru_cache(None)
def frame():
    im = Image.new('RGBA', (PW, PH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, PW - 1, PH - 1], 10, fill=(240, 238, 232, 255))
    return im


@functools.lru_cache(None)
def photo(i, dev):
    """dev 0..10: development level."""
    x0, y0, w, h = PHOTO
    im = frame().copy()
    f = dev / 10
    bg = tuple(int(a + (b - a) * f) for a, b in zip((70, 66, 60), (20, 20, 24)))
    ph = Image.new('RGBA', (w, h), bg + (255,))
    g = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    gl = radial_glow_small(w, h)
    ph.alpha_composite(gl)
    p = cut(KEYS[i])
    sc = min((w - 50) / p.width, (h - 40) / p.height)
    p = p.resize((round(p.width * sc), round(p.height * sc)), Image.LANCZOS)
    p.putalpha(p.getchannel('A').point(lambda v: int(v * f)))
    ph.alpha_composite(p, ((w - p.width) // 2, (h - p.height) // 2))
    im.alpha_composite(ph, (x0, y0))
    d = ImageDraw.Draw(im)
    d.text((PW / 2, y0 + h + 44), NAMES[KEYS[i]], font=font(40, 'InterDisplay-Black'), fill=(30, 30, 34), anchor='mm')
    return im


@functools.lru_cache(None)
def radial_glow_small(w, h):
    y, x = np.mgrid[0:h, 0:w]
    d = np.hypot((x - w / 2) / (w * 0.6), (y - h * 0.4) / (h * 0.6))
    a = (np.clip(1 - d, 0, 1) ** 2 * 60).astype(np.uint8)
    im = Image.new('RGBA', (w, h), (255, 255, 255, 255)); im.putalpha(Image.fromarray(a))
    return im


@functools.lru_cache(None)
def sticker():
    s = 130
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([4, 4, s - 5, s - 5], fill=GREEN + (255,), outline=(255, 255, 255, 255), width=6)
    d.line([(36, 68), (56, 88), (96, 44)], fill=INK + (255,), width=14)
    return im


P_AUTH = pill('AUTHENTIQUE', 68, GREEN, INK, check=True)
P_DEST = pill('DÉSTOCKAGE', 68, WHITE, INK, check=True)


def shutter(img, t, t0):
    """Viewfinder corners closing in just before each clic."""
    p = k(t, t0 - 0.35, 0.35)
    if p <= 0 or t > t0 + 0.05: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    m = 160 * (1 - eo(p))
    x0, y0, x1, y1 = 80 + m, 470 + m, 1000 - m, 1620 - m
    L = 90
    for (x, y, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        d.line([(x, y), (x + sx * L, y)], fill=(255, 255, 255, 200), width=8)
        d.line([(x, y), (x, y + sy * L)], fill=(255, 255, 255, 200), width=8)
    img.alpha_composite(lay)


def render(t):
    green = t >= T_ALL
    img = stage2(t, GREEN if green else (80, 80, 92), 0.5)
    for i in range(3):
        t0 = T_CLIC[i]
        if i > 0: shutter(img, t, t0)
        if t < t0 + 0.08: continue
        p = eo(k(t, t0 + 0.08, 0.45))
        dev = int(10 * eo(k(t, t0 + 0.3, 1.0)))
        x, y, r = POS[i]
        paste(img, photo(i, dev), x, y - 260 * (1 - p), 1.25 - 0.25 * p, min(1, p * 3), r + 14 * (1 - p))
        if green:
            pop_in(img, sticker(), t, T_ALL + 0.12 * i, x + PW / 2 - 50, y - PH / 2 + 40, s=2.0)
    for c in T_CLIC:
        if c <= t < c + 0.22: flash(img, 0.85 * (1 - (t - c) / 0.22), WHITE)
    if green and t < T_ALL + 0.2: flash(img, 0.2 * (1 - k(t, T_ALL, 0.2)), GREEN)
    pop_in(img, P_AUTH, t, T_AUTH - 0.05, 540, 1660, rot=-3, s=1.8, t_out=T_CTA - 0.15)
    pop_in(img, P_DEST, t, T_DEST - 0.05, 540, 1790, rot=2, s=1.8, t_out=T_CTA - 0.15)
    headline(img, t, HL, BREAKS, ACC, y_top=300)
    cta(img, t, T_CTA, GREEN, y=1730)
    cues = T_CLIC + [T_ALL, T_DEST, T_CTA]
    return finish(zoom(img, punch(t, cues, 0.03)), t)


def sfx():
    return light_sfx(DUR, impacts=T_CLIC, whooshes=[c + 0.08 for c in T_CLIC] + [T_CTA],
                     pops=[T_ALL, T_ALL + 0.12, T_ALL + 0.24, T_DEST])


if __name__ == '__main__':
    run(NAME, render, sfx, vo24(NAME), DUR)

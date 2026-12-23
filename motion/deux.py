"""Video 65 (~14 s): 'DEUX MECS, LE MÊME ENSEMBLE NIKE TOKYO.' - split screen: the same Tokyo jacket on both
sides. Left: 250 € sur Vinted (red). Right: via the supplier, ÷3, authentique (green). '=' between them, then
'LEQUEL DES DEUX EST LE GROS FLOCO ?' -> GROS FLOCO stamp lands on the left. Discord en bio."""
from kit20 import *
from dark import BASE, radial_glow
from vo20 import DEUX as WORDS

DUR = 13.95
L_X, R_X = 290, 790
VL = rimlit(Image.open(os.path.join(TOKYO, 'veste_cut.png')).convert('RGBA'), 420, RED)
VR = rimlit(Image.open(os.path.join(TOKYO, 'veste_cut.png')).convert('RGBA'), 420, GREEN)
VN = rimlit(Image.open(os.path.join(TOKYO, 'veste_cut.png')).convert('RGBA'), 420, WHITE)
BREAKS = [0.16, 3.02, 5.68, 8.6, 10.4, 12.853]
AC = {'MECS,': WHITE, 'TOKYO.': GOLD, 'PREMIER': RED, '250': RED, 'BALLES': RED, 'VINTED.': RED, 'DEUXIÈME': GREEN,
      'FOURNISSEUR :': GREEN, 'TROIS': GREEN, 'FOIS': GREEN, 'MOINS': GREEN, 'CHER.': GREEN, 'MÊME': GOLD,
      'ENSEMBLE,': GOLD, 'AUTHENTIQUE.': GREEN, 'GROS': RED, 'FLOCO ?': RED, 'DISCORD': GREEN, 'BIO.': GREEN}
M1 = pill('MEC 1', 46, WHITE, INK)
M2 = pill('MEC 2', 46, WHITE, INK)
T250 = pill('250 €', 70, RED, WHITE)
P_VIN = pill('VINTED', 44, RED, WHITE)
P_FOUR = pill('FOURNISSEUR', 44, GREEN, INK)
DIV3 = glow_num('÷3', 170, GREEN)
EQ = glow_num('=', 170, GOLD)
P_AUTH = pill('AUTHENTIQUE', 40, GREEN, INK, check=True)
ST = stamp('GROS FLOCO', 88, RED)
GL = {c: radial_glow(L_X, 1150, 330, 600, c, 90) for c in (RED,)}
GR = {c: radial_glow(R_X, 1150, 330, 600, c, 90) for c in (GREEN,)}


def side_light(img, t, x, col, t0):
    if t < t0: return
    a = eo(k(t, t0, 0.4))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(3):
        d.polygon([(x - 40, 520), (x + 40, 520), (x + 260, 1760), (x - 260, 1760)], fill=col + (int(26 * a),))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(30)))
    g = (GL if x < 540 else GR)[col]
    img.alpha_composite(g if a > 0.99 else _fade(g, a))


def _fade(im, a):
    im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * a))); return im


def render(t):
    img = stage2(t, GOLD, 0.35)
    side_light(img, t, L_X, RED, 3.02)
    side_light(img, t, R_X, GREEN, 5.68)
    # divider
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    p = eo(k(t, 0.1, 0.6))
    d.line([(540, 1100 - 560 * p), (540, 1100 + 640 * p)], fill=(255, 255, 255, 120), width=4)
    img.alpha_composite(lay)
    # two jackets
    for x, t0, lit_t, lit, neutral in ((L_X, 0.16, 3.02, VL, VN), (R_X, 0.32, 5.68, VR, VN)):
        pp = eback(k(t, t0, 0.45), 1.3)
        bob = math.sin(t * 2 + x) * 6
        prod = lit if t >= lit_t else neutral
        sc = (0.88 + 0.12 * pp) * (1 + 0.05 * eback(k(t, lit_t, 0.3), 2) * (1 - k(t, lit_t + 0.3, 0.3)))
        if x == L_X and t >= 12.16: sc *= 1 - 0.06 * eo(k(t, 12.16, 0.2))
        place_product(img, prod, x, 1330 + bob, sc, min(1, pp))
    pop_in(img, M1, t, 0.4, L_X, 760)
    pop_in(img, M2, t, 0.55, R_X, 760)
    # left: Vinted 250
    pop_in(img, P_VIN, t, 3.1, L_X, 1440)
    pop_in(img, T250, t, 3.92, L_X, 1580, s=2.0)
    # right: supplier ÷3
    pop_in(img, P_FOUR, t, 6.6, R_X, 1440)
    pop_in(img, DIV3, t, 7.547, R_X, 1600, rot=-8, s=2.2)
    if t >= 9.52: pop_in(img, P_AUTH, t, 9.52, R_X, 1740)
    # same set '='
    pop_in(img, EQ, t, 8.6, 540, 1080, t_out=10.3, s=2.0)
    # question: who is the floco? arrow bounces between sides, stamp on the left
    if 10.4 <= t < 12.16:
        ph = (t - 10.4) * 3.2
        x = 540 + math.sin(ph) * 250
        d = ImageDraw.Draw(img)
        d.polygon([(x - 34, 640), (x + 34, 640), (x, 700)], fill=GOLD + (255,))
    if t >= 12.16:
        q = eback(k(t, 12.16, 0.3), 2.4)
        paste(img, ST, L_X, 1180, (1.6 - 0.6 * min(1, q)), min(1, q * 2), rot=12)
    cta(img, t, 12.853, GREEN, y=1860)
    headline(img, t, WORDS, BREAKS, AC)
    flashes(img, t, [3.92, 7.547, 12.16], WHITE, 0.25)
    cues = [0.0, 3.92, 7.547, 12.16]
    return finish(zoom(img, punch(t, cues, 0.035) + 0.05 * (1 - eo(k(t, 0, 0.5)))), t)


def sfx():
    return light_sfx(DUR, impacts=[0.0, 12.16], whooshes=[3.02, 5.68], ticks=[0.4, 0.55],
                     pops=[3.92, 7.547, 8.6, 9.52, 12.9])


if __name__ == '__main__':
    run('deux', render, sfx, vo('deux'), DUR)

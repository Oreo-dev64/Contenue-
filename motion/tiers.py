"""Video 75 (~13.4 s): 'SUR 250 BALLES, TU SAIS COMBIEN T'EN PAIES POUR RIEN ?!' - a giant 250 € inside a rotating
HUD ring, the Berlin on its Vinted tag, ÷3 chez mon fournisseur, then the ring becomes a donut chart: one third green
(mon fournisseur), two thirds sweep red - 'CADEAU AU REVENDEUR'. GROS FLOCO stamp, Discord en bio."""
from kit20 import *
from vo21 import TIERS as WORDS

DUR = 13.4
VO = os.path.join(SCR, 'dl_vo21', 'tiers.mp3')
BREAKS = [0.272, 1.68, 3.84, 6.24, 8.56, 9.733, 10.96, 12.28]
AC = {'250': RED, 'BALLES,': RED, 'COMBIEN': RED, 'POUR': RED, 'RIEN ?!': RED, 'BERLIN :': GOLD, 'VINTED.': RED,
      'FOURNISSEUR,': GREEN, 'TROIS': GREEN, 'FOIS': GREEN, 'MOINS': GREEN, 'CHER.': GREEN, 'DEUX': RED,
      'TIERS...': RED, 'CADEAU': RED, 'REVENDEUR.': RED, 'GROS': RED, 'FLOCO.': RED, 'DISCORD': GREEN, 'BIO.': GREEN}
N250 = glow_num('250 €', 250, RED)
N250S = glow_num('250 €', 150, WHITE)
BER = product('BERLIN', 640, RED)
TAG = pill('250 € SUR VINTED', 62, RED, WHITE)
DIV3 = glow_num('÷3', 280, GREEN)
P_FOUR = pill('1/3  MON FOURNISSEUR', 48, GREEN, INK)
P_CAD = pill('2/3  CADEAU AU REVENDEUR', 48, RED, WHITE)
ST = stamp('GROS FLOCO', 110, RED)
P_AUTH = pill('AUTHENTIQUE', 52, GREEN, INK, check=True)
P_3X = pill('3X MOINS CHER', 60, GREEN, INK)
CX, CY, R = 540, 1150, 330


def hud_ring(img, t, a, col=RED):
    """Rotating dashed HUD rings around the centre."""
    if a <= 0: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for r, n, sp, w in ((R + 40, 48, 20, 6), (R - 10, 24, -35, 10), (R + 80, 90, 8, 3)):
        rot = t * sp
        for i in range(n):
            a0 = rot + i * 360 / n
            d.arc([CX - r, CY - r, CX + r, CY + r], a0, a0 + 360 / n * 0.55, fill=col + (int(200 * a),), width=w)
    g = lay.filter(ImageFilter.GaussianBlur(10)); img.alpha_composite(g); img.alpha_composite(lay)


def donut(img, t):
    p_in = eo(k(t, 8.56, 0.4))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    bb = [CX - R, CY - R, CX + R, CY + R]
    d.arc(bb, 0, 360, fill=(255, 255, 255, int(40 * p_in)), width=110)
    g1 = eo(k(t, 8.8, 0.45))          # green third
    if g1 > 0: d.arc(bb, -90, -90 + 120 * g1, fill=GREEN + (255,), width=110)
    r1 = eio(k(t, 9.04, 0.7))         # red two thirds
    if r1 > 0:
        pulse = 1 + 0.25 * math.sin(t * 10) if t > 9.9 else 1
        d.arc(bb, 30, 30 + 240 * r1, fill=tuple(min(255, int(c * pulse)) for c in RED) + (255,), width=110)
    # gaps between segments
    for ang in (-90, 30):
        a = math.radians(ang)
        d.line([(CX + (R - 58) * math.cos(a), CY + (R - 58) * math.sin(a)), (CX + (R + 58) * math.cos(a), CY + (R + 58) * math.sin(a))],
               fill=(4, 4, 6, 255), width=10)
    g = lay.filter(ImageFilter.GaussianBlur(22))
    img.alpha_composite(g); img.alpha_composite(lay)
    paste(img, N250S, CX, CY, 0.9 + 0.1 * p_in, p_in)


def render(t):
    col = GREEN if 6.24 <= t < 8.56 else RED
    img = stage2(t, col, 0.6 if t >= 8.56 else 0.8)
    # hook: giant 250 € in HUD rings
    if t < 3.9:
        out = eio(k(t, 3.6, 0.3))
        hud_ring(img, t, eo(k(t, 0.2, 0.5)) * (1 - out))
        p = eback(k(t, 0.4, 0.35), 2.0)
        sc = (1.6 - 0.6 * min(1, p)) * (1 + 0.03 * math.sin(t * 9)) * (1 + 0.5 * out)
        paste(img, N250, CX, CY, sc, min(1, p * 2) * (1 - out))
        if t >= 2.88:                  # 'pour rien' : the number shakes
            paste(img, N250, CX + math.sin(t * 80) * 8, CY, sc, 0.0)
    # Berlin + tag
    if 3.84 <= t < 8.7:
        p = eback(k(t, 3.84, 0.45), 1.3)
        mv = eio(k(t, 6.24, 0.45)); out = eio(k(t, 8.3, 0.3))
        place_product(img, BER, CX - 230 * mv, 1560 - 120 * mv, (0.85 + 0.15 * min(1, p)) * (1 - 0.35 * mv), min(1, p) * (1 - out))
        pop_in(img, TAG, t, 4.72, CX - 230 * mv, 1680 - 260 * mv, 1 - 0.3 * mv, t_out=8.3)
        if t >= 6.24:
            pop_in(img, DIV3, t, 7.44, 780, 1050, t_out=8.3, rot=-8, s=2.2)
            pop_in(img, P_AUTH, t, 7.0, 780, 1320, t_out=8.3)
    # donut chart
    if t >= 8.56 and t < 12.4:
        out = eio(k(t, 12.1, 0.3))
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        donut(lay, t)
        paste(img, lay, 540, 960, 1 - 0.3 * out, 1 - out)
        pop_in(img, P_FOUR, t, 8.9, 540, 700, t_out=12.1)
        pop_in(img, P_CAD, t, 9.92, 540, 1600, t_out=12.1, s=2.0)
        if t >= 10.96:
            q = eback(k(t, 11.4, 0.3), 2.4)
            if t >= 11.4: paste(img, ST, 600, 1320, 1.6 - 0.6 * min(1, q), min(1, q * 2) * (1 - out), rot=-10)
    cta(img, t, 12.28, GREEN, extra=(P_3X, P_AUTH))
    headline(img, t, WORDS, BREAKS, AC)
    flashes(img, t, [0.4, 9.04], RED, 0.35)
    flashes(img, t, [7.44], GREEN, 0.3)
    cues = [0.4, 2.88, 3.84, 7.44, 9.04, 11.4]
    shake = math.sin(t * 70) * 8 if 2.88 <= t < 3.2 else 0
    return finish(zoom(img, punch(t, cues, 0.035) + 0.06 * (1 - eo(k(t, 0, 0.5))), 540 + shake, 960), t)


def sfx():
    return light_sfx(DUR, impacts=[0.4, 9.04, 11.4], whooshes=[3.84, 6.24, 8.56],
                     pops=[4.72, 7.0, 7.44, 8.9, 9.92, 12.3], ticks=[2.88, 2.95, 3.02])


if __name__ == '__main__':
    run('tiers', render, sfx, VO, DUR)

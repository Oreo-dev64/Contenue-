"""Video 69 (~17.7 s): 'VINTED CONTRE MON FOURNISSEUR !' - a fighting-game screen with two health bars.
Round 1 'le prix': Vinted plein pot (Berlin 250 €) vs fournisseur 3x moins cher -> K.O., Vinted bar halves.
Round 2 'le stock': Vinted une pièce vs fournisseur des cartons entiers (warehouse footage) -> K.O.
VICTOIRE for the supplier, Discord en bio."""
from kit20 import *
from vo20 import VS as WORDS

DUR = 17.7
CLIP = Clip('v4.mp4')
BREAKS = [0.144, 2.4, 4.16, 5.76, 8.0, 8.96, 10.76, 12.48, 14.96, 15.813, 16.52]
AC = {'VINTED': RED, 'FOURNISSEUR !': GREEN, 'ROUND': GOLD, 'UN :': GOLD, 'DEUX :': GOLD, 'VINTED :': RED,
      'PLEIN': RED, 'POT.': RED, 'FOURNISSEUR :': GREEN, 'TROIS': GREEN, 'FOIS': GREEN, 'MOINS': GREEN, 'CHER.': GREEN,
      'K.O. !': GOLD, 'PIÈCE.': RED, 'CARTONS': GREEN, 'ENTIERS.': GREEN, 'VICTOIRE.': GOLD, 'DISCORD': GREEN, 'BIO.': GREEN}
VS = glow_num('VS', 300, GOLD)
KO = stamp('K.O.', 200, GOLD)
WIN = stamp('VICTOIRE', 130, GOLD)
R1 = glow_text('ROUND 1', 120, GOLD)
R2 = glow_text('ROUND 2', 120, GOLD)
N_V = glow_text('VINTED', 92, RED)
N_F = glow_text('FOURNISSEUR', 92, GREEN)
BER = product('BERLIN', 560, RED)
ZAB = product('ZABUZA', 420, RED)
T_PP = pill('PLEIN POT', 64, RED, WHITE)
P_3X = pill('3X MOINS CHER', 64, GREEN, INK)
DIV3 = glow_num('÷3', 260, GREEN)
P_1 = pill('1 PIÈCE', 64, RED, WHITE)
P_C = pill('DES CARTONS ENTIERS', 56, GREEN, INK)
P_AUTH = pill('AUTHENTIQUE', 56, GREEN, INK, check=True)


def hp_bars(img, t):
    if t < 0.6: return
    a = eo(k(t, 0.6, 0.4))
    v = 1 - 0.5 * eo(k(t, 8.0, 0.5)) - 0.5 * eo(k(t, 14.96, 0.5))
    f = 1.0 - 0.06 * eo(k(t, 4.4, 0.3)) - 0.04 * eo(k(t, 10.9, 0.3))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    y = 520
    for x0, x1, val, col, left in ((60, 500, v, RED, True), (580, 1020, f, GREEN, False)):
        d.rounded_rectangle([x0, y, x1, y + 44], 14, fill=(40, 40, 46, int(230 * a)), outline=(255, 255, 255, int(120 * a)), width=3)
        w = (x1 - x0 - 8) * max(0, val)
        if w > 2:
            if left: d.rounded_rectangle([x1 - 4 - w, y + 4, x1 - 4, y + 40], 10, fill=col + (int(255 * a),))
            else: d.rounded_rectangle([x0 + 4, y + 4, x0 + 4 + w, y + 40], 10, fill=col + (int(255 * a),))
    d.text((60, y + 64), 'VINTED', font=font(40), fill=RED + (int(255 * a),))
    d.text((1020, y + 64), 'FOURNISSEUR', font=font(40), fill=GREEN + (int(255 * a),), anchor='ra')
    g = lay.filter(ImageFilter.GaussianBlur(10)); img.alpha_composite(g); img.alpha_composite(lay)


def banner(img, t, im, t0, d=1.4):
    if not (t0 <= t < t0 + d): return
    p = eo(k(t, t0, 0.25)); out = eio(k(t, t0 + d - 0.25, 0.25))
    x = 540 + 1100 * (1 - p) - 1100 * out
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(lay)
    dd.rectangle([0, 1000, W, 1220], fill=(0, 0, 0, int(170 * (1 - out) * p)))
    img.alpha_composite(lay)
    paste(img, im, x, 1110, 1.0, 1.0)


def render(t):
    t_side = (RED if (4.16 <= t < 5.76 or 10.76 <= t < 12.48) else
              GREEN if (5.76 <= t < 8.0 or 12.48 <= t < 14.96) else GOLD)
    img = stage2(t, t_side, 0.7)
    hp_bars(img, t)
    # hook: names + VS
    if t < 2.5:
        out = eio(k(t, 2.2, 0.25))
        slide_in(img, N_V, t, 0.144, 540, 920, frm=(-900, 0)); slide_in(img, N_F, t, 1.16, 540, 1400, frm=(900, 0))
        pop_in(img, VS, t, 0.144, 540, 1160, t_out=2.2, s=2.4)
    banner(img, t, R1, 2.4)
    banner(img, t, R2, 8.96)
    # round 1
    if 4.16 <= t < 5.9:
        out = eio(k(t, 5.6, 0.25))
        p = eback(k(t, 4.16, 0.35), 1.4)
        place_product(img, BER, 540 - 600 * out, 1500, 0.9 + 0.1 * p, min(1, p))
        pop_in(img, T_PP, t, 4.98, 540 - 600 * out, 1640, s=2.0)
    if 5.76 <= t < 8.9:
        pop_in(img, DIV3, t, 6.74, 540, 1050, t_out=7.8, rot=-8, s=2.2)
        pop_in(img, P_3X, t, 7.16, 540, 1330, t_out=7.8)
        pop_in(img, P_AUTH, t, 5.9, 540, 1480, t_out=7.8)
    # round 2
    if 10.76 <= t < 12.6:
        out = eio(k(t, 12.3, 0.25))
        p = eback(k(t, 10.76, 0.35), 1.4)
        place_product(img, ZAB, 540 - 600 * out, 1480, (0.9 + 0.1 * p) * 0.9, min(1, p))
        pop_in(img, P_1, t, 11.627, 540 - 600 * out, 1620, s=2.0)
    if 12.48 <= t < 15.9:
        out = eio(k(t, 15.6, 0.25))
        p = eo(k(t, 12.48, 0.4))
        paste(img, window(CLIP, 1.0 + (t - 12.48), 860, 760, GREEN), 540 + 600 * (1 - p), 1150, 1 - 0.2 * out, p * (1 - out) * (1 - 0.6 * k(t, 14.8, 0.2)))
        pop_in(img, P_C, t, 13.52, 540, 1640, t_out=14.8)
    # K.O.s
    for tk in (8.0, 14.96):
        if tk <= t < tk + 0.95:
            q = eback(k(t, tk, 0.25), 2.6); out = eio(k(t, tk + 0.75, 0.2))
            paste(img, KO, 540, 1150, 1.8 - 0.8 * min(1, q), min(1, q * 2) * (1 - out), rot=-8)
    # victory
    if 15.813 <= t:
        q = eback(k(t, 15.813, 0.3), 2.2); out = eio(k(t, 16.45, 0.2))
        paste(img, WIN, 540, 900, 1.6 - 0.6 * min(1, q), min(1, q * 2) * (1 - out), rot=-5)
        pop_in(img, N_F, t, 15.9, 540, 1150, t_out=16.45)
    cta(img, t, 16.52, GREEN, y=1620, extra=(P_3X,))
    headline(img, t, WORDS, BREAKS, AC, y_top=330)
    flashes(img, t, [8.0, 14.96], WHITE, 0.5)
    flashes(img, t, [15.813], GOLD, 0.35)
    cues = [0.144, 0.72, 1.16, 2.4, 8.0, 8.96, 14.96, 15.813]
    shake = (math.sin(t * 80) * 10 if (8.0 <= t < 8.3 or 14.96 <= t < 15.26) else 0)
    img = zoom(img, punch(t, cues, 0.04) + 0.05 * (1 - eo(k(t, 0, 0.5))), 540 + shake, 960)
    return finish(img, t)


def sfx():
    return light_sfx(DUR, impacts=[0.144, 8.0, 14.96, 15.813], whooshes=[0.144, 1.16, 2.4, 8.96, 12.48],
                     pops=[4.98, 6.74, 11.627, 13.52, 16.6], ticks=[])


if __name__ == '__main__':
    run('vs', render, sfx, vo('vs'), DUR)

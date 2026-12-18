"""Video 66 (~18 s): 'TOP 5 DES PIÈCES NIKE RUNNING QUE LES GROS FLOCOS PAIENT LE PLUS CHER SUR VINTED.' - a
countdown chart: each rank slams a giant #n, the piece rises on a podium and a gold price bar grows to its Vinted
price (120 -> 250). Then all five line up and a ÷3 stamp hits them all. Discord en bio."""
from kit20 import *
from vo20 import TOP5 as WORDS

DUR = 17.95
COL = GOLD
RANKS = [('#5', 'POUMON', 120, 4.56, 5.28), ('#4', 'AEROSWIFT', 130, 6.12, 6.773), ('#3', 'DIVISION', 160, 7.76, 8.4),
         ('#2', 'ZABUZA', 180, 9.56, 10.16), ('#1', 'BERLIN', 250, 11.04, 12.32)]
PR = {n: product(n, 600, COL) for _, n, _, _, _ in RANKS}
PR_S = {n: product(n, 230, GREEN) for _, n, _, _, _ in RANKS}
NUMS = {r: glow_num(r, 300, COL) for r, *_ in RANKS}
NAMES = {n: pill('NIKE ' + n if n != 'UA' else n, 44, WHITE, INK) for _, n, *_ in RANKS}
TOP = glow_num('TOP 5', 300, COL)
DIV3 = glow_num('÷3', 300, GREEN)
P_3X = pill('3X MOINS CHER', 60, GREEN, INK)
P_FOUR = pill('CHEZ MON FOURNISSEUR', 50, GREEN, INK)
BREAKS = [0.206, 1.8, 4.56, 6.12, 7.76, 9.56, 11.04, 14.053, 16.84]
AC = {'TOP': COL, 'CINQ': COL, 'NIKE': COL, 'RUNNING': COL, 'GROS': RED, 'FLOCOS': RED, 'CHER': RED, 'VINTED.': RED,
      '#5': COL, '#4': COL, '#3': COL, '#2': COL, '120 €': RED, '130 €': RED, '160 €': RED, '180 €': RED,
      'NUMÉRO': COL, 'UN...': COL, '250': RED, 'BALLES !': RED, 'FOURNISSEUR,': GREEN, 'DIVISÉ': GREEN, 'PAR': GREEN,
      'TROIS.': GREEN, 'DISCORD': GREEN, 'BIO.': GREEN}


def bar(img, t, t0, price, x, col):
    """Vertical price bar on the right, growing to price/250."""
    p = eo(k(t, t0, 0.6))
    h = 760 * price / 250 * p
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    base = 1660
    d.rounded_rectangle([x - 50, base - 760, x + 50, base], 26, fill=(255, 255, 255, 18))
    if h > 4: d.rounded_rectangle([x - 50, base - h, x + 50, base], 26, fill=col + (255,))
    g = lay.filter(ImageFilter.GaussianBlur(16)); img.alpha_composite(g); img.alpha_composite(lay)
    if p > 0.05:
        v = int(round(price * p))
        tx = glow_text(f'{v} €', 58, WHITE)
        paste(img, tx, x, base - h - 50, 1, min(1, p * 3))


def render(t):
    img = stage2(t, GREEN if t >= 14.05 else (RED if t >= 11.04 and t < 14.05 else COL), 0.75)
    # hook
    if t < 4.6:
        pop_in(img, TOP, t, 0.2, 540, 1000, t_out=4.3, s=1.3)
        # teaser silhouettes of all five, dimmed
        for i, (_, n, *_r) in enumerate(RANKS):
            p = eback(k(t, 1.8 + i * 0.12, 0.35), 1.5); out = eio(k(t, 4.2, 0.25))
            if p > 0: place_product(img, PR_S[n], 140 + i * 200, 1560, 0.9 * (0.8 + 0.2 * p), min(1, p) * (1 - out) * 0.9)
    # ranks
    for i, (r, n, price, t0, tp) in enumerate(RANKS):
        t1 = RANKS[i + 1][3] if i + 1 < len(RANKS) else 14.0
        if not (t0 <= t < t1 + 0.2): continue
        hold = 0.0 if r != '#1' else 0.6     # suspense on #1: number first, product at 'deux cent cinquante'
        pn = pop_in(img, NUMS[r], t, t0, 250, 820, 1.0, t_out=t1 - 0.2, s=2.2, rot=-6)
        pp = eback(k(t, t0 + 0.15 + hold, 0.45), 1.3); out = eio(k(t, t1 - 0.2, 0.2))
        if t >= t0 + 0.15 + hold:
            place_product(img, PR[n], 440, 1560 + 300 * (1 - min(1, pp)), 0.92 + 0.08 * pp, min(1, pp) * (1 - out))
        pop_in(img, NAMES[n], t, t0 + 0.4 + hold, 440, 1720, t_out=t1 - 0.2)
        if t < t1: bar(img, t, tp, price, 900, RED if r == '#1' else COL)
        if r == '#1' and t >= tp: flash(img, 0.3 * (1 - k(t, tp, 0.15)), RED)
    # line-up + ÷3
    if t >= 14.0:
        out = eio(k(t, 16.7, 0.3))
        for i, (_, n, price, *_r) in enumerate(RANKS):
            x = 140 + i * 200
            p = eback(k(t, 14.0 + 0.08 * i, 0.4), 1.4)
            place_product(img, PR_S[n], x, 1330 - 140 * out, (0.9 + 0.1 * p) * (1 - 0.25 * out), min(1, p) * (1 - out))
            tg = pill(f'{price} €', 34, RED, WHITE)
            paste(img, tg, x, 1400 - 140 * out, min(1, p), min(1, p) * (1 - out))
            if t >= 15.867: strike(img, x, 1400, tg.width * 1.1, eo(k(t, 15.867 + 0.05 * i, 0.15)) * (1 - out), WHITE, 8)
        pop_in(img, P_FOUR, t, 14.373, 540, 820, t_out=16.6)
        if 15.867 <= t < 16.9:
            q = eback(k(t, 15.867, 0.3), 2.4)
            paste(img, DIV3, 540, 1100, (1.6 - 0.6 * min(1, q)), min(1, q * 2) * (1 - out), rot=-8)
    cta(img, t, 16.84, GREEN, y=1600, extra=(P_3X,))
    headline(img, t, WORDS, BREAKS, AC)
    cues = [0.2] + [r[3] for r in RANKS] + [12.32, 15.867]
    return finish(zoom(img, punch(t, cues, 0.03) + 0.05 * (1 - eo(k(t, 0, 0.5)))), t)


def sfx():
    return light_sfx(DUR, impacts=[0.2, 12.32, 15.867], whooshes=[r[3] for r in RANKS] + [14.0],
                     ticks=[r[4] for r in RANKS[:-1]], pops=[14.373, 16.9])


if __name__ == '__main__':
    run('top5', render, sfx, vo('top5'), DUR)
